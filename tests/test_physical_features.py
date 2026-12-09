"""Tests for physical-feature coordinate groups."""

import pytest
import yaml

from tests.test_counter_examples import errors, merged_schema


@pytest.mark.parametrize(
    "slot,value,missing",
    [
        ("alt_coordinate_x", 0, "alt_coordinate_y"),
        ("alt_coordinate_y", 0, "alt_coordinate_reference_system"),
        ("alt_coordinate_reference_system", "local", "alt_coordinate_unit"),
        ("alt_coordinate_unit", "meter", "alt_coordinate_x"),
    ],
)
def test_single_alternate_coordinate_requires_other_fields(slot, value, missing, tmp_path, merged_schema):
    path = tmp_path / "PhysicalFeature-partial.yaml"
    path.write_text(
        yaml.safe_dump(
            {
                "id": "urn:uuid:8ffdb526-6d07-5756-97a6-be7ef5e1f430",
                "name": "Partial alternate position",
                "description": "A feature with one alternate coordinate field.",
                slot: value,
            }
        )
    )
    messages = [result.message for result in errors(path, merged_schema)]
    assert len(messages) == 1
    assert f"'{missing}' is a required property" in messages[0]
