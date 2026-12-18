"""Load a container example, one YAML Database document, into a DuckDB database.

The tables are the ones gen-sqltables makes from the container schema, with the sqltable
options in the repo's config.yaml, so they match what `just gen-project` and the tests build.
Primary and foreign keys are kept, so the database refuses a row that breaks one. Two column
types are changed for DuckDB: DATETIME becomes TIMESTAMP, and FLOAT becomes DOUBLE, because
FLOAT in DuckDB is single precision while in SQLite, which gen-sqltables writes for, it is
double.

Each list slot of Database holds records of its range class, which go to that class's table.
Within a record:

- a single value is the column of the same name. A reference to an identified class is the
  referenced record's id in that column.
- a single inlined record, such as a SequenceFeature's location, goes to its class's table
  first, and its id goes in the column `<slot>_id`.
- a multivalued value goes to the table `<Class>_<slot>`, one row per value, in its column
  other than the one naming the record: `<slot>` for plain values, or `<slot>_<key>` for
  references, where key is the referenced table's key column (Contig_member_of has
  member_of_collection_id). Inlined records there go to their own class's table first.
- other inlined records, such as a CreditMetadata's titles, go to their class's table with a
  `<Class>_<key>` column that points back to the record they came from.

A record whose class has no identifier gets an integer id, counting up from 1 per table and
skipping ids the document already gives. Every row is planned before any is inserted, then
the tables are filled in an order that puts each table after the tables its foreign keys name.
The Database_id columns are left empty.

Every row the database refuses is reported with its table and the first line of the error,
and the loader exits with status 1 if any row was refused, unless --allow-refused is given.
A slot the loader cannot place in any table is reported the same way.

Usage:
    uv run python -m ber_central_schema.load_container_duckdb EXAMPLE_NAME
    uv run python -m ber_central_schema.load_container_duckdb EXAMPLE.yaml OUT.duckdb \
        [--schema src/ber_central_schema/schema/ber_central_schema_container.yaml] \
        [--query QUERIES.sql] [--pivot-view NAME] [--results-dir DIR] [--allow-refused]

With --query, each statement in the file is run after loading, and its result and row count
are printed. With --results-dir, each result is written to DIR as a TSV file instead
(query-N.tsv, NAME.tsv for the sample sheet), along with refused.tsv for the refused rows.
Given only an example name, the loader does all of this for that example in
tests/data/container/valid/ and writes under examples/output/duckdb/, as `just example-duckdb` does.
"""

from __future__ import annotations

import argparse
import csv
import datetime
import graphlib
import json
import re
import shutil
import sys
from dataclasses import dataclass, field
from pathlib import Path

import duckdb
import yaml
from linkml.generators.sqltablegen import SQLTableGenerator
from linkml_runtime import SchemaView

from ber_central_schema import attribute_pivot_view as pivot

ROOT = Path(__file__).resolve().parent.parent.parent
CONTAINER_SCHEMA = Path(__file__).resolve().parent / "schema" / "ber_central_schema_container.yaml"
CONFIG = ROOT / "config.yaml"
CONTAINER_CLASS = "Database"
# Where an example named on the command line is found, and where its output goes. Relative to
# the folder the loader runs in, which for the just recipes is the repository root.
EXAMPLES = Path("tests/data/container/valid")
QUERIES = Path("tests/data/container/queries")
OUTPUT = Path("examples/output/duckdb")

CREATE_TABLE = re.compile(r'CREATE TABLE "?(\w+)"? \((.*?)\n\);', re.S)
FOREIGN_KEY = re.compile(r'FOREIGN KEY\(("?)(\w+)\1\) REFERENCES "?(\w+)"? \(("?)(\w+)\4\)')
PRIMARY_KEY = re.compile(r"PRIMARY KEY \((.*?)\)")
TEXT_TYPES = ("TEXT", "VARCHAR")


def sqltable_args(config: Path = CONFIG) -> dict:
    """The sqltable generator options from config.yaml, as gen-project uses them."""
    if not config.exists():
        return {}
    return (yaml.safe_load(config.read_text()).get("generator_args") or {}).get("sqltable") or {}


def container_ddl(schema: Path = CONTAINER_SCHEMA, config: Path = CONFIG) -> str:
    """The SQL that gen-sqltables writes for a schema, with the repo's sqltable options."""
    return SQLTableGenerator(str(schema), **sqltable_args(config)).serialize()


@dataclass
class Table:
    name: str
    sql: str
    columns: dict[str, str]  # column name to its SQL type, as gen-sqltables wrote it
    primary_key: list[str]
    foreign_keys: dict[str, str]  # column name to the table it references

    def duckdb_sql(self) -> str:
        sql = re.sub(r"\bDATETIME\b", "TIMESTAMP", self.sql)
        return re.sub(r"\bFLOAT\b", "DOUBLE", sql)


def parse_tables(ddl: str) -> dict[str, Table]:
    tables = {}
    for match in CREATE_TABLE.finditer(ddl):
        name, body = match.group(1), match.group(2)
        columns = {}
        for line in body.splitlines():
            line = line.strip().rstrip(",")
            if not line or line.startswith(("PRIMARY KEY", "FOREIGN KEY", "UNIQUE")):
                continue
            column, sql_type = line.split(None, 1)
            columns[column.strip('"')] = sql_type.split()[0].upper()
        primary = PRIMARY_KEY.search(body)
        tables[name] = Table(
            name=name,
            sql=match.group(0),
            columns=columns,
            primary_key=[c.strip().strip('"') for c in primary.group(1).split(",")] if primary else [],
            foreign_keys={m.group(2): m.group(3) for m in FOREIGN_KEY.finditer(body)},
        )
    return tables


def table_order(tables: dict[str, Table]) -> list[str]:
    """Table names, each after the tables its foreign keys reference."""
    graph = graphlib.TopologicalSorter()
    for table in tables.values():
        graph.add(table.name, *(t for t in table.foreign_keys.values() if t != table.name and t in tables))
    return list(graph.static_order())


@dataclass
class Refusal:
    table: str
    error: str
    row: dict

    def __str__(self) -> str:
        return f"{self.table}: {self.error} | {self.row}"


@dataclass
class Plan:
    """The rows to insert, per table, before any is inserted."""

    tables: dict[str, Table]
    rows: dict[str, list[dict]] = field(default_factory=dict)
    refused: list[Refusal] = field(default_factory=list)
    next_id: dict[str, int] = field(default_factory=dict)
    given_ids: dict[str, set] = field(default_factory=dict)

    def add(self, table: str, row: dict) -> None:
        self.rows.setdefault(table, []).append(row)

    def new_id(self, table: str) -> int:
        number = self.next_id.get(table, 0) + 1
        while number in self.given_ids.get(table, set()):
            number += 1
        self.next_id[table] = number
        return number


class Loader:
    def __init__(self, schema: Path = CONTAINER_SCHEMA, config: Path = CONFIG):
        self.view = SchemaView(str(schema))
        self.tables = parse_tables(container_ddl(schema, config))
        self.order = table_order(self.tables)

    def plan(self, document: dict) -> Plan:
        plan = Plan(self.tables)
        self._collect_given_ids(document, plan)
        for slot_name, records in document.items():
            if slot_name not in self.view.class_slots(CONTAINER_CLASS):
                plan.refused.append(Refusal(CONTAINER_CLASS, f"no list slot {slot_name}", {}))
                continue
            class_name = self.view.induced_slot(slot_name, CONTAINER_CLASS).range
            for record in records or []:
                self._record(plan, class_name, record)
        return plan

    def _collect_given_ids(self, document: dict, plan: Plan) -> None:
        """Integer ids the document gives, so generated ids do not collide with them."""
        for slot_name, records in document.items():
            if slot_name not in self.view.class_slots(CONTAINER_CLASS):
                continue
            class_name = self.view.induced_slot(slot_name, CONTAINER_CLASS).range
            for record in records or []:
                if isinstance(record, dict) and isinstance(record.get("id"), int):
                    plan.given_ids.setdefault(class_name, set()).add(record["id"])

    def _key_column(self, class_name: str) -> str:
        table = self.tables[class_name]
        if len(table.primary_key) != 1:
            raise ValueError(f"table {class_name} has no single-column primary key")
        return table.primary_key[0]

    def _record(self, plan: Plan, class_name: str, record: dict, back: tuple[str, object] | None = None):
        """Plan one record of a class and the rows its slots need. Returns its key."""
        if class_name not in self.tables:
            plan.refused.append(Refusal(class_name, "no table for this class", record))
            return None
        table = self.tables[class_name]
        key_column = self._key_column(class_name)
        row: dict = {}
        if record.get(key_column) is None:
            row[key_column] = plan.new_id(class_name)
        key = record.get(key_column, row.get(key_column))
        if back is not None:
            row[back[0]] = back[1]
        later = []  # rows that point at this record, planned after it
        for slot_name, value in record.items():
            if value is None:
                continue
            slot = self.view.induced_slot(slot_name, class_name) if slot_name in self.view.class_slots(class_name) else None
            join_table = f"{class_name}_{slot_name}"
            if slot_name in table.columns and not isinstance(value, (list, dict)):
                row[slot_name] = value
            elif f"{slot_name}_id" in table.columns and isinstance(value, dict):
                child_class = table.foreign_keys[f"{slot_name}_id"]
                row[f"{slot_name}_id"] = self._record(plan, child_class, value)
            elif f"{slot_name}_id" in table.columns and not isinstance(value, list):
                row[f"{slot_name}_id"] = value
            elif join_table in self.tables:
                later.append((join_table, slot_name, value if isinstance(value, list) else [value]))
            elif slot is not None and slot.range in self.tables and f"{class_name}_{key_column}" in self.tables[slot.range].columns:
                children = value if isinstance(value, list) else [value]
                later.append((None, slot.range, children))
            else:
                plan.refused.append(Refusal(class_name, f"no column or table for slot {slot_name}", record))
        plan.add(class_name, row)
        for join_table, name, values in later:
            if join_table is None:
                for child in values:
                    self._record(plan, name, child, back=(f"{class_name}_{key_column}", key))
                continue
            join = self.tables[join_table]
            back_column = f"{class_name}_{key_column}"
            # The one other column: <slot> for values, <slot>_<key of the referenced table> for references.
            (value_column,) = [c for c in join.columns if c != back_column]
            for value in values:
                if isinstance(value, dict):
                    value = self._record(plan, join.foreign_keys[value_column], value)
                plan.add(join_table, {back_column: key, value_column: value})
        return key

    def load(self, document: dict, con: duckdb.DuckDBPyConnection) -> Plan:
        plan = self.plan(document)
        for name in self.order:
            con.execute(self.tables[name].duckdb_sql())
        for name in self.order:
            table = self.tables[name]
            for row in plan.rows.get(name, []):
                row = {c: as_column_value(v, table.columns[c]) if c in table.columns else v for c, v in row.items()}
                columns = ", ".join(f'"{c}"' for c in row)
                marks = ", ".join("?" for _ in row)
                try:
                    con.execute(f'INSERT INTO "{name}" ({columns}) VALUES ({marks})', list(row.values()))
                except duckdb.Error as error:
                    plan.refused.append(Refusal(name, str(error).splitlines()[0], row))
        return plan


def as_column_value(value, sql_type: str):
    """YAML reads an unquoted date as a date. A text column keeps it as the text it was."""
    if sql_type.startswith(TEXT_TYPES) and isinstance(value, (datetime.date, datetime.datetime)):
        return value.isoformat()
    return value


def table_counts(con: duckdb.DuckDBPyConnection, names: list[str]) -> dict[str, int]:
    return {name: con.execute(f'SELECT count(*) FROM "{name}"').fetchone()[0] for name in names}


def run_queries(con: duckdb.DuckDBPyConnection, sql: str) -> list[tuple[str, list[str], list[tuple]]]:
    """Run each statement in sql. Returns the statement text, column names and rows of each."""
    results = []
    for statement in duckdb.extract_statements(sql):
        cursor = con.execute(statement)
        columns = [d[0] for d in cursor.description] if cursor.description else []
        results.append((statement.query.strip(), columns, cursor.fetchall() if columns else []))
    return results


def pivot_sample_sheet(con: duckdb.DuckDBPyConnection, example: Path, view: str) -> tuple[list[str], list[tuple]]:
    """Create the attribute_pivot_view view over the loaded Attribute table and return its rows."""
    quoted = pivot.quote_identifier(view)
    sql, _ = pivot.pivot_view_sql(pivot.read_rows(example), quoted, table='"Attribute"', dialect="duckdb")
    con.execute(sql)
    cursor = con.execute(f"SELECT * FROM {quoted} ORDER BY sample_id")
    return [d[0] for d in cursor.description], cursor.fetchall()


def print_rows(columns: list[str], rows: list[tuple]) -> None:
    print("\t".join(columns))
    for row in rows:
        print("\t".join("" if v is None else str(v) for v in row))
    print(f"({len(rows)} rows)")


def write_tsv(path: Path, columns: list[str], rows: list[tuple]) -> None:
    """Write one result as a tab-separated file with a header row. None becomes an empty cell."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(["" if v is None else v for v in row] for row in rows)


def report(columns: list[str], rows: list[tuple], results_dir: Path | None, name: str) -> None:
    """Write a result to results_dir/name.tsv when results_dir is given, otherwise print it."""
    if results_dir is None:
        print_rows(columns, rows)
        return
    path = results_dir / f"{name}.tsv"
    write_tsv(path, columns, rows)
    print(f"{path} ({len(rows)} rows)")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "example",
        type=Path,
        help="a YAML Database document, or the name of one in tests/data/container/valid/ (see --out)",
    )
    parser.add_argument(
        "out",
        nargs="?",
        help="the DuckDB file to write, which must not exist, or :memory:. Without it, EXAMPLE is an example "
        "name and everything is written under examples/output/duckdb/: EXAMPLE.duckdb, and EXAMPLE/ with "
        "refused.tsv, query-N.tsv when tests/data/container/queries/EXAMPLE.sql exists, and sample_sheet.tsv "
        "when the example has Attribute rows. Earlier output for that example is replaced.",
    )
    parser.add_argument("--schema", type=Path, default=CONTAINER_SCHEMA)
    parser.add_argument("--query", type=Path, help="a SQL file to run after loading")
    parser.add_argument(
        "--pivot-view",
        metavar="NAME",
        help="after loading, create the attribute_pivot_view sample sheet view NAME over the Attribute table and print it",
    )
    parser.add_argument("--allow-refused", action="store_true", help="exit 0 even if rows were refused")
    parser.add_argument(
        "--results-dir",
        type=Path,
        help="write each query result as query-N.tsv, the sample sheet as NAME.tsv and the refused rows as refused.tsv in this folder, instead of printing them",
    )
    args = parser.parse_args(argv)

    by_name = args.out is None
    if by_name:
        name = args.example.name.removesuffix(".yaml")
        args.example = EXAMPLES / f"{name}.yaml"
        args.out = str(OUTPUT / f"{name}.duckdb")
        args.results_dir = OUTPUT / name
        Path(args.out).unlink(missing_ok=True)
        shutil.rmtree(args.results_dir, ignore_errors=True)
        OUTPUT.mkdir(parents=True, exist_ok=True)
        if (QUERIES / f"{name}.sql").exists():
            args.query = QUERIES / f"{name}.sql"
        args.allow_refused = True
    if args.out != ":memory:" and Path(args.out).exists():
        parser.error(f"{args.out} exists. Remove it first, so the tables start empty.")
    document = yaml.safe_load(args.example.read_text()) or {}
    if by_name and document.get("attribute_rows"):
        args.pivot_view = args.pivot_view or "sample_sheet"
    con = duckdb.connect(args.out)
    plan = Loader(args.schema).load(document, con)

    for name, count in table_counts(con, sorted(plan.tables)).items():
        if count:
            print(f"{name}\t{count}")
    print(f"\n{len(plan.refused)} rows refused")
    for refusal in plan.refused:
        print(f"  {refusal}")
    if args.results_dir is not None:
        write_tsv(
            args.results_dir / "refused.tsv",
            ["table", "error", "row"],
            [(r.table, r.error, json.dumps(r.row, default=str)) for r in plan.refused],
        )

    if args.query:
        for number, (statement, columns, rows) in enumerate(run_queries(con, args.query.read_text()), 1):
            print(f"\n-- query {number}\n{statement}")
            if columns:
                report(columns, rows, args.results_dir, f"query-{number}")
    if args.pivot_view:
        print(f"\n-- sample sheet view {args.pivot_view}")
        report(*pivot_sample_sheet(con, args.example, args.pivot_view), args.results_dir, args.pivot_view)
    con.close()
    return 1 if plan.refused and not args.allow_refused else 0


if __name__ == "__main__":
    sys.exit(main())
