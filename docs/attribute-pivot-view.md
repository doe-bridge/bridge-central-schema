# Sample sheets from Attribute rows

A free-standing `Attribute` row says one thing about one record: `feature_of_interest` names the record, and `key` and `value` say what is known about it. Scientists expect a sample sheet instead, with one row per sample and one column per attribute. `bridge_central_schema.attribute_pivot_view` (in `src/bridge_central_schema/attribute_pivot_view.py`) writes a SQL view that pivots a study's Attribute rows into that shape. The proposal is in https://github.com/doe-bridge/bridge-central-schema/issues/80 .

The view has:

- one row per `feature_of_interest`, in a column named `sample_id`
- one column per distinct `key`, holding `value` as text
- a number column, read from `numeric_value`, for a key whose rows all have a `numeric_value` and which has at most one value per sample
- every value, in `id` order and joined with ` | `, for a key that has more than one value on some sample. The script lists those keys on stderr and in a comment at the top of the SQL.

Units are not in the number columns, because `Attribute` has no unit slot. The unit stays in `value`.

## Generate the SQL

The rows file is a YAML or JSON list of Attribute rows for one study, or a `Database` document whose `attribute_rows` hold them. `tests/data/container/valid/Database-attribute-sample-sheet.yaml` is a small example, validated with the other container examples.

```
uv run python -m bridge_central_schema.attribute_pivot_view tests/data/container/valid/Database-attribute-sample-sheet.yaml \
    --view memory.default.sample_sheet --table memory.default.attribute -o sample_sheet.sql
```

`--dialect duckdb` writes the DuckDB form, which differs only in how repeated values are joined. `tests/test_attribute_pivot_view.py` creates that form in an in-memory DuckDB.

To get rows for a real study, the script can read one NMDC study's biosamples from the public NMDC API (read only):

```
uv run python -m bridge_central_schema.attribute_pivot_view --nmdc-study nmdc:sty-11-dcqce727 --write-rows east-river-rows.yaml
```

## Run it against Trino by hand

These steps use a throwaway local Trino with its built-in memory catalog. On a shared Trino, use your own catalog and schema in `--view` and `--table`, and load the rows with whatever loader that deployment uses.

1. Start Trino: `docker run -d --rm --name trino-pivot -p 8080:8080 trinodb/trino:484`
2. Create the Attribute table, with the columns `gen-sqltables` makes for `Attribute`:
   `docker exec trino-pivot trino --execute "CREATE TABLE memory.default.attribute (id bigint, feature_of_interest varchar, key varchar, value varchar, attribute_cv_id varchar, numeric_value double)"`
3. Insert the rows with `INSERT INTO memory.default.attribute VALUES (...)`. Each row needs an `id`, because repeated values are joined in `id` order.
4. Create the view: `docker exec -i trino-pivot trino < sample_sheet.sql`
5. Query it: `docker exec trino-pivot trino --execute "SELECT * FROM memory.default.sample_sheet ORDER BY sample_id"`
6. Stop Trino: `docker stop trino-pivot`

The view keeps its column list from the moment it was created. When a study gains a key, generate the SQL again and rerun step 4.
