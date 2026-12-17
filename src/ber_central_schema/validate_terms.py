"""The ontology-term validation gate behind `just validate-terms` and CI.

Wraps linkml-term-validator so the policy lives in one place: every enum
meaning must resolve in its source ontology with a label that matches the
permissible value, except for prefixes on the explicit skip list, which are
reported but not validated. Any error, any warning, or any unvalidated term
under a prefix NOT on the skip list fails the run — so a term under a new
prefix cannot pass silently; someone has to either wire an adapter into
oak_config.yaml or consciously extend the skip list.

MIXS is skipped because no OAK adapter can read MIxS, which is published as
a LinkML schema rather than OWL. Every MIXS id therefore has to be verified
by hand in review until that changes. See
https://github.com/doe-bridge/bridge-central-schema/issues/113 and the
upstream request https://github.com/INCATools/ontology-access-kit/issues/963.
"""

import sys
from pathlib import Path

from linkml_term_validator.models import SeverityLevel, ValidationConfig
from linkml_term_validator.validator import EnumValidator

SKIPPED_PREFIXES = frozenset({"MIXS"})

REPO_ROOT = Path(__file__).parents[2]
DEFAULT_SCHEMA = (
    REPO_ROOT / "src/ber_central_schema/schema/ber_central_schema_container.yaml"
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
            "  Add an adapter for the prefix to oak_config.yaml, or (consciously)"
            " add it to SKIPPED_PREFIXES in validate_terms.py."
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
