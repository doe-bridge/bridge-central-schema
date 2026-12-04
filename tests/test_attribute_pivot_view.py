"""Checks the pivot view that scripts/attribute_pivot_view.py writes over free-standing
Attribute rows, by creating it in an in-memory DuckDB. No network.

The rows in tests/data/attribute_pivot/attribute-rows.yaml come from records already in
tests/data/valid. The Attribute table here has the columns gen-sqltables makes for Attribute.
"""

import importlib.util
import sys
from pathlib import Path

import duckdb
import pytest

ROOT = Path(__file__).resolve().parent.parent
ROWS = ROOT / "tests" / "data" / "attribute_pivot" / "attribute-rows.yaml"
SCRIPT = ROOT / "scripts" / "attribute_pivot_view.py"

spec = importlib.util.spec_from_file_location("attribute_pivot_view", SCRIPT)
pivot = importlib.util.module_from_spec(spec)
# The script's dataclass looks its module up in sys.modules while the module loads.
sys.modules[spec.name] = pivot
spec.loader.exec_module(pivot)

SAMPLES = [
    "gold:Gb0239762",
    "nmdc:bsm-11-03dy0348",
    "nmdc:bsm-11-kj72y166",
    "nmdc:procsm-11-et8gxg57",
    "nmdc:procsm-11-qef5nz09",
]


@pytest.fixture(scope="module")
def rows():
    return pivot.read_rows(ROWS)


@pytest.fixture(scope="module")
def generated(rows):
    return pivot.pivot_view_sql(rows, "sample_sheet", table="attribute", dialect="duckdb")


@pytest.fixture(scope="module")
def connection(rows, generated):
    con = duckdb.connect()
    con.execute(
        "CREATE TABLE attribute (id INTEGER, feature_of_interest TEXT, key TEXT, value TEXT, "
        "attribute_cv_id TEXT, numeric_value DOUBLE)"
    )
    con.executemany(
        "INSERT INTO attribute VALUES (?, ?, ?, ?, ?, ?)",
        [
            (r["id"], r["feature_of_interest"], r["key"], str(r["value"]), r.get("attribute_cv_id"), r.get("numeric_value"))
            for r in rows
        ],
    )
    # A row about a sample outside these rows, which the view must leave out.
    con.execute("INSERT INTO attribute VALUES (999, 'nmdc:bsm-11-other', 'name', 'other study', NULL, NULL)")
    con.execute(generated[0])
    return con


def sheet(con):
    result = con.execute("SELECT * FROM sample_sheet ORDER BY sample_id")
    columns = [d[0] for d in result.description]
    return columns, [dict(zip(columns, row)) for row in result.fetchall()]


def test_one_row_per_sample(connection):
    _, records = sheet(connection)
    assert [r["sample_id"] for r in records] == SAMPLES


def test_one_column_per_key(connection):
    columns, _ = sheet(connection)
    assert columns == ["sample_id", "name", "description", "ecosystem_type", "derived_from", "samp_store_temp"]


def test_numeric_key_is_a_number_column(connection):
    types = dict(connection.execute("SELECT column_name, data_type FROM information_schema.columns WHERE table_name = 'sample_sheet'").fetchall())
    assert types["samp_store_temp"] == "DOUBLE"
    assert types["name"] == "VARCHAR"
    _, records = sheet(connection)
    by_sample = {r["sample_id"]: r for r in records}
    assert by_sample["nmdc:bsm-11-03dy0348"]["samp_store_temp"] == -80.0
    assert by_sample["gold:Gb0239762"]["samp_store_temp"] is None


def test_key_with_several_values_is_reported_not_collapsed(connection, generated):
    sql, repeated, _ = generated
    assert repeated == ["derived_from"]
    assert "'derived_from'" in sql.splitlines()[1]
    _, records = sheet(connection)
    by_sample = {r["sample_id"]: r for r in records}
    assert by_sample["nmdc:procsm-11-et8gxg57"]["derived_from"] == (
        "nmdc:bsm-11-ny2ak907 | nmdc:bsm-11-s1dqva16 | nmdc:bsm-11-w8tdk409"
    )
    assert by_sample["nmdc:procsm-11-qef5nz09"]["derived_from"] == "nmdc:bsm-11-kj72y166"


def test_trino_sql_differs_only_in_how_repeated_values_are_joined(rows, generated):
    trino_sql = pivot.pivot_view_sql(rows, "sample_sheet", table="attribute", dialect="trino")[0]
    differing = [
        (d, t) for d, t in zip(generated[0].splitlines(), trino_sql.splitlines()) if d != t
    ]
    assert len(differing) == 1
    assert "array_join(array_agg(a.value ORDER BY a.id)" in differing[0][1]


def test_nmdc_biosample_becomes_rows_without_network():
    biosample = {
        "id": "nmdc:bsm-11-x",
        "type": "nmdc:Biosample",
        "depth": {"has_raw_value": "0.15 m", "has_numeric_value": 0.15, "has_unit": "m"},
        "alternative_identifiers": ["a:1", "a:2"],
        "env_medium": {"term": {"id": "ENVO:00005802", "name": "bulk soil"}},
    }
    rows = pivot.nmdc_biosamples_to_rows([biosample], {"depth": "MIXS:0000018"})
    assert [(r["key"], r["value"], r.get("numeric_value"), r.get("attribute_cv_id")) for r in rows] == [
        ("depth", "0.15 m", 0.15, "MIXS:0000018"),
        ("alternative_identifiers", "a:1", None, None),
        ("alternative_identifiers", "a:2", None, None),
        ("env_medium", "bulk soil [ENVO:00005802]", None, None),
    ]


def run_in_duckdb(rows, sql):
    con = duckdb.connect()
    con.execute(
        "CREATE TABLE attribute (id INTEGER, feature_of_interest TEXT, key TEXT, value TEXT, "
        "attribute_cv_id TEXT, numeric_value DOUBLE)"
    )
    con.executemany(
        "INSERT INTO attribute VALUES (?, ?, ?, ?, ?, ?)",
        [(i, r["feature_of_interest"], r["key"], r["value"], None, r.get("numeric_value")) for i, r in enumerate(rows, 1)],
    )
    con.execute("CREATE TABLE victim (x INTEGER)")
    con.execute(sql)
    return con


def test_key_with_newline_stays_inside_the_comment():
    key = "note\nDROP TABLE victim;\n--"
    rows = [
        {"id": 1, "feature_of_interest": "s1", "key": key, "value": "a"},
        {"id": 2, "feature_of_interest": "s1", "key": key, "value": "b"},
    ]
    sql = pivot.pivot_view_sql(rows, "v", dialect="duckdb")[0]
    before_view = sql.split("CREATE OR REPLACE VIEW")[0].splitlines()
    assert all(line.startswith("--") for line in before_view)
    con = run_in_duckdb(rows, sql)
    assert con.execute("SELECT count(*) FROM information_schema.tables WHERE table_name = 'victim'").fetchone() == (1,)


def test_column_names_never_collide():
    rows = [
        {"id": 1, "feature_of_interest": "s1", "key": "sample_id", "value": "abc"},
        {"id": 2, "feature_of_interest": "s1", "key": "Depth", "value": "1 m"},
        {"id": 3, "feature_of_interest": "s1", "key": "depth", "value": "2 m"},
    ]
    sql = pivot.pivot_view_sql(rows, "v", dialect="duckdb")[0]
    result = run_in_duckdb(rows, sql).execute("SELECT * FROM v")
    columns = [d[0] for d in result.description]
    assert columns == ["sample_id", "sample_id_2", "Depth", "depth_2"]
    assert result.fetchall() == [("s1", "abc", "1 m", "2 m")]
    assert "'depth' -> depth_2" in sql


def test_fetch_follows_the_cursor_to_the_last_page():
    pages = {
        "*": {"meta": {"next_cursor": "c2"}, "results": [{"id": "b1"}, {"id": "b2"}]},
        "c2": {"meta": {"next_cursor": None}, "results": [{"id": "b3"}]},
    }
    asked = []

    def fake_get_json(url):
        cursor = dict(p.split("=", 1) for p in url.split("?", 1)[1].split("&"))["cursor"]
        asked.append(cursor)
        return pages[cursor.replace("%2A", "*")]

    found = pivot.fetch_nmdc_biosamples("nmdc:sty-x", per_page=2, get_json=fake_get_json)
    assert [b["id"] for b in found] == ["b1", "b2", "b3"]
    assert len(asked) == 2


def test_names_that_look_like_numbers_stay_text():
    biosample = {
        "id": "nmdc:bsm-11-x",
        "samp_name": "001",
        "name": "002",
        "depth": {"has_raw_value": "0.15"},
        "temp": {"has_raw_value": "18"},
    }
    rows = pivot.nmdc_biosamples_to_rows([biosample], numeric_slots={"depth"})
    numbers = {r["key"]: r.get("numeric_value") for r in rows}
    assert numbers == {"samp_name": None, "name": None, "depth": 0.15, "temp": None}
