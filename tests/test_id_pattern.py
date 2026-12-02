"""Check which id values the schema blocks, as described on docs/identifiers.md.

Two checks together decide whether an id is blocked: the pattern on the id
slot, run by LinkML's validator as linkml-validate runs it, and the rule that
a CURIE's prefix is declared, from tests/test_prefixes.py.
"""

import pytest
from linkml.validator import Validator
from linkml.validator.plugins import JsonschemaValidationPlugin

from .test_prefixes import CURIE, SCHEMA, URN_SCHEME, _declared


@pytest.fixture(scope="module")
def validator():
    return Validator(str(SCHEMA), validation_plugins=[JsonschemaValidationPlugin(closed=True)])


@pytest.fixture(scope="module")
def declared():
    return _declared()


def _not_yet(reason):
    return pytest.mark.xfail(strict=True, reason=reason)


# Each case is (value, whether the schema should block it).
CASES = [
    ("", True),
    (" ", True),
    ("\t", True),
    ("😀", True),
    (":::", True),
    ("a:b:c", True),
    ("has spaces not a curie", True),
    ("x", True),
    ("123", True),
    ("Gb0239762", True),
    ("gold:", True),
    ("nosuchprefix:abc", True),
    pytest.param("example:beach-001", True, marks=_not_yet(
        "rule 9 bans example:, but measurements.yaml still declares it for Measurement examples")),
    pytest.param("urn:uuid:123", True, marks=_not_yet(
        "the pattern checks only prefix:local, and the prefix test skips URNs")),
    pytest.param("http://", True, marks=_not_yet(
        "the pattern checks only prefix:local, and the prefix test skips full URIs")),
    ("gold:Gb0239762", False),
    ("nmdc:bsm-11-03dy0348", False),
    ("nmdc:procsm-11-et8gxg57", False),
    ("urn:uuid:5b0c6c1e-0000-4000-8000-000000000001", False),
    ("https://gold.jgi.doe.gov/biosample?id=Gb0239762", False),
]


def _blocked(value, validator, declared):
    report = validator.validate({"id": value, "name": "test sample"}, "Sample")
    if any(r.severity.value == "ERROR" for r in report.results):
        return True
    match = CURIE.match(value)
    if not match or match.group(2).startswith("//") or match.group(1).lower() == URN_SCHEME:
        return False
    return match.group(1) not in declared


@pytest.mark.parametrize("value, should_block", CASES)
def test_id_value(value, should_block, validator, declared):
    assert _blocked(value, validator, declared) == should_block
