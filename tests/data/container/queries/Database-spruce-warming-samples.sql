-- Queries on tests/data/container/valid/Database-spruce-warming-samples.yaml.
-- Identifiers are double quoted and use no engine-specific functions, so
-- DuckDB and Trino both accept them.

-- Which treatment did each sample get, with its factor and level.
SELECT s."id" AS sample_id,
       t."factor_name",
       t."name" AS treatment,
       t."numeric_value" AS level,
       t."unit",
       t."is_control"
FROM "Sample" s
JOIN "Sample_applied_treatments" sat ON sat."Sample_id" = s."id"
JOIN "Treatment" t ON t."id" = sat."applied_treatments_id"
ORDER BY t."numeric_value", s."id";

-- Which experiment and project does each sample belong to.
SELECT s."id" AS sample_id,
       e."id" AS experiment_id,
       e."name" AS experiment,
       e."part_of_project" AS project_id
FROM "Sample" s
JOIN "Experiment" e ON e."id" = s."associated_experiment"
ORDER BY s."id";

-- Depth of each sample by warming level, joining the design to an outcome
-- table through the sample. The filter keeps one factor, so a sample with
-- two treatments appears once.
SELECT t."name" AS treatment,
       s."id" AS sample_id,
       m."observed_property",
       m."numeric_value",
       m."unit"
FROM "Sample" s
JOIN "Sample_applied_treatments" sat ON sat."Sample_id" = s."id"
JOIN "Treatment" t ON t."id" = sat."applied_treatments_id"
JOIN "Measurement" m ON m."feature_of_interest" = s."id"
WHERE t."factor_name" = 'temperature_differential'
ORDER BY t."numeric_value", s."id";

-- Every sample with the number and list of its applied treatments, so a
-- sample with one level of each of two crossed factors shows two.
SELECT s."id" AS sample_id,
       COUNT(sat."applied_treatments_id") AS treatment_count,
       array_agg(sat."applied_treatments_id" ORDER BY sat."applied_treatments_id") AS treatments
FROM "Sample" s
LEFT JOIN "Sample_applied_treatments" sat ON sat."Sample_id" = s."id"
GROUP BY s."id"
ORDER BY s."id";

-- The plot a sample was taken from, and the plot's soil temperature at
-- 10 cm on the day the sample was collected. Only the August sample names
-- its plot, so this returns one row. substr keeps the date part of a
-- collection date that the source writes with a time.
SELECT s."id" AS sample_id,
       p."id" AS plot_id,
       p."name" AS plot,
       a."value" AS collection_date,
       m."property_label",
       m."numeric_value",
       m."unit"
FROM "Sample" s
JOIN "PhysicalFeature" p ON p."id" = s."sample_of"
JOIN "Attribute" a ON a."feature_of_interest" = s."id" AND a."key" = 'collection_date'
JOIN "Measurement" m ON m."feature_of_interest" = p."id"
     AND m."observed_time" = substr(a."value", 1, 10)
ORDER BY s."id";
