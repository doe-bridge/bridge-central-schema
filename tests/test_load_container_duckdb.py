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
SAMPLE_SHEET = CONTAINER / "valid" / "Database-attribute-sample-sheet.yaml"
SAMPLE_PROCESSING = CONTAINER / "valid" / "Database-sample-processing.yaml"

# Examples whose rows the database refuses for a reason in the example, not in the loader.
DANGLING_DERIVED_FROM = (
    "derived_from names a sample that is not in the file, so its Sample_derived_from row "
    "breaks the foreign key to Sample"
)
# Examples with rows the database refuses for a reason in the example itself: the reason, and
# each refused row as (table, the id it fails on). Any other refusal, or a missing one, fails.
REFUSED_FOR_A_REASON_IN_THE_EXAMPLE = {
    "Database-attribute-sample-sheet.yaml": (
        DANGLING_DERIVED_FROM,
        [
            ("Sample_derived_from", "nmdc:bsm-11-ny2ak907"),
            ("Sample_derived_from", "nmdc:bsm-11-s1dqva16"),
            ("Sample_derived_from", "nmdc:bsm-11-w8tdk409"),
        ],
    ),
    "Database-sample-processing.yaml": (DANGLING_DERIVED_FROM, [("Sample_derived_from", "nmdc:bsm-11-kj72y166")]),
    "Database-credit-grow-and-blue-hole.yaml": (
        "two credit records cite the same award DOI, and PermanentID is keyed by the identifier alone",
        [("PermanentID", "doi:10.46936/10.25585/60001289")],
    ),
}


def refused_key(refusal):
    return refusal.table, refusal.row.get("derived_from_id", refusal.row.get("id"))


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
    columns, rows = loader.pivot_sample_sheet(con, SAMPLE_SHEET, "sample_sheet")
    assert columns[0] == "sample_id"
    assert [row[0] for row in rows] == ["nmdc:bsm-11-03dy0348", "nmdc:bsm-11-kj72y166"]


def test_cli_exits_non_zero_on_a_refused_row_unless_allowed(tmp_path):
    out = tmp_path / "sample-processing.duckdb"
    assert loader.main([str(SAMPLE_PROCESSING), str(out)]) == 1
    out.unlink()
    assert loader.main([str(SAMPLE_PROCESSING), str(out), "--allow-refused"]) == 0


def test_cli_writes_results_as_tsv_files(tmp_path):
    out = tmp_path / "sheet.duckdb"
    results = tmp_path / "results"
    args = [str(SAMPLE_SHEET), str(out), "--allow-refused", "--pivot-view", "sample_sheet", "--results-dir", str(results)]
    assert loader.main(args) == 0
    sheet = (results / "sample_sheet.tsv").read_text().splitlines()
    assert sheet[0].split("\t")[0] == "sample_id"
    assert [line.split("\t")[0] for line in sheet[1:]] == ["nmdc:bsm-11-03dy0348", "nmdc:bsm-11-kj72y166"]
    refused = (results / "refused.tsv").read_text().splitlines()
    assert refused[0] == "table\terror\trow"
    assert len(refused) == 1 + 3


def test_pivot_view_name_that_needs_quoting(container_loader):
    con, _ = load(container_loader, SAMPLE_SHEET)
    columns, rows = loader.pivot_sample_sheet(con, SAMPLE_SHEET, "sample-sheet")
    assert columns[0] == "sample_id" and len(rows) == 2


def test_cli_with_an_example_name_writes_everything_for_that_example(tmp_path, monkeypatch):
    monkeypatch.chdir(ROOT)
    monkeypatch.setattr(loader, "OUTPUT", tmp_path)
    assert loader.main([SAMPLE_SHEET.stem]) == 0
    assert (tmp_path / f"{SAMPLE_SHEET.stem}.duckdb").exists()
    assert sorted(p.name for p in (tmp_path / SAMPLE_SHEET.stem).iterdir()) == ["refused.tsv", "sample_sheet.tsv"]
    # A second run replaces the first instead of refusing the existing file.
    assert loader.main([SAMPLE_SHEET.stem]) == 0
