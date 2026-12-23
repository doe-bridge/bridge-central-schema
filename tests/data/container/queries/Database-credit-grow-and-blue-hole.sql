-- Queries over tests/data/container/valid/Database-credit-grow-and-blue-hole.yaml,
-- loaded into the tables gen-sqltables makes from bridge_central_schema_container.yaml.
-- Written for DuckDB. Table and column names are the ones gen-sqltables writes.

-- 1. Who is credited on each record, and in which roles.
SELECT t.title, p.name, p.orcid, r.applied_roles
FROM "ContributorRoles" c
JOIN "ContributorRoles_applied_roles" r ON r."ContributorRoles_id" = c.id
JOIN "Person" p ON p.id = c.applies_to_actor
JOIN "ResourceTitle" t ON t."CreditMetadata_id" = c.applies_to_credit_metadata
ORDER BY t.title, p.name, r.applied_roles;

-- 2. The GROW sample and its collection date, from its Attribute row.
SELECT s.id, s.name, a.value AS collection_date
FROM "Sample" s
JOIN "Attribute" a ON a.feature_of_interest = s.id AND a."key" = 'collection_date';

-- 3. Dates recorded on credit records. The Blue Hole collection date is here
--    because its source names no sample to hold it.
SELECT e."CreditMetadata_id", e.event, e.date
FROM "EventDate" e
ORDER BY e."CreditMetadata_id", e.date;

-- 4. Identifiers each credit record points to. The JGI award DOI is cited by two
--    records, but PermanentID is keyed by the identifier alone, so only one row
--    with that DOI can be loaded.
SELECT "CreditMetadata_id", id, relationship_type, description
FROM "PermanentID"
ORDER BY "CreditMetadata_id", id;

-- 5. Which credit records name the GROW sample. None do, so a query that starts
--    from the sample cannot find what to cite.
SELECT "CreditMetadata_id", id
FROM "PermanentID"
WHERE id = 'nmdc:bsm-11-je8b1157';
