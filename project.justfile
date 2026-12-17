## Add your own just recipes here. This is imported by the main justfile.

# Overriding recipes from the root justfile by adding a recipe with the same
# name in this file is not possible until a known issue in just is fixed,
# https://github.com/casey/just/issues/2540

# Regenerate docs/measurements-hackathon/raised-items.md from raised_items.yaml
raised-items:
  uv run python -m ber_central_schema.render_raised_items

# Validate every enum meaning against its source ontology (id resolves, label
# matches); MIXS terms are skipped pending issue #113. Required before any PR
# that touches ontology terms; see AGENTS.md.
[group('model development')]
validate-terms:
  uv run python -m ber_central_schema.validate_terms

# Write a pivot view over free-standing Attribute rows: just attribute-pivot ROWS.yaml VIEW [extra options]
attribute-pivot rows view *args:
  uv run python -m ber_central_schema.attribute_pivot_view {{rows}} --view {{view}} {{args}}

