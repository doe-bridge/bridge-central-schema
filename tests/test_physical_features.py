"""PhysicalFeature positions and single-fault example validation."""

from pathlib import Path

import pytest
import yaml
from linkml.validator import Validator
from linkml.validator.plugins import JsonschemaValidationPlugin
from linkml_runtime import SchemaView

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "tests" / "data"
SCHEMA = ROOT / "src" / "bridge_central_schema" / "schema" / "physical_features.yaml"

# Synthetic positions include zero to verify that it counts as supplied.
WGS84 = {"latitude": 0, "longitude": 0}
ALTERNATE = {
    "alt_coordinate_x": 0,
    "alt_coordinate_y": 0,
    "alt_coordinate_reference_system": "local",
    "alt_coordinate_unit": "meter",
}
BASE = {
    "id": "urn:uuid:cca1477d-cf51-5d35-a669-b430afa281c4",
    "name": "Synthetic physical feature",
    "description": "Synthetic feature for coordinate validation.",
}
GEOMETRIES = [
    ("point", "[0,0]"),
    ("curve", "[[0,0],[1,1]]"),
    ("surface", "[[[0,0],[1,0],[0,1],[0,0]]]"),
]
EXAMPLES = sorted(DATA.glob("*/PhysicalFeature-*.yaml"))


@pytest.fixture(scope="module")
def validator():
    view = SchemaView(str(SCHEMA))
    view.merge_imports()
    return Validator(
        view.schema, validation_plugins=[JsonschemaValidationPlugin(closed=True)]
    )


@pytest.mark.parametrize("mask", range(64), ids=lambda mask: f"fields-{mask:06b}")
def test_coordinate_field_combinations(validator, mask):
    """Only a complete WGS84 pair or alternate suite supplies a valid position."""
    fields = {**WGS84, **ALTERNATE}
    coordinates = {
        field: value
        for index, (field, value) in enumerate(fields.items())
        if mask & (1 << index)
    }
    expected_valid = set(coordinates) in (set(WGS84), set(ALTERNATE))
    errors = validator.validate(
        {**BASE, **coordinates}, target_class="PhysicalFeature"
    ).results
    assert (not errors) == expected_valid, [error.message for error in errors]


@pytest.mark.parametrize("shape", ["point", "curve", "surface"])
@pytest.mark.parametrize("coordinates", [WGS84, ALTERNATE], ids=["wgs84", "alternate"])
def test_position_for_each_shape(validator, shape, coordinates):
    """Curves and surfaces can use a representative point without geometry text."""
    errors = validator.validate(
        {**BASE, "physical_feature_shape": shape, **coordinates},
        target_class="PhysicalFeature",
    ).results
    assert not errors, [error.message for error in errors]


@pytest.mark.parametrize("shape,geometry", GEOMETRIES, ids=["point", "curve", "surface"])
def test_geometry_alone_does_not_supply_position(validator, shape, geometry):
    data = {**BASE, "physical_feature_shape": shape, "location_coordinates": geometry}
    errors = validator.validate(data, target_class="PhysicalFeature").results
    assert len(errors) == 1, [error.message for error in errors]
    assert not validator.validate(
        {**data, **WGS84}, target_class="PhysicalFeature"
    ).results


@pytest.mark.parametrize("value", [-1, 0, 1], ids=["negative", "zero", "positive"])
@pytest.mark.parametrize(
    "fields,remaining_errors",
    [
        (("vertical_position",), 0),
        (("vertical_position_bottom",), 1),
        (("vertical_position_top",), 1),
        (("vertical_position_bottom", "vertical_position_top"), 0),
    ],
    ids=["single", "bottom-only", "top-only", "interval"],
)
def test_numeric_vertical_positions_require_reference(
    validator, fields, remaining_errors, value
):
    """Each numeric position triggers one reference error, including zero."""
    data = {**BASE, **WGS84, **{field: value for field in fields}}
    errors = validator.validate(data, target_class="PhysicalFeature").results
    message = "'vertical_position_reference' is a required property"
    assert sum(message in error.message for error in errors) == 1
    assert len(errors) == remaining_errors + 1, [error.message for error in errors]

    errors = validator.validate(
        {**data, "vertical_position_reference": "ground_surface"},
        target_class="PhysicalFeature",
    ).results
    assert len(errors) == remaining_errors, [error.message for error in errors]
    assert all(message not in error.message for error in errors)


@pytest.mark.parametrize("reference", [None, "ground_surface"])
def test_vertical_reference_optional_without_numeric_positions(validator, reference):
    data = {**BASE, **WGS84}
    if reference is not None:
        data["vertical_position_reference"] = reference
    errors = validator.validate(data, target_class="PhysicalFeature").results
    assert not errors, [error.message for error in errors]


@pytest.mark.parametrize("path", EXAMPLES, ids=lambda path: path.name)
def test_physical_feature_example(validator, path):
    data = yaml.safe_load(path.read_text())
    errors = validator.validate(data, target_class="PhysicalFeature").results
    expected_errors = 0 if path.parent.name == "valid" else 1
    assert len(errors) == expected_errors, [error.message for error in errors]
