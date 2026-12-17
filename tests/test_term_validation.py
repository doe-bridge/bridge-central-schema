"""The ontology-term guard rail itself: unvalidatable terms must not pass silently.

`just validate-terms` (and the validate-terms CI job) runs
ber_central_schema.validate_terms over the full schema. These tests pin the
policy that makes it binding: a term under a prefix with no adapter fails
unless the prefix is on the explicit skip list, and anything the validator
flags fails. They validate tiny throwaway schemas, never touch a prefix that
has a live adapter, and so never need the network.

MIXS is the one skipped prefix (issue #113): those terms pass UNVALIDATED,
which is deliberate and loud, and one test documents exactly that gap.
"""

from pathlib import Path

from ber_central_schema.validate_terms import (
    DEFAULT_OAK_CONFIG,
    DEFAULT_SCHEMA,
    SKIPPED_PREFIXES,
    validate,
)


def validate_enum_value(tmp_path: Path, value_yaml: str) -> tuple[bool, str]:
    """Validate a one-enum schema exactly as `just validate-terms` would."""
    schema = tmp_path / "schema.yaml"
    schema.write_text(
        f"""---
id: https://example.org/term-validation-test
name: term-validation-test
prefixes:
  linkml: https://w3id.org/linkml/
  MIXS: https://w3id.org/mixs/
  UBERON: http://purl.obolibrary.org/obo/UBERON_
  FAKE: https://example.org/fake/
default_range: string
imports:
  - linkml:types
enums:
  ProbeEnum:
    permissible_values:
{value_yaml}
"""
    )
    return validate(schema, cache_dir=tmp_path / "cache")


def test_unknown_prefix_fails(tmp_path):
    """A term whose prefix has no adapter and no skip-list entry is a failure."""
    ok, report = validate_enum_value(
        tmp_path,
        """      probe:
        meaning: UBERON:1243234234
""",
    )
    assert not ok, "term under unconfigured prefix passed validation"
    assert "UBERON" in report


def test_mixs_terms_skip_even_fabricated_ids(tmp_path):
    """MIXS terms pass unvalidated — the deliberate, documented gap (issue #113).

    Even a fabricated id passes, which is why AGENTS.md requires hand
    verification of every MIXS id in review. The run must still say loudly
    which terms it skipped.
    """
    ok, report = validate_enum_value(
        tmp_path,
        """      probe:
        meaning: MIXS:9999999
""",
    )
    assert ok
    assert "MIXS:9999999" in report
    assert "NOT validated" in report


def test_cached_label_mismatch_fails(tmp_path):
    """A resolvable term whose label matches nothing on the value is a failure."""
    cache = tmp_path / "cache" / "fake"
    cache.mkdir(parents=True)
    (cache / "terms.csv").write_text(
        "curie,label,retrieved_at\nFAKE:0000001,entirely different label,2026-12-16\n"
    )
    ok, report = validate_enum_value(
        tmp_path,
        """      probe:
        meaning: FAKE:0000001
""",
    )
    assert not ok, "mislabeled term passed validation"


def test_skip_list_is_only_mixs():
    """Growing the skip list is a policy change; it must be a conscious one."""
    assert SKIPPED_PREFIXES == {"MIXS"}


def test_guard_rail_inputs_exist():
    """The config and entry point the CI job depends on are in the repo."""
    assert DEFAULT_OAK_CONFIG.exists()
    assert DEFAULT_SCHEMA.exists()
