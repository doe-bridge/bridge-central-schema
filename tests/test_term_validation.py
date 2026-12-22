"""Tests for the validate-terms gate (ber_central_schema.validate_terms).

All tests use tiny throwaway schemas and avoid prefixes with live adapters,
so they never need the network.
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
    ok, report = validate_enum_value(
        tmp_path,
        """      probe:
        meaning: UBERON:1243234234
""",
    )
    assert not ok, "term under unconfigured prefix passed validation"
    assert "UBERON" in report


def test_mixs_terms_skip_even_fabricated_ids(tmp_path):
    """MIXS terms pass unvalidated but must be reported as skipped (issue #113)."""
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

def test_skip_list_is_only_hand_verified_prefixes():
    # Every prefix here must be one no OAK adapter can serve, with its
    # hand-verification documented in validate_terms.py's docstring.
    assert SKIPPED_PREFIXES == {"MIXS", "skos"}

def test_skip_list_is_pinned():
    """The skip list only grows by deliberate review: MIXS (a LinkML
    schema, not OWL; issue #113) and credit_metadata.yaml's metadata
    vocabularies, which publish no OWL an OAK adapter can read. Each
    skipped prefix's terms must be verified by hand (AGENTS.md)."""
    assert SKIPPED_PREFIXES == {"MIXS", "DataCite", "Crossref", "commonmeta", "schema"}

def test_guard_rail_inputs_exist():
    assert DEFAULT_OAK_CONFIG.exists()
    assert DEFAULT_SCHEMA.exists()
