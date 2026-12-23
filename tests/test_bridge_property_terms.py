"""Every bridge_property: ID used in examples or mappings must be defined in the term list.

Measurements, experimental factors, and dataset variables draw from it."""

import csv
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
TERMS = ROOT / "src" / "bridge_central_schema" / "terms" / "bridge_property.tsv"
MAPPINGS = ROOT / "src" / "bridge_central_schema" / "mappings" / "observed_property.sssom.tsv"
DATA_DIR = Path(__file__).parent / "data"


def defined_ids():
    with TERMS.open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert all(r["label"] and r["definition"] for r in rows), "every term needs a label and a definition"
    return {r["id"] for r in rows}


def property_ids(document):
    """Read scalar property references, including rows nested in a Database."""
    if isinstance(document, dict):
        found = {
            value for key, value in document.items()
            if key in {"observed_property", "factor_property", "variable_measured"} and isinstance(value, str)
        }
        for value in document.values():
            found.update(property_ids(value))
        return found
    if isinstance(document, list):
        return {identifier for row in document for identifier in property_ids(row)}
    return set()


def test_example_ids_are_defined():
    defined = defined_ids()
    used = set()
    # Counter-examples under invalid/ may use deliberately undefined properties.
    for path in sorted(p for p in DATA_DIR.rglob("*.yaml") if "invalid" not in p.parts):
        identifiers = property_ids(yaml.safe_load(path.read_text()))
        assert identifiers - defined == set(), f"{path}: undefined property IDs: {identifiers - defined}"
        used.update(identifiers)
    assert used, "no property references found, so this check could not fail"


@pytest.mark.parametrize("in_container", [False, True])
@pytest.mark.parametrize(
    "property_slot, rows_slot",
    [
        ("observed_property", "measurement_rows"),
        ("factor_property", "experimental_factor_rows"),
        ("variable_measured", "dataset_variable_measured_association_rows"),
    ],
)
def test_membership_check_detects_well_formed_undefined_property(in_container, property_slot, rows_slot):
    """A valid CURIE shape alone must not pass the example vocabulary check."""
    unknown = "bridge_property:undefined_test_property"
    document = {property_slot: unknown}
    if in_container:
        document = {rows_slot: [document]}
    assert property_ids(document) - defined_ids() == {unknown}


def test_mapping_subjects_are_defined():
    with MAPPINGS.open() as f:
        lines = [line for line in f if not line.startswith("#")]
    subjects = {row["subject_id"] for row in csv.DictReader(lines, delimiter="\t")}
    assert subjects - defined_ids() == set()
