"""Checks the credit example, tests/data/container/valid/Database-credit-grow-and-blue-hole.yaml,
loaded into an in-memory DuckDB by ber_central_schema.load_container_duckdb, and the row counts
its queries return. No network.
"""

from pathlib import Path

import duckdb
import pytest
import yaml

from ber_central_schema import load_container_duckdb as loader

ROOT = Path(__file__).resolve().parent.parent
CONTAINER = ROOT / "tests" / "data" / "container"
CREDIT = CONTAINER / "valid" / "Database-credit-grow-and-blue-hole.yaml"
CREDIT_QUERIES = CONTAINER / "queries" / "Database-credit-grow-and-blue-hole.sql"


@pytest.fixture(scope="module")
def credit():
    con = duckdb.connect()
    plan = loader.Loader().load(yaml.safe_load(CREDIT.read_text()), con)
    return con, plan


def test_credit_example_has_one_refused_row(credit):
    _, plan = credit
    assert [(r.table, r.row["id"]) for r in plan.refused] == [("PermanentID", "doi:10.46936/10.25585/60001289")]
    assert "primary key" in plan.refused[0].error


def test_credit_queries_return_the_documented_row_counts(credit):
    con, _ = credit
    results = loader.run_queries(con, CREDIT_QUERIES.read_text())
    assert [len(rows) for _, _, rows in results] == [11, 1, 3, 15, 0]


def test_cli_runs_the_credit_queries_when_refused_rows_are_allowed(tmp_path):
    out = tmp_path / "credit.duckdb"
    assert loader.main([str(CREDIT), str(out), "--allow-refused", "--query", str(CREDIT_QUERIES)]) == 0
