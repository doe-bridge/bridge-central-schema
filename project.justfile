## Add your own just recipes here. This is imported by the main justfile.

# Overriding recipes from the root justfile by adding a recipe with the same
# name in this file is not possible until a known issue in just is fixed,
# https://github.com/casey/just/issues/2540

# Regenerate docs/measurements-hackathon/raised-items.md from raised_items.yaml
raised-items:
  uv run python -m ber_central_schema.render_raised_items

# Write a pivot view over free-standing Attribute rows: just attribute-pivot ROWS.yaml VIEW [extra options]
attribute-pivot rows view *args:
  uv run python -m ber_central_schema.attribute_pivot_view {{rows}} --view {{view}} {{args}}

# Load tests/data/container/valid/EXAMPLE.yaml into examples/output/duckdb/EXAMPLE.duckdb, replacing any earlier copy, and write TSV files to examples/output/duckdb/EXAMPLE/: refused.tsv always, query-N.tsv when tests/data/container/queries/EXAMPLE.sql exists, and sample_sheet.tsv when the example has Attribute rows: just example-duckdb Database-attribute-sample-sheet
example-duckdb example:
  uv run python -m ber_central_schema.load_container_duckdb {{example}}

# Remove examples/output/duckdb/, where example-duckdb writes, and nothing else
clean-example-duckdb:
  rm -rf examples/output/duckdb
