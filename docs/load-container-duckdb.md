# Load container examples into DuckDB

`ber_central_schema.load_container_duckdb` (in `src/ber_central_schema/load_container_duckdb.py`) loads one container example, a YAML `Database` document from `tests/data/container/valid/`, into DuckDB. The tables are the ones `gen-sqltables` makes from `src/ber_central_schema/schema/ber_central_schema_container.yaml`, with the sqltable options in `config.yaml`. No table is named in the code: the loader walks the schema to decide which table each record and value goes to.

## Run it

```
just example-duckdb Database-attribute-sample-sheet
```

loads `tests/data/container/valid/Database-attribute-sample-sheet.yaml` into `examples/output/duckdb/Database-attribute-sample-sheet.duckdb`, prints the number of rows in each table, and writes TSV files to `examples/output/duckdb/Database-attribute-sample-sheet/`:

- `refused.tsv`, the rows the database refused, always
- `query-1.tsv`, `query-2.tsv` and so on, one per query, when `tests/data/container/queries/` has a SQL file with the example's name. No example on main has one yet.
- `sample_sheet.tsv`, when the example has Attribute rows. It is the sample sheet that the view from [Sample sheets from Attribute rows](attribute-pivot-view.md) makes over the loaded `Attribute` table, one row per sample that has Attribute rows.

Each run replaces that example's earlier output. The database stays afterward, so its tables can be queried with duckdb in Python. `examples/output/` is ignored by git, and `just clean-example-duckdb` removes `examples/output/duckdb/`.

The loader can also be called directly, with a YAML file and a DuckDB file and the options `--query`, `--pivot-view`, `--results-dir` and `--allow-refused`. `uv run python -m ber_central_schema.load_container_duckdb --help` lists them.

## Refused rows

Primary and foreign keys are kept, so DuckDB refuses a row that breaks one. The loader reports every refused row with the database's error. Called with a YAML file and a DuckDB file, the loader exits with status 1 when a row was refused, unless `--allow-refused` is given. `just example-duckdb` always allows refused rows, so the queries and the sample sheet still run, and lists them in `refused.tsv`.

Two current examples have refused rows, because a `derived_from` value names a sample that is not in the file, so the row for that link breaks the foreign key to `Sample`:

- `Database-attribute-sample-sheet.yaml`
- `Database-sample-processing.yaml`

## Column types

`gen-sqltables` writes for SQLite. Two column types are changed for DuckDB: DATETIME becomes TIMESTAMP, and FLOAT becomes DOUBLE. FLOAT in DuckDB is single precision, while in SQLite it is double precision, so keeping FLOAT would store numbers with less precision than SQLite does.

`tests/test_load_container_duckdb.py` loads every valid container example and runs the view from [Sample sheets from Attribute rows](attribute-pivot-view.md) over the loaded `Attribute` table.

## How this differs from bridge-elt

https://github.com/sierra-moxon/bridge-elt loads partner data with dlt as Parquet into S3, registers the files as Iceberg tables, and transforms and tests them in Trino with dbt (dbt-trino). Its README says Trino is the only engine that touches data after load. It generates its tables and dbt tests from this schema with SchemaView, and its integration test runs the pipeline in a local Trino and checks row counts. This loader is a quick check for this repo's examples and their queries, not a replacement for bridge-elt. The query files are written in SQL that Trino should also accept, but they have not yet been run in Trino. The table below was read from bridge-elt's README and `src/bridge_elt/schema_codegen.py` on 2026-12-18.

| | bridge-elt | this loader |
|---|---|---|
| Input | partner data | this repo's YAML container examples |
| Tables | generated from the schema with SchemaView. Its table map covers Measurement only, as of its 2026-12-08 commits | the tables `gen-sqltables` makes from the container schema |
| Where it runs | Iceberg tables in Trino, with Docker for local runs | DuckDB, in memory or a local file, with no Docker |
| How bad rows are caught | generated dbt tests: required to not_null, patterns to regexp_like, minimum and maximum values to range tests, any_of and exactly_one_of conditions, class ranges to relationships tests | the tables' primary and foreign keys refuse the row |
| Number types | its Trino type map sends integer to bigint and float to real | float becomes DOUBLE, and integer stays `gen-sqltables`' INTEGER, which is 32-bit |
