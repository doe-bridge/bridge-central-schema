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

# Folder the load-example-duckdb recipe writes to. It is under examples/output/, which git ignores.
example_duckdb_dir := "examples/output/duckdb"

# Load a container example into examples/output/duckdb/EXAMPLE.duckdb, replacing any earlier copy: just load-example-duckdb Database-attribute-sample-sheet [--allow-refused]
load-example-duckdb example *args:
  mkdir -p {{example_duckdb_dir}}
  rm -f {{example_duckdb_dir}}/{{example}}.duckdb
  uv run python -m ber_central_schema.load_container_duckdb tests/data/container/valid/{{example}}.yaml {{example_duckdb_dir}}/{{example}}.duckdb {{args}}

# Remove examples/output/duckdb/, where load-example-duckdb writes, and nothing else
clean-example-duckdb:
  rm -rf {{example_duckdb_dir}}

# Load a container example into examples/output/duckdb/EXAMPLE.duckdb, replacing any earlier copy, and run its queries, if it has a queries file: just query-example Database-attribute-sample-sheet
query-example example:
  mkdir -p {{example_duckdb_dir}}
  rm -f {{example_duckdb_dir}}/{{example}}.duckdb
  uv run python -m ber_central_schema.load_container_duckdb tests/data/container/valid/{{example}}.yaml {{example_duckdb_dir}}/{{example}}.duckdb --allow-refused {{ if path_exists(justfile_directory() / "tests/data/container/queries" / example + ".sql") == "true" { "--query tests/data/container/queries/" + example + ".sql" } else { "" } }}

# Load a container example into examples/output/duckdb/EXAMPLE.duckdb, replacing any earlier copy, and print the sample sheet the attribute pivot view makes from its Attribute rows: just pivot-example Database-attribute-sample-sheet
pivot-example example:
  mkdir -p {{example_duckdb_dir}}
  rm -f {{example_duckdb_dir}}/{{example}}.duckdb
  uv run python -m ber_central_schema.load_container_duckdb tests/data/container/valid/{{example}}.yaml {{example_duckdb_dir}}/{{example}}.duckdb --allow-refused --pivot-view sample_sheet
