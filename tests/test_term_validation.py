"""The ontology-term guard rail itself: a fabricated or unknown term must fail.

`just validate-terms` (and the validate-terms CI job) runs linkml-term-validator
in strict mode with the repo's oak_config.yaml and seed cache. These tests pin
the properties that make that check binding, using the same config and cache,
so a validator or config change that would let a hallucinated id through again
(as in PR #90) fails here first. They validate tiny throwaway schemas, never
touch prefixes that have a live adapter, and so never need the network.
"""

import shutil
from pathlib import Path

import pytest
from linkml_term_validator.models import SeverityLevel, ValidationConfig
from linkml_term_validator.validator import EnumValidator

REPO_ROOT = Path(__file__).parent.parent
OAK_CONFIG = REPO_ROOT / "oak_config.yaml"
CACHE_DIR = REPO_ROOT / ".linkml-term-validator-cache"


def validate_enum_value(tmp_path: Path, value_yaml: str) -> list:
    """Validate a one-enum schema exactly as `just validate-terms` would.

    The repo's seed cache is copied into tmp_path because the validator
    creates prefix directories inside its cache dir even on lookups.
    """
    cache_copy = tmp_path / "cache"
    shutil.copytree(CACHE_DIR, cache_copy)
    schema = tmp_path / "schema.yaml"
    schema.write_text(
        f"""---
id: https://example.org/term-validation-test
name: term-validation-test
prefixes:
  linkml: https://w3id.org/linkml/
  MIXS: https://w3id.org/mixs/
  UBERON: http://purl.obolibrary.org/obo/UBERON_
default_range: string
imports:
  - linkml:types
enums:
  ProbeEnum:
    permissible_values:
{value_yaml}
"""
    )
    validator = EnumValidator(
        ValidationConfig(
            strict_mode=True,
            oak_config_path=OAK_CONFIG,
            cache_dir=cache_copy,
        )
    )
    result = validator.validate_schema(schema)
    return [i for i in result.issues if i.severity == SeverityLevel.ERROR]


def test_fabricated_term_under_seeded_prefix_fails(tmp_path):
    """A made-up id under a cache-only prefix (MIxS) is an error."""
    errors = validate_enum_value(
        tmp_path,
        """      probe:
        meaning: MIXS:9999999
""",
    )
    assert errors, "fabricated MIXS id passed validation"


def test_unknown_prefix_fails(tmp_path):
    """A term whose prefix has no adapter and no cache is an error, not a skip."""
    errors = validate_enum_value(
        tmp_path,
        """      probe:
        meaning: UBERON:1243234234
""",
    )
    assert errors, "term under unconfigured prefix passed validation"


def test_label_mismatch_fails(tmp_path):
    """A real id whose label matches nothing on the value is an error."""
    errors = validate_enum_value(
        tmp_path,
        """      something_unrelated:
        meaning: MIXS:0010011
""",
    )
    assert errors, "mislabeled term passed validation"


def test_verified_term_with_matching_alias_passes(tmp_path):
    """A seeded id whose label appears on the value validates clean."""
    errors = validate_enum_value(
        tmp_path,
        """      mag:
        meaning: MIXS:0010011
        aliases:
          - MIMAG
""",
    )
    assert errors == []


@pytest.mark.parametrize("path", [OAK_CONFIG, CACHE_DIR / "mixs" / "terms.csv"])
def test_guard_rail_inputs_exist(path):
    """The config and seed cache the CI job depends on are in the repo."""
    assert path.exists()
