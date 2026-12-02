"""Check that contig collection references in the feature model examples are declared CURIEs.

The collection_id note in ber_feature_model.yaml says to use a CURIE when the identifier has
one. Every source in the examples (NMDC and JGI IMG) has a prefix, so a bare number such as
'3300041587' in collection_id or member_of is a mistake in the example.
"""

import glob
import os
from pathlib import Path

import pytest
import yaml
from linkml_runtime.utils.schemaview import SchemaView

ROOT = Path(__file__).parent.parent
SCHEMA = ROOT / "src" / "ber_central_schema" / "schema" / "ber_central_schema.yaml"
DATASET_EXAMPLES = sorted(glob.glob(os.path.join(Path(__file__).parent, "data", "valid", "Dataset-*.yaml")))


@pytest.fixture(scope="module")
def declared_prefixes():
    """Collect every prefix declared by the root schema and its imports."""
    sv = SchemaView(str(SCHEMA))
    prefixes = set()
    for name in sv.imports_closure():
        prefixes.update(sv.schema_map[name].prefixes.keys())
    return prefixes


def collection_references(data):
    """Yield every collection_id and member_of value in one Dataset example."""
    for collection in data.get("contig_collections") or []:
        yield "collection_id", collection.get("collection_id")
    for contig in data.get("contigs") or []:
        for value in contig.get("member_of") or []:
            yield "member_of", value


def problems(data, declared_prefixes):
    """List each collection reference that is not a CURIE with a declared prefix."""
    found = []
    for slot, value in collection_references(data):
        value = str(value)
        prefix = value.split(":", 1)[0] if ":" in value else None
        if prefix not in declared_prefixes:
            found.append(f"{slot} value {value!r} is not a CURIE with a declared prefix")
    return found


@pytest.mark.parametrize("filepath", DATASET_EXAMPLES, ids=lambda p: Path(p).name)
def test_collection_references_are_declared_curies(filepath, declared_prefixes):
    """Every collection_id and member_of value is a CURIE with a declared prefix."""
    with open(filepath) as handle:
        data = yaml.safe_load(handle)
    assert problems(data, declared_prefixes) == []


@pytest.mark.parametrize(
    "value",
    ["3300041587", "nosuchprefix:3300041587"],
    ids=["bare IMG Taxon OID", "undeclared prefix"],
)
def test_bad_collection_references_are_found(value, declared_prefixes):
    """Negative controls: a bare id, as Dataset-005.yaml first had, and an undeclared prefix."""
    data = {"contig_collections": [{"collection_id": value}], "contigs": [{"member_of": [value]}]}
    assert len(problems(data, declared_prefixes)) == 2
