"""CONTRIBUTING.md asks that multivalued slots be named as plurals.

Issue #150 found 19 multivalued slots with singular names; they were renamed,
and this test keeps new ones out. It checks every slot and attribute in the
container schema's import closure, which covers every module.
"""

from pathlib import Path

from linkml_runtime import SchemaView

CONTAINER_SCHEMA = (
    Path(__file__).resolve().parent.parent
    / "src"
    / "bridge_central_schema"
    / "schema"
    / "bridge_central_schema_container.yaml"
)

# Words that are plural (or denote a collection) without ending in "s".
# Add to this set rather than weakening the ends-with-"s" check.
IRREGULAR_PLURALS = {
    "children",
    "criteria",
    "data",
    "metadata",
    "taxa",
}


def is_plural(slot_name: str) -> bool:
    """The last word of the name ends in "s" or is a known irregular plural."""
    last_word = slot_name.split("_")[-1]
    return last_word.endswith("s") or last_word in IRREGULAR_PLURALS


def test_multivalued_slots_are_named_as_plurals():
    view = SchemaView(str(CONTAINER_SCHEMA))
    multivalued = {slot.name for slot in view.all_slots(attributes=True).values() if slot.multivalued}
    # slot_usage can make a slot multivalued in one class only, so check induced slots too.
    for class_name in view.all_classes():
        multivalued.update(slot.name for slot in view.class_induced_slots(class_name) if slot.multivalued)
    singular = sorted(name for name in multivalued if not is_plural(name))
    assert not singular, (
        "CONTRIBUTING.md asks that multivalued slots be named as plurals, "
        f"but these are not: {singular}. Rename them, or add a genuinely "
        "irregular plural to IRREGULAR_PLURALS in this test."
    )
