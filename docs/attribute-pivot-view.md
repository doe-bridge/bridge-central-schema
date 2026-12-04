# Sample sheets from Attribute rows

A free-standing `Attribute` row says one thing about one record: `feature_of_interest` names the record, and `key` and `value` say what is known about it. Scientists expect a sample sheet instead, with one row per sample and one column per attribute. `scripts/attribute_pivot_view.py` writes a SQL view that pivots a study's Attribute rows into that shape. The proposal is in https://github.com/doe-bridge/bridge-central-schema/issues/80 .

The view has:

- one row per `feature_of_interest`, in a column named `sample_id`
- one column per distinct `key`, holding `value` as text
- a number column, read from `numeric_value`, for a key whose rows all have a `numeric_value` and which has at most one value per sample
- every value, in `id` order and joined with ` | `, for a key that has more than one value on some sample. The script lists those keys on stderr and in a comment at the top of the SQL.

Units are not in the number columns, because `Attribute` has no unit slot. The unit stays in `value`.

Column names follow one rule. Each column is named for its key, quoted, so spaces and capitals survive. Trino treats two column names as the same when they match in lower case, even when quoted, so `sample_id` is kept for the record and every other name must differ from the names before it in lower case. A key that clashes with an earlier column, in order of first appearance in the rows, gets the first free suffix `_2`, `_3` and so on. A key named `sample_id` becomes `sample_id_2`, and with keys `Depth` then `depth` the second becomes `depth_2`. The script lists renamed keys on stderr and in the comment at the top of the SQL.

When the script builds rows from NMDC biosamples, a value gets `numeric_value` only when its meaning is numeric. That means NMDC gave it `has_numeric_value`, or `--nmdc-schema` shows the slot's range is `float`, `double`, `integer`, `decimal` or `QuantityValue`. A name or identifier that looks like a number, such as a `samp_name` of `001`, stays text.

## Generate the SQL

The rows file is a YAML or JSON list of Attribute rows for one study. `tests/data/attribute_pivot/attribute-rows.yaml` is a small example.

```
uv run python scripts/attribute_pivot_view.py tests/data/attribute_pivot/attribute-rows.yaml \
    --view memory.default.sample_sheet --table memory.default.attribute -o sample_sheet.sql
```

`--dialect duckdb` writes the DuckDB form, which differs only in how repeated values are joined. `tests/test_attribute_pivot_view.py` creates that form in an in-memory DuckDB.

To get rows for a real study, the script can read every biosample of one NMDC study from the public NMDC API (read only), following its cursor paging. `nmdc_materialized_patterns.yaml` comes from https://github.com/microbiomedata/nmdc-schema and is optional:

```
uv run python scripts/attribute_pivot_view.py --nmdc-study nmdc:sty-11-dcqce727 --write-rows east-river-rows.yaml \
    --nmdc-schema nmdc_materialized_patterns.yaml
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
