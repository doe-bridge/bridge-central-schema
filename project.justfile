## Add your own just recipes here. This is imported by the main justfile.

# Overriding recipes from the root justfile by adding a recipe with the same
# name in this file is not possible until a known issue in just is fixed,
# https://github.com/casey/just/issues/2540

# Regenerate docs/measurements-hackathon/raised-items.md from raised_items.yaml
raised-items:
  uv run python -m bridge_central_schema.render_raised_items

# Validate enum meanings against their source ontologies (see AGENTS.md).
[group('model development')]
validate-terms:
  uv run python -m bridge_central_schema.validate_terms

# Write a pivot view over free-standing Attribute rows: just attribute-pivot ROWS.yaml VIEW [extra options]
attribute-pivot rows view *args:
  uv run python -m bridge_central_schema.attribute_pivot_view {{rows}} --view {{view}} {{args}}

# Build examples/output/duckdb/EXAMPLE.duckdb from tests/data/container/valid/EXAMPLE.yaml, for every valid container example or the ones named: just build-example-duckdb [EXAMPLE ...]
build-example-duckdb *examples:
  uv run python -m bridge_central_schema.load_container_duckdb build --allow-refused {{examples}}

# Build the DuckDB files, then run tests/data/container/queries/EXAMPLE.sql against each and write the results to examples/output/query-results/EXAMPLE/, for every example with a query file or the ones named: just query-example-duckdb [EXAMPLE ...]
query-example-duckdb *examples: (build-example-duckdb examples)
  uv run python -m bridge_central_schema.load_container_duckdb query {{examples}}

# Remove the DuckDB files in examples/output/duckdb/ and nothing else
clean-example-duckdb:
  rm -rf examples/output/duckdb

# Remove the query results in examples/output/query-results/ and nothing else
clean-query-results:
  rm -rf examples/output/query-results

# Run every recipe in this file once and check what each one leaves behind. CI runs this after just test.
test-recipes:
  just clean-example-duckdb clean-query-results
  just query-example-duckdb
  test -n "$(ls examples/output/duckdb)" && test -n "$(ls examples/output/query-results)"
  just clean-example-duckdb clean-query-results
  test ! -e examples/output/duckdb && test ! -e examples/output/query-results
  just attribute-pivot tests/data/container/valid/Database-attribute-sample-sheet.yaml sample_sheet > /dev/null
  just raised-items
  git diff --exit-code docs/measurements-hackathon/raised-items.md
