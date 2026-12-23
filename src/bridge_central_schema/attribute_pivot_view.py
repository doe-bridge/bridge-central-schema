"""Write a pivot view over free-standing Attribute rows: one row per sample, one column per key.

Free-standing Attribute rows have the columns of the Attribute table that gen-sqltables makes
from this schema: id, feature_of_interest, key, value, attribute_cv_id, numeric_value. Each row
says one thing about one record, named by feature_of_interest. Scientists expect a sample sheet
instead, so this script reads one study's rows and writes a CREATE VIEW statement that pivots
them by conditional aggregation:

- one output row per feature_of_interest, in a column named sample_id
- one column per distinct key, holding value as text
- a key becomes a number column, from numeric_value, when every row for that key has a
  numeric_value and no sample has more than one value for it
- a key with more than one value on some sample keeps every value, in id order, joined with
  " | " in one text cell. The script lists those keys on stderr and in a comment at the top of
  the SQL, so they are reported rather than collapsed to one value.

The view reads the table named by --table and keeps only the samples that appear in the input
rows, so one shared Attribute table can hold many studies. The SQL is the same for Trino and
DuckDB except for how the repeated values are joined, which --dialect picks.

Usage:
    uv run python -m bridge_central_schema.attribute_pivot_view ROWS.yaml --view east_river_samples \
        [--table attribute] [--dialect trino|duckdb] [-o view.sql]
    uv run python -m bridge_central_schema.attribute_pivot_view --nmdc-study nmdc:sty-11-dcqce727 \
        --write-rows rows.yaml [--nmdc-schema nmdc_materialized_patterns.yaml]

ROWS.yaml (or .json) is a list of Attribute rows. A row without an id gets its position in the
list, starting at 1. The second form fetches one NMDC study's biosamples, read only, from
https://api.microbiomedata.org and writes them as Attribute rows: feature_of_interest is the
biosample id, key is the NMDC slot name, value is the raw value as text, numeric_value comes from
has_numeric_value or from a value that is a plain number, and attribute_cv_id is the slot's
slot_uri when --nmdc-schema is given.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path

import yaml

NMDC_API = "https://api.microbiomedata.org"
# The NMDC API answers 403 to Python's default user agent.
USER_AGENT = {"User-Agent": "bridge-central-schema-attribute-pivot-view"}
PLAIN_NUMBER = re.compile(r"^[+-]?(\d+(\.\d*)?|\.\d+)([eE][+-]?\d+)?$")
REPEAT_SEPARATOR = " | "


@dataclass
class KeyProfile:
    key: str
    samples: int
    max_values_per_sample: int
    all_numeric: bool

    @property
    def numeric_column(self) -> bool:
        return self.all_numeric and self.max_values_per_sample == 1


def read_rows(path: Path) -> list[dict]:
    text = path.read_text()
    document = json.loads(text) if path.suffix == ".json" else yaml.safe_load(text)
    # A Database document keeps its Attribute rows under attribute_rows. A bare list is the rows.
    rows = (document.get("attribute_rows") or []) if isinstance(document, dict) else document
    for position, row in enumerate(rows, start=1):
        row.setdefault("id", position)
    return rows


def profile_keys(rows: list[dict]) -> list[KeyProfile]:
    """Per key: how many samples have it, the most values on one sample, and whether every
    row has a numeric_value. Ordered by first appearance in the rows."""
    per_sample: dict[str, dict[str, int]] = {}
    numeric: dict[str, bool] = {}
    for row in rows:
        counts = per_sample.setdefault(row["key"], {})
        counts[row["feature_of_interest"]] = counts.get(row["feature_of_interest"], 0) + 1
        numeric[row["key"]] = numeric.get(row["key"], True) and row.get("numeric_value") is not None
    return [
        KeyProfile(key, len(counts), max(counts.values()), numeric[key])
        for key, counts in per_sample.items()
    ]


def quote_literal(text: str) -> str:
    return "'" + str(text).replace("'", "''") + "'"


def quote_identifier(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def repeated_values_expression(key: str, dialect: str) -> str:
    condition = f"a.key = {quote_literal(key)}"
    separator = quote_literal(REPEAT_SEPARATOR)
    if dialect == "trino":
        return f"array_join(array_agg(a.value ORDER BY a.id) FILTER (WHERE {condition}), {separator})"
    if dialect == "duckdb":
        return f"string_agg(a.value, {separator} ORDER BY a.id) FILTER (WHERE {condition})"
    raise ValueError(f"unknown dialect {dialect!r}, expected trino or duckdb")


def pivot_view_sql(rows: list[dict], view: str, table: str = "attribute", dialect: str = "trino") -> tuple[str, list[str]]:
    """Return the CREATE VIEW statement and the keys that have more than one value on a sample."""
    if not rows:
        raise ValueError("no Attribute rows, so there is no view to write")
    profiles = profile_keys(rows)
    # Trino and DuckDB compare column names without case, and sample_id is taken by the view.
    seen = {"sample_id": "sample_id (the view's first column)"}
    for p in profiles:
        folded = p.key.casefold()
        if folded in seen:
            raise ValueError(f"key {p.key!r} gives the same column name as {seen[folded]!r}")
        seen[folded] = p.key
    repeated = [p.key for p in profiles if p.max_values_per_sample > 1]
    columns = []
    for p in profiles:
        name = quote_identifier(p.key)
        if p.max_values_per_sample > 1:
            columns.append(f"  {repeated_values_expression(p.key, dialect)} AS {name}")
        elif p.numeric_column:
            columns.append(f"  max(CASE WHEN a.key = {quote_literal(p.key)} THEN a.numeric_value END) AS {name}")
        else:
            columns.append(f"  max(CASE WHEN a.key = {quote_literal(p.key)} THEN a.value END) AS {name}")
    samples = sorted({row["feature_of_interest"] for row in rows})
    header = [f"-- Pivot view generated by bridge_central_schema.attribute_pivot_view from {len(rows)} Attribute rows."]
    if repeated:
        header.append(
            f"-- Keys with more than one value on some sample, joined with {REPEAT_SEPARATOR!r}: "
            # JSON strings escape newlines, so a key cannot end this comment line.
            + ", ".join(json.dumps(key) for key in repeated)
        )
    sql = "\n".join(
        header
        + [f"CREATE OR REPLACE VIEW {view} AS", "SELECT a.feature_of_interest AS sample_id,", ",\n".join(columns)]
        + [
            f"FROM {table} a",
            "WHERE a.feature_of_interest IN (" + ", ".join(quote_literal(s) for s in samples) + ")",
            "GROUP BY a.feature_of_interest",
        ]
    )
    return sql, repeated


# ---------- optional: one NMDC study's biosamples as Attribute rows ----------


def fetch_nmdc_biosamples(study_id: str, per_page: int = 2000) -> list[dict]:
    """Read every page: the API returns at most per_page records and reports the total in meta.count."""
    results: list[dict] = []
    page = 1
    while True:
        query = urllib.parse.urlencode(
            {"filter": f"associated_studies:{study_id}", "per_page": per_page, "page": page}
        )
        request = urllib.request.Request(f"{NMDC_API}/biosamples?{query}", headers=USER_AGENT)
        with urllib.request.urlopen(request, timeout=120) as response:
            body = json.load(response)
        results.extend(body["results"])
        if not body["results"] or len(results) >= body["meta"]["count"]:
            return results
        page += 1


def nmdc_value_as_text(value) -> tuple[str, float | None]:
    if isinstance(value, bool):
        return str(value).lower(), None
    if isinstance(value, (int, float)):
        return str(value), float(value)
    if isinstance(value, str):
        # A string such as a sample name "001" stays text. Only typed numbers and QuantityValue
        # numbers become numeric_value.
        return value, None
    if isinstance(value, dict):
        number = value.get("has_numeric_value")
        if "has_raw_value" in value:
            raw = str(value["has_raw_value"])
            if number is None and PLAIN_NUMBER.match(raw.strip()):
                number = raw
            return raw, float(number) if number is not None else None
        if isinstance(value.get("term"), dict):
            term = value["term"]
            return f"{term.get('name', '')} [{term.get('id', '')}]".strip(), None
        if "latitude" in value and "longitude" in value:
            return f"{value['latitude']} {value['longitude']}", None
        if number is not None:
            unit = value.get("has_unit")
            return (f"{number} {unit}" if unit else str(number)), float(number)
    return json.dumps(value, sort_keys=True), None


def nmdc_biosamples_to_rows(biosamples: list[dict], slot_uris: dict[str, str] | None = None) -> list[dict]:
    slot_uris = slot_uris or {}
    rows = []
    for biosample in biosamples:
        for key, field in biosample.items():
            if key in ("id", "type"):
                continue
            # A list gives one row per element. One row never holds a joined list.
            for item in field if isinstance(field, list) else [field]:
                text, number = nmdc_value_as_text(item)
                row = {"id": len(rows) + 1, "feature_of_interest": biosample["id"], "key": key, "value": text}
                if key in slot_uris:
                    row["attribute_cv_id"] = slot_uris[key]
                if number is not None:
                    row["numeric_value"] = number
                rows.append(row)
    return rows


def nmdc_slot_uris(schema_path: Path) -> dict[str, str]:
    slots = yaml.safe_load(schema_path.read_text()).get("slots") or {}
    return {name: slot["slot_uri"] for name, slot in slots.items() if slot and slot.get("slot_uri")}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("rows", nargs="?", type=Path, help="YAML or JSON list of Attribute rows, or a Database document with attribute_rows")
    parser.add_argument("--view", help="name of the view to create")
    parser.add_argument("--table", default="attribute", help="Attribute table the view reads")
    parser.add_argument("--dialect", default="trino", choices=["trino", "duckdb"])
    parser.add_argument("-o", "--output", type=Path, help="write the SQL here instead of stdout")
    parser.add_argument("--nmdc-study", help="fetch this NMDC study's biosamples as Attribute rows")
    parser.add_argument("--nmdc-schema", type=Path, help="NMDC schema YAML, for attribute_cv_id")
    parser.add_argument("--write-rows", type=Path, help="where --nmdc-study writes its rows (YAML)")
    args = parser.parse_args(argv)

    if args.nmdc_study:
        if not args.write_rows:
            parser.error("--nmdc-study needs --write-rows")
        slot_uris = nmdc_slot_uris(args.nmdc_schema) if args.nmdc_schema else None
        rows = nmdc_biosamples_to_rows(fetch_nmdc_biosamples(args.nmdc_study), slot_uris)
        args.write_rows.write_text(yaml.safe_dump(rows, sort_keys=False, allow_unicode=True))
        print(f"wrote {len(rows)} Attribute rows to {args.write_rows}", file=sys.stderr)
        return 0

    if not args.rows or not args.view:
        parser.error("give a rows file and --view, or --nmdc-study")
    try:
        sql, repeated = pivot_view_sql(read_rows(args.rows), args.view, args.table, args.dialect)
    except ValueError as error:
        parser.error(str(error))
    if repeated:
        print(f"keys with more than one value on some sample: {', '.join(repeated)}", file=sys.stderr)
    if args.output:
        args.output.write_text(sql + "\n")
    else:
        print(sql)
    return 0


if __name__ == "__main__":
    sys.exit(main())
