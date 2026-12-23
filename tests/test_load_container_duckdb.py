"""Checks bridge_central_schema.load_container_duckdb, which loads a container example into the
tables gen-sqltables makes from the container schema, in an in-memory DuckDB. No network.
"""

from pathlib import Path

import duckdb
import pytest
import yaml

from bridge_central_schema import attribute_pivot_view as pivot
from bridge_central_schema import load_container_duckdb as loader

ROOT = Path(__file__).resolve().parent.parent
CONTAINER = ROOT / "tests" / "data" / "container"
SAMPLE_SHEET = CONTAINER / "valid" / "Database-attribute-sample-sheet.yaml"
SAMPLE_PROCESSING = CONTAINER / "valid" / "Database-sample-processing.yaml"

# Examples whose rows the database refuses for a reason in the example, not in the loader.
DANGLING_DERIVED_FROM = (
    "derived_from_samples names a sample that is not in the file, so its "
    "Sample_derived_from_samples row "
    "breaks the foreign key to Sample"
)
# Examples with rows the database refuses for a reason in the example itself: the reason, and
# each refused row as (table, the id it fails on). Any other refusal, or a missing one, fails.
REFUSED_FOR_A_REASON_IN_THE_EXAMPLE = {
    "Database-attribute-sample-sheet.yaml": (
        DANGLING_DERIVED_FROM,
        [
            ("Sample_derived_from_samples", "nmdc:bsm-11-ny2ak907"),
            ("Sample_derived_from_samples", "nmdc:bsm-11-s1dqva16"),
            ("Sample_derived_from_samples", "nmdc:bsm-11-w8tdk409"),
        ],
    ),
    "Database-sample-processing.yaml": (DANGLING_DERIVED_FROM, [("Sample_derived_from_samples", "nmdc:bsm-11-kj72y166")]),
    "Database-credit-grow-and-blue-hole.yaml": (
        "two credit records cite the same award DOI, and PermanentID is keyed by the identifier alone",
        [("PermanentID", "doi:10.46936/10.25585/60001289")],
    ),
}


def refused_key(refusal):
    return refusal.table, refusal.row.get("derived_from_samples_id", refusal.row.get("id"))


@pytest.fixture(scope="module")
def container_loader():
    return loader.Loader()


def load(container_loader, path):
    con = duckdb.connect()
    plan = container_loader.load(yaml.safe_load(path.read_text()), con)
    return con, plan


def test_tables_follow_their_foreign_keys(container_loader):
    order = container_loader.order
    for table in container_loader.tables.values():
        for target in table.foreign_keys.values():
            if target != table.name:
                assert order.index(target) < order.index(table.name), (table.name, target)


@pytest.mark.parametrize("path", sorted((CONTAINER / "valid").glob("*.yaml")), ids=lambda p: p.name)
def test_valid_container_example_loads_without_refused_rows(container_loader, path):
    _, plan = load(container_loader, path)
    if path.name not in REFUSED_FOR_A_REASON_IN_THE_EXAMPLE:
        assert [str(r) for r in plan.refused] == []
        return
    reason, expected = REFUSED_FOR_A_REASON_IN_THE_EXAMPLE[path.name]
    assert sorted(refused_key(r) for r in plan.refused) == sorted(expected), [str(r) for r in plan.refused]
    pytest.xfail(reason)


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


def test_pivot_sample_sheet_matches_the_view_built_by_hand(container_loader):
    con, _ = load(container_loader, SAMPLE_SHEET)
    columns, rows = loader.pivot_sample_sheet(con, SAMPLE_SHEET)
    assert columns[0] == "sample_id"
    assert [row[0] for row in rows] == ["nmdc:bsm-11-03dy0348", "nmdc:bsm-11-kj72y166"]


@pytest.fixture
def output(tmp_path, monkeypatch):
    """Run the command line from the repository root with its output in tmp_path."""
    monkeypatch.chdir(ROOT)
    monkeypatch.setattr(loader, "DUCKDB_DIR", tmp_path / "duckdb")
    monkeypatch.setattr(loader, "RESULTS_DIR", tmp_path / "query-results")
    return tmp_path


def test_build_exits_non_zero_on_a_refused_row_unless_allowed(output):
    assert loader.main(["build", SAMPLE_PROCESSING.stem]) == 1
    assert loader.main(["build", SAMPLE_PROCESSING.stem, "--allow-refused"]) == 0
    assert (output / "duckdb" / f"{SAMPLE_PROCESSING.stem}.duckdb").exists()


def test_query_needs_the_built_database(output):
    with pytest.raises(FileNotFoundError):
        loader.main(["query", SAMPLE_SHEET.stem])


def test_query_writes_the_sample_sheet_as_tsv(output):
    assert loader.main(["build", "--allow-refused", SAMPLE_SHEET.stem]) == 0
    assert loader.main(["query", SAMPLE_SHEET.stem]) == 0
    results = output / "query-results" / SAMPLE_SHEET.stem
    assert sorted(p.name for p in results.iterdir()) == ["sample_sheet.tsv"]
    sheet = (results / "sample_sheet.tsv").read_text().splitlines()
    assert sheet[0].split("\t")[0] == "sample_id"
    assert [line.split("\t")[0] for line in sheet[1:]] == ["nmdc:bsm-11-03dy0348", "nmdc:bsm-11-kj72y166"]
