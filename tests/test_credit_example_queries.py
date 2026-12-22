"""Checks the credit example, tests/data/container/valid/Database-credit-grow-and-blue-hole.yaml,
loaded into an in-memory DuckDB by bridge_central_schema.load_container_duckdb, and the row counts
its queries return. No network.
"""

from pathlib import Path

import duckdb
import pytest
import yaml

from bridge_central_schema import load_container_duckdb as loader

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
    # Query 1 has 15 rows: 11 roles on the GROW records and Nastassia Patin, plus one Contributor row
    # each for the four Blue Hole contributors the source lists without roles.
    # Query 4 has 17 rows: 10 related identifiers on the GROW project, 4 on the JGI dataset (its fifth,
    # the JGI award DOI, is refused as a duplicate key) and 3 on the Blue Hole dataset.
    assert [len(rows) for _, _, rows in results] == [15, 1, 3, 17, 0]


def test_query_writes_the_credit_query_results_as_tsv(tmp_path, monkeypatch):
    monkeypatch.chdir(CREDIT.parents[4])
    monkeypatch.setattr(loader, "DUCKDB_DIR", tmp_path / "duckdb")
    monkeypatch.setattr(loader, "RESULTS_DIR", tmp_path / "query-results")
    assert loader.main(["build", CREDIT.stem]) == 1
    assert loader.main(["query", CREDIT.stem]) == 0
    results = tmp_path / "query-results" / CREDIT.stem
    counts = {p.name: len(p.read_text().splitlines()) - 1 for p in results.iterdir()}
    assert counts == {"query-1.tsv": 15, "query-2.tsv": 1, "query-3.tsv": 3, "query-4.tsv": 17, "query-5.tsv": 0, "sample_sheet.tsv": 1}
