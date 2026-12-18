# Load container examples into DuckDB

`ber_central_schema.load_container_duckdb` (in `src/ber_central_schema/load_container_duckdb.py`) loads one container example, a YAML `Database` document from `tests/data/container/valid/`, into DuckDB. The tables are the ones `gen-sqltables` makes from `src/ber_central_schema/schema/ber_central_schema_container.yaml`, with the sqltable options in `config.yaml`. No table is named in the code: the loader walks the schema to decide which table each record and value goes to.

## Run it

```
just load-example-duckdb Database-attribute-sample-sheet
```

writes `examples/output/duckdb/Database-attribute-sample-sheet.duckdb`, prints the number of rows in each table, and writes the refused rows to `examples/output/duckdb/Database-attribute-sample-sheet/refused.tsv`. Each run replaces that example's database and folder. The database stays after the run, so its tables can be queried afterward with duckdb in Python. `examples/output/` is ignored by git, and `just clean-example-duckdb` removes `examples/output/duckdb/`.

```
just query-example EXAMPLE
```

does the same load, then runs the queries in `tests/data/container/queries/EXAMPLE.sql`, if that file exists, and writes each result to `examples/output/duckdb/EXAMPLE/query-1.tsv`, `query-2.tsv` and so on. A query file goes with the example of the same name. No example on main has a query file yet.

```
just pivot-example Database-attribute-sample-sheet
```

does the same load, creates the view from [Sample sheets from Attribute rows](attribute-pivot-view.md) over the loaded `Attribute` table, and writes the sample sheet, one row per sample that has Attribute rows, to `examples/output/duckdb/Database-attribute-sample-sheet/sample_sheet.tsv`. The loader's `--pivot-view NAME` option does the same with any view name.

Both recipes call `load-example-duckdb` with extra options, so all three load the same way.

## Refused rows

Primary and foreign keys are kept, so DuckDB refuses a row that breaks one. The loader reports every refused row with the database's error. `load-example-duckdb` exits with status 1 when a row was refused, unless `--allow-refused` is given after the example name. `query-example` and `pivot-example` always allow refused rows, so the queries and the view still run.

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
