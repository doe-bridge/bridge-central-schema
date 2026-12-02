"""Check that every counter-example in tests/data/invalid fails validation for one reason.

linkml-run-examples (just test) writes counter-examples into examples/output/README.md but does
not fail when one of them validates. CONTRIBUTING.md asks that each invalid example be invalid
for one single reason, so each file here must give exactly one validation error.
"""

from pathlib import Path

import pytest
from linkml.validator import validate_file
from linkml_runtime.utils.schemaview import SchemaView

ROOT = Path(__file__).parent.parent
SCHEMA = ROOT / "src" / "ber_central_schema" / "schema" / "ber_central_schema.yaml"
INVALID_FILES = sorted((Path(__file__).parent / "data" / "invalid").glob("*.yaml"))


@pytest.fixture(scope="module")
def merged_schema():
    """The root schema with its imports merged, so validation does not depend on the working directory."""
    sv = SchemaView(str(SCHEMA))
    sv.merge_imports()
    return sv.schema


def errors(path, schema):
    """Validate one example file against the class named by the part of its file name before the first hyphen."""
    target_class = path.stem.split("-")[0]
    return validate_file(str(path), schema, target_class=target_class).results


@pytest.mark.parametrize("path", INVALID_FILES, ids=lambda p: p.name)
def test_counter_example_fails_for_one_reason(path, merged_schema):
    """Each counter-example gives exactly one validation error."""
    found = errors(path, merged_schema)
    assert len(found) == 1, [result.message for result in found]


def test_strand_word_form_fails_on_strand(merged_schema):
    """The Club Lake 6 counter-example fails because StrandEnum does not take the word plus."""
    found = errors(Path(__file__).parent / "data" / "invalid" / "Dataset-strand-word-form.yaml", merged_schema)
    assert [result.message for result in found] == ["'plus' is not one of ['+', '-', '.', '?'] in /features/0/strand"]
