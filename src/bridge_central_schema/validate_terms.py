"""Ontology-term validation gate behind `just validate-terms` and CI.

Fails on any linkml-term-validator error or warning, and on any term whose
prefix has no adapter in oak_config.yaml unless the prefix is in
SKIPPED_PREFIXES. Skipped terms are reported but not validated.

MIXS is skipped: no OAK adapter can read MIxS (a LinkML schema, not OWL).
skos is skipped: SKOS is a W3C vocabulary, not an OBO ontology, so no
sqlite:obo adapter serves it; the five skos match predicates are verified
by hand against https://www.w3.org/TR/skos-reference/#mapping.
See https://github.com/doe-bridge/bridge-central-schema/issues/113 and
https://github.com/INCATools/ontology-access-kit/issues/963.

DataCite, Crossref, commonmeta and schema (schema.org) are skipped:
credit_metadata.yaml grounds its enums in these metadata vocabularies,
which are term lists without an OWL release OAK can read. Verify a
skipped term by hand against the vocabulary's own published source
(DataCite Metadata Schema, Crossref metadata docs, commonmeta.org,
schema.org) before it goes into a PR, as AGENTS.md says for MIXS.
"""

import sys
from pathlib import Path

from linkml_term_validator.models import SeverityLevel, ValidationConfig
from linkml_term_validator.validator import EnumValidator

SKIPPED_PREFIXES = frozenset(
    {"MIXS", "DataCite", "Crossref", "commonmeta", "schema", "skos"}
)

REPO_ROOT = Path(__file__).parents[2]
DEFAULT_SCHEMA = (
    REPO_ROOT / "src/bridge_central_schema/schema/bridge_central_schema_container.yaml"
)
DEFAULT_OAK_CONFIG = REPO_ROOT / "oak_config.yaml"
DEFAULT_CACHE_DIR = REPO_ROOT / ".linkml-term-validator-cache"


def validate(
    schema_path: Path,
    oak_config_path: Path = DEFAULT_OAK_CONFIG,
    cache_dir: Path = DEFAULT_CACHE_DIR,
) -> tuple[bool, str]:
    """Validate one schema's enum meanings. Returns (ok, human report)."""
    validator = EnumValidator(
        ValidationConfig(oak_config_path=oak_config_path, cache_dir=cache_dir)
    )
    result = validator.validate_schema(Path(schema_path))

    errors = [i for i in result.issues if i.severity == SeverityLevel.ERROR]
    warnings = [i for i in result.issues if i.severity == SeverityLevel.WARNING]
    skipped = [
        i
        for i in result.issues
        if i.severity == SeverityLevel.INFO
        and i.meaning
        and i.meaning.split(":")[0] in SKIPPED_PREFIXES
    ]
    disallowed_prefixes = set(validator.get_unknown_prefixes()) - SKIPPED_PREFIXES

    lines = [
        f"Term validation for {schema_path}",
        f"  enums: {result.total_enums_checked}"
        f"  values: {result.total_values_checked}"
        f"  meanings: {result.total_meanings_checked}",
    ]
    for issue in errors + warnings:
        lines.append(
            f"  {issue.severity.value.upper()} {issue.enum_name}.{issue.value_name}:"
            f" {issue.message}"
            + (
                f" (expected {issue.expected_label!r}, got {issue.actual_label!r})"
                if issue.actual_label
                else ""
            )
        )
    if skipped:
        lines.append(
            "  Skipped, NOT validated (verify by hand, see issue #113):"
        )
        for issue in skipped:
            lines.append(f"    {issue.enum_name}.{issue.value_name}: {issue.meaning}")
    if disallowed_prefixes:
        lines.append(
            "  FAIL: terms under prefixes with no adapter and no skip-list entry: "
            + ", ".join(sorted(disallowed_prefixes))
        )
        lines.append(
            "  Add an adapter for the prefix to oak_config.yaml, or add it to"
            " SKIPPED_PREFIXES in validate_terms.py."
        )

    ok = not errors and not warnings and not disallowed_prefixes
    lines.append("OK" if ok else "FAILED")
    return ok, "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    schema = Path(args[0]) if args else DEFAULT_SCHEMA
    ok, report = validate(schema)
    print(report)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
