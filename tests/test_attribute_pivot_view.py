"""Checks the pivot view that bridge_central_schema.attribute_pivot_view writes over free-standing
Attribute rows, by creating it in an in-memory DuckDB. No network.

The rows are the attribute_rows of tests/data/container/valid/Database-attribute-sample-sheet.yaml,
which come from the NMDC API records of samples already in tests/data/valid. The Attribute table here has the columns gen-sqltables makes for Attribute.
"""

import json
import urllib.parse
from pathlib import Path

import duckdb
import pytest

from bridge_central_schema import attribute_pivot_view as pivot

ROOT = Path(__file__).resolve().parent.parent
ROWS = ROOT / "tests" / "data" / "container" / "valid" / "Database-attribute-sample-sheet.yaml"

SAMPLES = [
    "nmdc:bsm-11-03dy0348",
    "nmdc:bsm-11-kj72y166",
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
    con.execute("INSERT INTO attribute VALUES (999, 'nmdc:bsm-11-other', 'ecosystem_type', 'Marine', NULL, NULL)")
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
    assert columns == [
        "sample_id",
        "ecosystem_type",
        "ecosystem_subtype",
        "alternative_identifiers",
        "analysis_type",
        "samp_store_temp",
    ]


def test_numeric_key_is_a_number_column(connection):
    types = dict(connection.execute("SELECT column_name, data_type FROM information_schema.columns WHERE table_name = 'sample_sheet'").fetchall())
    assert types["samp_store_temp"] == "DOUBLE"
    assert types["ecosystem_type"] == "VARCHAR"
    _, records = sheet(connection)
    by_sample = {r["sample_id"]: r for r in records}
    assert by_sample["nmdc:bsm-11-03dy0348"]["samp_store_temp"] == -80.0
    assert by_sample["nmdc:bsm-11-kj72y166"]["samp_store_temp"] is None


def test_key_with_several_values_is_reported_not_collapsed(connection, generated):
    sql, repeated = generated
    assert repeated == ["alternative_identifiers", "analysis_type"]
    assert "alternative_identifiers" in sql.splitlines()[1]
    _, records = sheet(connection)
    by_sample = {r["sample_id"]: r for r in records}
    assert by_sample["nmdc:bsm-11-kj72y166"]["alternative_identifiers"] == (
        "gold:Gb0191679 | gold:Gb0192126 | img.taxon:3300042852"
    )
    assert by_sample["nmdc:bsm-11-03dy0348"]["analysis_type"] == "metagenomics | natural organic matter"
    assert by_sample["nmdc:bsm-11-03dy0348"]["alternative_identifiers"] is None


def test_trino_sql_differs_only_in_how_repeated_values_are_joined(rows, generated):
    trino_sql, _ = pivot.pivot_view_sql(rows, "sample_sheet", table="attribute", dialect="trino")
    differing = [
        (d, t) for d, t in zip(generated[0].splitlines(), trino_sql.splitlines()) if d != t
    ]
    assert len(differing) == 2
    assert all("array_join(array_agg(a.value ORDER BY a.id)" in t for _, t in differing)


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


def empty_attribute_table():
    con = duckdb.connect()
    con.execute(
        "CREATE TABLE attribute (id INTEGER, feature_of_interest TEXT, key TEXT, value TEXT, "
        "attribute_cv_id TEXT, numeric_value DOUBLE)"
    )
    return con


def test_repeated_key_with_a_newline_cannot_leave_the_comment():
    key = "note\nDROP TABLE victim;\n--"
    rows = [
        {"id": 1, "feature_of_interest": "s1", "key": key, "value": "a"},
        {"id": 2, "feature_of_interest": "s1", "key": key, "value": "b"},
    ]
    sql, _ = pivot.pivot_view_sql(rows, "v", dialect="duckdb")
    con = empty_attribute_table()
    con.execute("CREATE TABLE victim (x INTEGER)")
    con.execute(sql)
    assert "victim" in [row[0] for row in con.execute("SHOW TABLES").fetchall()]


@pytest.mark.parametrize("keys", [["sample_id"], ["Name", "name"]], ids=["sample_id", "case"])
def test_keys_that_give_the_same_column_name_are_refused(keys):
    rows = [{"id": i, "feature_of_interest": "s1", "key": k, "value": "x"} for i, k in enumerate(keys, 1)]
    with pytest.raises(ValueError, match="same column name"):
        pivot.pivot_view_sql(rows, "v", dialect="duckdb")


def test_nmdc_fetch_reads_every_page(monkeypatch):
    pages = {1: [{"id": "a"}, {"id": "b"}], 2: [{"id": "c"}]}

    class Response:
        def __init__(self, body):
            self.body = body

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def read(self):
            return json.dumps(self.body).encode()

    def fake_urlopen(request, timeout):
        page = int(urllib.parse.parse_qs(urllib.parse.urlparse(request.full_url).query)["page"][0])
        return Response({"meta": {"count": 3}, "results": pages[page]})

    monkeypatch.setattr(pivot.urllib.request, "urlopen", fake_urlopen)
    assert [b["id"] for b in pivot.fetch_nmdc_biosamples("nmdc:sty-x", per_page=2)] == ["a", "b", "c"]


def test_numeric_looking_text_stays_text():
    rows = pivot.nmdc_biosamples_to_rows([{"id": "nmdc:bsm-11-x", "samp_name": "001"}])
    assert [(r["key"], r["value"], r.get("numeric_value")) for r in rows] == [("samp_name", "001", None)]


def test_no_rows_is_an_error_not_broken_sql():
    with pytest.raises(ValueError, match="no Attribute rows"):
        pivot.pivot_view_sql([], "v", dialect="duckdb")
