"""Checks that the repo's own SQL build makes no table for a class that never
holds a row: an abstract class or a mixin.

The build is gen-project with config.yaml, so the options come from the
sqltable entry of its generator_args.
"""

import re
from pathlib import Path

import pytest
import yaml
from linkml.generators.sqltablegen import SQLTableGenerator
from linkml_runtime import SchemaView

ROOT = Path(__file__).resolve().parent.parent
MAIN_SCHEMA = ROOT / "src" / "bridge_central_schema" / "schema" / "bridge_central_schema.yaml"
CONFIG = ROOT / "config.yaml"


def table_names(ddl: str) -> list[str]:
    return re.findall(r'CREATE TABLE "?(\w+)"?', ddl)


@pytest.fixture(scope="module")
def sqltable_args():
    return yaml.safe_load(CONFIG.read_text())["generator_args"]["sqltable"]


@pytest.fixture(scope="module")
def main_view():
    return SchemaView(str(MAIN_SCHEMA))


@pytest.fixture(scope="module")
def build_tables(sqltable_args):
    return table_names(SQLTableGenerator(str(MAIN_SCHEMA), **sqltable_args).serialize())


@pytest.mark.xfail(strict=True, reason="Tables for abstract classes are on again until a step before SQL generation makes a copy of the schema without abstract classes and mixins. See https://github.com/linkml/linkml/issues/4166")
def test_config_turns_off_abstract_class_tables(sqltable_args):
    assert sqltable_args.get("generate_abstract_class_ddl") is False


def test_every_mixin_is_abstract(main_view):
    """generate_abstract_class_ddl skips only abstract classes, so a mixin
    that is not also abstract would still get a table."""
    mixins = [c.name for c in main_view.all_classes().values() if c.mixin]
    assert mixins, "the schema has no mixins, so this test would pass for the wrong reason"
    assert [m for m in mixins if not main_view.get_class(m).abstract] == []


@pytest.mark.xfail(strict=True, reason="Tables for abstract classes are on again until a step before SQL generation makes a copy of the schema without abstract classes and mixins. See https://github.com/linkml/linkml/issues/4166")
def test_no_table_for_an_abstract_class_or_mixin(main_view, build_tables):
    no_rows = [c.name for c in main_view.all_classes().values() if c.abstract or c.mixin]
    assert no_rows, "the schema has no abstract classes or mixins, so this test would pass for the wrong reason"
    assert [name for name in no_rows if name in build_tables] == []


def test_every_other_class_keeps_its_table(main_view, build_tables):
    concrete = [c.name for c in main_view.all_classes().values() if not (c.abstract or c.mixin)]
    assert [name for name in concrete if name not in build_tables] == []
