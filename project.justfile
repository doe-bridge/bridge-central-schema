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

# Folder the DuckDB recipes write to. It is under examples/output/, which git ignores.
example_duckdb_dir := "examples/output/duckdb"

# Load a container example into examples/output/duckdb/EXAMPLE.duckdb, replacing any earlier copy, and write its refused rows and any results as TSV files in examples/output/duckdb/EXAMPLE/: just load-example-duckdb Database-attribute-sample-sheet [--allow-refused]
load-example-duckdb example *args:
  mkdir -p {{example_duckdb_dir}}
  rm -rf {{example_duckdb_dir}}/{{example}}.duckdb {{example_duckdb_dir}}/{{example}}
  uv run python -m ber_central_schema.load_container_duckdb tests/data/container/valid/{{example}}.yaml {{example_duckdb_dir}}/{{example}}.duckdb --results-dir {{example_duckdb_dir}}/{{example}} {{args}}

# Remove examples/output/duckdb/, where the DuckDB recipes write their databases and TSV files, and nothing else
clean-example-duckdb:
  rm -rf {{example_duckdb_dir}}

# Load a container example and write the result of each query in tests/data/container/queries/EXAMPLE.sql, if that file exists, as examples/output/duckdb/EXAMPLE/query-N.tsv: just query-example Database-credit-grow-and-blue-hole
query-example example: (load-example-duckdb example "--allow-refused" if path_exists(justfile_directory() / "tests/data/container/queries" / example + ".sql") == "true" { "--query tests/data/container/queries/" + example + ".sql" } else { "" })

# Load a container example and write the sample sheet the attribute pivot view makes from its Attribute rows as examples/output/duckdb/EXAMPLE/sample_sheet.tsv: just pivot-example Database-attribute-sample-sheet
pivot-example example: (load-example-duckdb example "--allow-refused --pivot-view sample_sheet")
