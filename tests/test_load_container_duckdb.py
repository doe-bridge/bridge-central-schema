"""Checks ber_central_schema.load_container_duckdb, which loads a container example into the
tables gen-sqltables makes from the container schema, in an in-memory DuckDB. No network.
"""

from pathlib import Path

import duckdb
import pytest
import yaml

from ber_central_schema import attribute_pivot_view as pivot
from ber_central_schema import load_container_duckdb as loader

ROOT = Path(__file__).resolve().parent.parent
CONTAINER = ROOT / "tests" / "data" / "container"
CREDIT = CONTAINER / "valid" / "Database-credit-grow-and-blue-hole.yaml"
CREDIT_QUERIES = CONTAINER / "queries" / "Database-credit-grow-and-blue-hole.sql"
SAMPLE_SHEET = CONTAINER / "valid" / "Database-attribute-sample-sheet.yaml"

# Examples whose rows the database refuses for a reason in the example, not in the loader.
DANGLING_DERIVED_FROM = (
    "derived_from names a sample that is not in the file, so its Sample_derived_from row "
    "breaks the foreign key to Sample"
)
REFUSED_FOR_A_REASON_IN_THE_EXAMPLE = {
    "Database-attribute-sample-sheet.yaml": DANGLING_DERIVED_FROM,
    "Database-sample-processing.yaml": DANGLING_DERIVED_FROM,
    "Database-credit-grow-and-blue-hole.yaml": (
        "two credit records cite the same award DOI, and PermanentID is keyed by the identifier alone"
    ),
}


@pytest.fixture(scope="module")
def container_loader():
    return loader.Loader()


def load(container_loader, path):
    con = duckdb.connect()
    plan = container_loader.load(yaml.safe_load(path.read_text()), con)
    return con, plan


@pytest.fixture(scope="module")
def credit(container_loader):
    return load(container_loader, CREDIT)


def test_credit_example_has_one_refused_row(credit):
    _, plan = credit
    assert [(r.table, r.row["id"]) for r in plan.refused] == [("PermanentID", "doi:10.46936/10.25585/60001289")]
    assert "primary key" in plan.refused[0].error


def test_credit_queries_return_the_documented_row_counts(credit):
    con, _ = credit
    results = loader.run_queries(con, CREDIT_QUERIES.read_text())
    assert [len(rows) for _, _, rows in results] == [11, 1, 3, 15, 0]


def test_tables_follow_their_foreign_keys(container_loader):
    order = container_loader.order
    for table in container_loader.tables.values():
        for target in table.foreign_keys.values():
            if target != table.name:
                assert order.index(target) < order.index(table.name), (table.name, target)


@pytest.mark.parametrize(
    "path",
    [
        pytest.param(p, marks=pytest.mark.xfail(strict=True, reason=REFUSED_FOR_A_REASON_IN_THE_EXAMPLE[p.name]))
        if p.name in REFUSED_FOR_A_REASON_IN_THE_EXAMPLE
        else p
        for p in sorted((CONTAINER / "valid").glob("*.yaml"))
    ],
    ids=lambda p: p.name,
)
def test_valid_container_example_loads_without_refused_rows(container_loader, path):
    _, plan = load(container_loader, path)
    assert [str(r) for r in plan.refused] == []


def test_pivot_view_runs_on_the_loaded_attribute_table(container_loader):
    """The view attribute_pivot_view writes gives the same sample sheet over the loader's
    Attribute table as tests/test_attribute_pivot_view.py gets from its hand-made table."""
    con, _ = load(container_loader, SAMPLE_SHEET)
    sql, _ = pivot.pivot_view_sql(pivot.read_rows(SAMPLE_SHEET), "sample_sheet", table='"Attribute"', dialect="duckdb")
    con.execute(sql)
    result = con.execute("SELECT * FROM sample_sheet ORDER BY sample_id")
    columns = [d[0] for d in result.description]
    assert columns == [
        "sample_id",
        "ecosystem_type",
        "ecosystem_subtype",
        "alternative_identifiers",
        "analysis_type",
        "samp_store_temp",
    ]
    by_sample = {row[0]: dict(zip(columns, row)) for row in result.fetchall()}
    assert list(by_sample) == ["nmdc:bsm-11-03dy0348", "nmdc:bsm-11-kj72y166"]
    assert by_sample["nmdc:bsm-11-03dy0348"]["samp_store_temp"] == -80.0
    assert by_sample["nmdc:bsm-11-03dy0348"]["analysis_type"] == "metagenomics | natural organic matter"
    assert by_sample["nmdc:bsm-11-kj72y166"]["alternative_identifiers"] == (
        "gold:Gb0191679 | gold:Gb0192126 | img.taxon:3300042852"
    )


def test_cli_exits_non_zero_on_a_refused_row_unless_allowed(tmp_path):
    out = tmp_path / "credit.duckdb"
    assert loader.main([str(CREDIT), str(out)]) == 1
    out.unlink()
    assert loader.main([str(CREDIT), str(out), "--allow-refused", "--query", str(CREDIT_QUERIES)]) == 0
