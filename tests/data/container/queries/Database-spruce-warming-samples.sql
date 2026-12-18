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
-- table through the sample.
SELECT t."name" AS treatment,
       s."id" AS sample_id,
       m."observed_property",
       m."numeric_value",
       m."unit"
FROM "Sample" s
JOIN "Sample_applied_treatments" sat ON sat."Sample_id" = s."id"
JOIN "Treatment" t ON t."id" = sat."applied_treatments_id"
JOIN "Measurement" m ON m."feature_of_interest" = s."id"
ORDER BY t."numeric_value", s."id";
