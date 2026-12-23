# Dataset draft: decisions to revisit

This register covers the Dataset and shared-core work on the `dataset-class`
branch. It records provisional choices that need more evidence or coordination
with another schema branch. It does not replace the [Measurements open questions](measurements-hackathon-2026-09-30.md#open-questions-for-the-group).

Keep each ID stable. When a choice is settled, change its status to **Resolved**
and link the deciding PR, issue, or local decision section; do not remove the
row. Open a
[repository issue](https://github.com/doe-bridge/bridge-central-schema/issues)
when an item is ready for independent work, and add its link here. Review this
list when integrating another schema branch or mapping a new source dataset.

| ID | Status | Schema element | Current choice | Revisit when | Issue or decision |
| --- | --- | --- | --- | --- | --- |
| DS-01 | Open | `dataset.yaml` `essdive` prefix and mappings | Use the provisional ESS-DIVE elements URL for `close_mappings`. | The ESS-DIVE schema has a configured, stable term URL; check whether the mappings should use it. | — |
| DS-02 | Resolved | Dataset and project associations | Replace `Dataset.associated_studies` with DatasetResearchProjectAssociation rows referencing Dataset and ResearchProject records. | The endpoint ranges and general association semantics are settled. | [Dataset and ResearchProject associations](#dataset-and-researchproject-associations) |
| DS-04 | Resolved | Local attribution classes | Remove the provisional people and organization classes; use the shared credit model when integrated. | This removal decision is settled; credit integration is tracked by DS-19. | [Credit metadata preparation](#credit-metadata-preparation) |
| DS-05 | Resolved | Dataset attribution slots | Remove direct creator, contributor, and contact fields in preparation for shared credit metadata. | This removal decision is settled; credit integration is tracked by DS-19. | [Credit metadata preparation](#credit-metadata-preparation) |
| DS-06 | Resolved | Dataset funder identifiers | Remove direct funder identifiers in favor of future structured credit funding references. | This placement decision is settled; credit integration is tracked by DS-19. | [Credit metadata preparation](#credit-metadata-preparation) |
| DS-07 | Open | `PartialDateTime` | Reuse the measurements type for year, year-month, date, or offset date-time; its pattern does not check calendar-valid days. | A consumer needs calendar-valid dates or a shared date policy is agreed. | — |
| DS-08 | Resolved | Dataset base classes and date type | Use Thing and Identified from core, explicitly declare name and description, and import measurements for PartialDateTime. | The provisional base-class arrangement has been reconciled with the current modules. | [Credit metadata preparation](#credit-metadata-preparation) |
| DS-10 | Open | `Dataset.spatial_coverage_features` | Store one or more Location URI/CURIE identifiers when the optional slot is present; no Location class is defined yet. | When Location is defined, revisit to make sure still works b/c this will require a separate table (I think) and the ability to make locaiton ids unique | — |
| DS-11 | Open | DatasetVariableMeasuredAssociation and `Dataset.variable_measured_labels` | Store identified variables as dataset/property association rows; retain unmatched free-text names on Dataset. Rows and labels are not paired by position. | Evaluate the remaining free-text fallback and its relationship to the vocabulary. | [Dataset and measured-variable associations](#dataset-and-measured-variable-associations) |
| DS-12 | Open | `Dataset` multivalued slots | Several Dataset slots currently allow multiple values (`multivalued: true`). | Confirm which slots should allow multiple values and whether any need a different cardinality. | — |
| DS-13 | Open | Dataset contents and files | Dataset currently does not expose its constituent files. | Decide whether to add a separate class linking a dataset ID to a filename, description, and possibly a file ID. Some datasets provide file descriptions; others have informative filenames. | — |
| DS-14 | Resolved | Study and Project concepts | Dataset associations target ResearchProject, a funded research initiative; this does not equate projects with study designs. | Separate study-design modelling is outside this association. | [Dataset and ResearchProject associations](#dataset-and-researchproject-associations) |
| DS-15 | Open | ESS-DIVE `Dataset.provider` and BRIDGE ResearchProject | No ESS-DIVE provider mapping is assigned to DatasetResearchProjectAssociation. ESS-DIVE uses one primary DOE project as the dataset publisher. | Check whether the provider also warrants a general project association or only a publisher relationship in credit metadata. | — |
| DS-16 | Open | ESS-DIVE provider project IDs | The current ESS-DIVE example has no project association; its provider's stable local ID is a bare identifier. | Decide whether to namespace [ESS-DIVE project](https://data.ess-dive.lbl.gov/projects) IDs or map them to BRIDGE ResearchProject record IDs without implying they are PIDs, then add a source-supported association. | — |
| DS-17 | Resolved | Dataset funding and awards | Remove direct funding and award fields; future CreditMetadata funding references will pair a funder with grant details. | This placement decision is settled; credit integration is tracked by DS-19. | [Credit metadata preparation](#credit-metadata-preparation) |
| DS-18 | Resolved | Dataset licensing | The Dataset license slot and its requirement have been removed; future licenses belong in CreditMetadata. | Dataset licensing placement is settled; required-license and identifier-governance questions are deferred to DS-19. | [Credit metadata preparation](#credit-metadata-preparation) |
| DS-19 | Open | `Dataset.has_credit_metadata` | Add only a class TODO for a future slot with range CreditMetadata, matching ResearchProject. | The shared credit model merges; add the slot, restore deferred metadata through it, and reconcile validation requirements. | [Credit metadata preparation](#credit-metadata-preparation) |
| DS-20 | Open | `Dataset.methods` | Keep a single high-level methods summary. | Evaluate whether it should remain here, move to credit resource descriptions of type methods, or be complemented by structured process provenance. | [Credit metadata preparation](#credit-metadata-preparation) |
| DS-21 | Open | `Dataset.persistent_identifier`, `Dataset.citation` | Keep both because the credit draft has no dedicated equivalents for the dataset's own PID and formatted citation. | Credit integration provides a representation that preserves these meanings separately from the credit record id and identifiers of related resources. | [Credit metadata preparation](#credit-metadata-preparation) |

## Credit metadata preparation

Dataset remains a Thing with the Identified mixin, which supplies its required
`id`. Thing itself has no slots. The global definitions of `name` and
`description` in core make them available for reuse but do not attach them to
every Thing. Dataset explicitly declares both: `name` is required and
`description` is recommended. They remain available on Dataset even though
credit metadata can also describe titles and abstracts.

The provisional local attribution module and its examples have been removed.
The shared credit model is not imported or copied onto this branch. As on
ResearchProject, adding `has_credit_metadata` with range CreditMetadata is a
class TODO until that model is integrated.

This is a breaking change for Dataset records. Remove these fields from their
Dataset representation: `landing_page`, `access_url`, `publication_date`,
`related_works`, `creators`, `contributors`, `funders`, `award`, `license`, and
`contact`. These values are intended for future credit metadata: resource and
content URLs, lifecycle event dates, related identifiers, contributor roles,
funding references, and licenses. Until integration, there is no Dataset field
for them, and a license is no longer required. Retain the source metadata
outside these interim Dataset records so it can be mapped when credit metadata
is available; this update does not migrate it into a placeholder class.

Keep `persistent_identifier` and `citation`: a credit record's id is not
necessarily the dataset's PID, and identifiers of related resources do not
replace the dataset's own formatted citation. Creator credit and contributor
order also need attention during credit integration because the reviewed draft
has no explicit Creator role or contributor-order field.

Keep `temporal_coverage_start` and `temporal_coverage_end` on Dataset even though
the credit model can express coverage as an event date. Their PartialDateTime
range comes from the explicit measurements import. Spatial coverage, keywords,
and unmatched measured-variable labels retain their current shapes. Identified
variables now use [DatasetVariableMeasuredAssociation](#dataset-and-measured-variable-associations)
rows. Project links now
use [DatasetResearchProjectAssociation](#dataset-and-researchproject-associations)
instead of the old `associated_studies` list and remain outside credit metadata.
Methods remain a dataset-level summary pending a separate evaluation; no
structured process relationship is introduced here.

### Proposed field crosswalk

The source definitions are the pre-cleanup
[Dataset module](https://github.com/doe-bridge/bridge-central-schema/blob/93548bd66c62728858d951175a5674d5f5f19087/src/ber_central_schema/schema/dataset.yaml)
and shared
[core slots](https://github.com/doe-bridge/bridge-central-schema/blob/93548bd66c62728858d951175a5674d5f5f19087/src/ber_central_schema/schema/core.yaml)
at `93548bd`, compared with the
[credit metadata draft](https://github.com/doe-bridge/bridge-central-schema/blob/4e66c7f9ae0aa00193895df2c5dc8ac054239b2b/src/ber_central_schema/schema/credit_metadata.yaml)
at `4e66c7f` on `origin/study-umbrella-modelling`. These are proposed value
correspondences for later integration, not implemented migrations or new
LinkML mapping declarations. Paths below start at CreditMetadata unless
another class is named; `[]` denotes a multivalued field.

The ESS-DIVE and schema.org columns reproduce annotations on the **old Dataset
fields**, including the global core definitions for id, name, and description.
`close`, `exact`, and `related` mean `close_mappings`, `exact_mappings`, and
`related_mappings`; `slot_uri` is recorded separately and is not an exact
mapping declaration. **None declared** means the source field has no annotation
in that namespace. No field below declares an ESS-DIVE or schema.org exact
mapping. The `essdive:` prefix is the provisional
`https://ess-dive.github.io/essdive-linkml-schemas/elements/`; `schema:` is
`http://schema.org/`.

| Old Dataset field | Proposed credit destination | ESS-DIVE annotation | schema.org annotation | Qualification |
| --- | --- | --- | --- | --- |
| `landing_page` | `resource_url` | None declared | `slot_uri: schema:url` | Removed from Dataset; describes the resource's landing page. |
| `access_url` | `content_url[]` | None declared | None declared | Removed from Dataset; use this destination only for a content-access URL, not a landing page. |
| `publication_date` | `event_dates[].date`, with `event: issued` | close: `essdive:datePublished` | `slot_uri: schema:datePublished` | Removed from Dataset; preserve the original date precision. |
| `related_works` | `related_identifiers[].id`, with `description` and `relationship_type` as supported by the source | close: `essdive:citation` | `slot_uri: schema:citation` | Removed from Dataset; a formatted citation alone may not provide a resolvable identifier. |
| `creators` | Separate `ContributorRoles` records linked by `applies_to_actor` and `applies_to_credit_metadata` | close: `essdive:creator` | `slot_uri: schema:creator` | Removed from Dataset; the draft has no explicit Creator role or ordering field. |
| `contributors` | Separate `ContributorRoles` records with source-supported `applied_roles[]` | close: `essdive:contributor` | `slot_uri: schema:contributor` | Removed from Dataset; an unqualified contributor list does not establish the required roles. |
| `contact` | Separate `ContributorRoles` record with `applied_roles: [Contact Person]` | close: `essdive:editor` | close: `schema:editor` | Removed from Dataset; link the contact actor to the credit record. |
| `funders` | `funding[].funder` | close: `essdive:funder` | `slot_uri: schema:funder` | Removed from Dataset; the destination references an Organization record. |
| `award` | `funding[].grant_id` | close: `essdive:award` | `slot_uri: schema:award` | Removed from Dataset; establish which funder, if any, belongs to each award from source evidence. |
| `license` | `licenses[].license_url` | close: `essdive:license` | `slot_uri: schema:license` | Removed from Dataset; put the old URI into a License object. Credit licenses are optional in the reviewed draft. |
| `name` | Possible parallel representation in `titles[].title` | close: `essdive:name` | `slot_uri: schema:name` (core) | Retained and required on Dataset; this is not a move. |
| `description` | Possible parallel representation in `resource_descriptions[].description_text` | close: `essdive:description` | `slot_uri: schema:description` (core) | Retained and recommended on Dataset; select description type from source meaning, not automatically abstract. |
| `methods` | Candidate: `resource_descriptions[].description_text`, with `description_type: methods` | close: `essdive:measurementTechnique` | `slot_uri: schema:measurementTechnique` | Retained on Dataset; placement and structured process provenance need later evaluation. |
| `temporal_coverage_start` | No move; credit can also express a coverage EventDate | close: `essdive:startDate` | related: `schema:startDate` | Retained on Dataset, separately from publication and other lifecycle dates. |
| `temporal_coverage_end` | No move; credit can also express a coverage EventDate | close: `essdive:endDate` | related: `schema:endDate` | Retained on Dataset, separately from publication and other lifecycle dates. |
| `persistent_identifier` | No dedicated equivalent | close: `essdive:id` | close: `schema:identifier` | Retained on Dataset; do not substitute the credit record's id. |
| `citation` | No dedicated equivalent | None declared | None declared | Retained on Dataset; its `slot_uri` is `dcterms:bibliographicCitation`, not `schema:citation`. |
| `id` | No proposed transfer | None declared | `slot_uri: schema:identifier` (core) | Retained as the Dataset record id; credit records have their own identity. |
| `associated_studies` | No proposed credit destination | None declared | None declared | Removed from Dataset; each link becomes a DatasetResearchProjectAssociation row referencing the Dataset and ResearchProject record IDs. |
| `spatial_coverage` | No proposed credit destination | close: `essdive:spatialCoverage` | `slot_uri: schema:spatialCoverage` | Retained on Dataset, subsequently renamed to `spatial_coverage_features`; the source name here is historical. |
| `keywords` | No proposed credit destination | close: `essdive:keywords` | `slot_uri: schema:keywords` | Retained on Dataset. |
| `variable_measured` | No proposed credit destination | close: `essdive:variableMeasured` | `slot_uri: schema:variableMeasured` | Subsequently moved from Dataset to DatasetVariableMeasuredAssociation rows; the annotations in this table describe the historical source slot. |
| `variable_measured_label` | No proposed credit destination | close: `essdive:variableMeasured` | None declared | Retained on Dataset as unmatched free-text names, subsequently renamed to `variable_measured_labels`; the source name here is historical. |

At class level, the old Dataset declares `close_mappings: [essdive:Dataset]`
and `class_uri: schema:Dataset`; the latter is a class URI, not an explicit
exact mapping. The core id slot also declares a close mapping to
`dcterms:identifier`, outside the two namespaces tabulated above.

### Annotations on the proposed credit destinations

The old Dataset annotations above are not automatically annotations on their
credit destinations. The reviewed credit draft declares no ESS-DIVE mappings
on these destinations and no schema.org close or exact mappings on them. Its
relevant schema.org annotations are the following slot or class URIs; these
are distinct from its mappings to `dcm:` and other vocabularies.

| Credit destination | Declared schema.org annotation |
| --- | --- |
| `resource_url`, `content_url[]` | None declared. |
| `event_dates[]`, `EventDate.date`, `EventDate.event` | None declared. `issued` is an EventType value with meaning `DataCite:issued`. |
| `related_identifiers[]` | None declared on the list slot. PermanentID's inherited `id` has `slot_uri: schema:identifier`; its `description` has `slot_uri: schema:description`. |
| `ContributorRoles` and its three slots | None declared. The class URI is `prov:Association`, not a schema.org URI. |
| `funding[]` | `slot_uri: schema:funding`; FundingReference has `class_uri: schema:MonetaryGrant`. |
| `FundingReference.funder` | `slot_uri: schema:funder`. |
| `FundingReference.grant_id` | `slot_uri: schema:identifier`, not `schema:award`. |
| `licenses[]`, `License.license_url` | `slot_uri: schema:license` on the list slot; none declared on `license_url`. |
| `titles[].title` | `slot_uri: schema:name` on ResourceTitle's `title`; none declared on the list slot. |
| `resource_descriptions[].description_text` | None declared on either field. `methods` is a DescriptionType value with meaning `DataCite:Methods`. |

### Conditions and remaining gaps
ToDo: will address these when credit metadata is merged and added as a slot.

- An old access URL may actually be a repository landing page, as in the
  ESS-DIVE example. Check what it identifies before choosing `content_url`;
  use `resource_url` for a landing page and retain unresolved alternatives in
  source metadata rather than treating them as direct content links.
- Related works require identifier resolution before they can become
  PermanentID records. When an identifier is known, its original citation text
  can be preserved in `description`. Select a directional relationship only
  when supported by the source; do not fabricate an identifier for free text.
- ContributorRoles requires an actor, a credit record, and at least one role.
  Creator status, contributor order, and contributors without known roles
  remain gaps; do not assign an arbitrary CRediT role to make a record fit.
  Contact Person is an explicit supported role.
- The old `funders` and `award` lists are not paired by position. Build funding
  references from source evidence, allowing a funder-only or award-only record
  when their association is unknown. FundingReference additionally requires
  its own id through Identified.
- A license URI maps to `license_url`; deriving an SPDX `license_id` requires
  separate identification. The old required license and the credit draft's
  optional license list do not have equivalent validation requirements.
- Name, description, and methods correspondences do not move those fields in
  this update. Temporal coverage remains on Dataset, while the dataset PID and
  formatted citation still need dedicated treatment during credit integration.

## Dataset and ResearchProject associations

DatasetResearchProjectAssociation and DatasetVariableMeasuredAssociation, along
with their supporting slots, are defined in `dataset.yaml`. The former
`associations.yaml` module has been removed; consumers importing `associations`
must import `dataset` instead. Class and slot URIs, endpoint names, unique keys,
and record shapes are unchanged. The Dataset module imports ResearchProject
to resolve the project endpoint.

DatasetResearchProjectAssociation is one flat row per Dataset and ResearchProject
pair. It has exactly two required, single-valued fields, `dataset` and
`research_project`, each a non-inlined reference to the corresponding record's
`id`. A dataset may link to multiple projects and a project to multiple datasets.
The association is general: it does not assert production, funding, ownership,
or publication, and it has no relationship-type field or ontology mappings.

This replaces the old `Dataset.associated_studies` list. For each old entry,
create a ResearchProject record if one does not exist, using source metadata
to establish its identity, and emit one association row using the Dataset id
and ResearchProject id. Preserve existing record IDs where they already refer
to the intended project. Do not substitute a dataset DOI for its BRIDGE record
id or invent project links for datasets whose source gives no association.
The migrated synthetic link is:

```yaml
dataset: urn:uuid:79f08d26-8ddc-460a-b7ad-ff8f9e9fa2b9
research_project: urn:uuid:b8400b98-57d9-4200-99b2-c169e7d437b4
```

ResearchProject's `associated_products` continues to hold external product
links, including publications, datasets without a BRIDGE Dataset record, and
software. Links between existing BRIDGE Dataset and ResearchProject records
belong in the association table. No inverse dataset list is stored on the
project, so there is only one representation of each internal association.

The class follows the no-id link-row shape of ContributorRoles on the locally
available `origin/study-umbrella-modelling` branch and ProcessingSampleLink on
`origin/umbrella-classes-draft`. Unlike the GenotypeVariant association on
`origin/add-organism-taxon-and-strain`, it does not inherit Thing: current core
guidance excludes pure join tables from Thing. It also has no Identified mixin,
schema-level id, name, or description field.

The `dataset_research_project_pair` unique key covers both endpoints. Generated
SQL adds an integer storage primary key, two required text foreign keys to the
Dataset and ResearchProject tables, and `UNIQUE (dataset, research_project)`.
The generated storage key is not a field to supply in association YAML.
Neither endpoint alone is unique. Record validation checks required fields and
reference shape; it does not check whether targets exist or a pair appears
more than once across records. A relational loader must enforce the declared
foreign keys and uniqueness constraint; these are exercised against the actual
generated DDL in SQLite with foreign-key enforcement enabled.

The mock Database container has `dataset_rows`, `research_project_rows`, and
`dataset_research_project_association_rows`. The self-contained synthetic
example in `tests/data/container/valid/Database-dataset-research-project.yaml`
uses two datasets, two projects, and three associations to demonstrate both
directions of the many-to-many relationship. The real ESS-DIVE example gains
no fabricated project association.

## Dataset and measured-variable associations

DatasetVariableMeasuredAssociation is one flat row per Dataset and BRIDGE
property pair, with exactly two required, single-valued fields:

```yaml
dataset: urn:uuid:79f08d26-8ddc-460a-b7ad-ff8f9e9fa2b9
variable_measured: bridge_property:soil_organic_carbon_content
```

`dataset` references a Dataset record's ID without embedding the record.
`variable_measured` is a URI/CURIE matching `^bridge_property:[a-z0-9_]+$`
and must name a term in `src/bridge_central_schema/terms/bridge_property.tsv`.
The association has no Thing or Identified inheritance and no schema-level ID.
The `dataset_variable_measured_pair` unique key covers both endpoints. Multiple
variables can describe a dataset, and the same variable can describe multiple
datasets.

This replaces `Dataset.variable_measured`. For each property ID in that old
list, emit one association row with the same Dataset ID and property ID, then
remove the list from the Dataset record. Preserve unmatched names in
`Dataset.variable_measured_labels`; these labels are not paired by position with
association rows. This change does not create Measurement records or derive
dataset variables from individual observations.

The new scalar endpoint has a local BRIDGE predicate and close mappings to
`schema:variableMeasured` and `essdive:variableMeasured`. The former direct
`slot_uri: schema:variableMeasured` described a property of Dataset; it is not
carried onto the association endpoint. The historical crosswalk above records
the old slot's annotations.

Schema validation checks required fields, scalar references, and property-ID
syntax. Repository tests check vocabulary membership for valid standalone and
container examples. A well-formed but undefined property ID can therefore pass
schema validation; incoming data loaders must check the TSV separately.
There is no property entity table, SQL foreign key to the TSV, or generated
enum. SQL generation adds a storage key, a required Dataset foreign key, a
required text property column, and a uniqueness constraint on the endpoint
pair. Relational loaders must enforce Dataset existence and pair uniqueness.

The Database container exposes
`dataset_variable_measured_association_rows`. Its synthetic
`Database-dataset-research-project.yaml` example includes the migrated
soil-carbon link and two made-up pH links to demonstrate both directions of
the many-to-many relationship. All three rows have matching standalone
DatasetVariableMeasuredAssociation examples. Keep those fixtures even when
they repeat validation coverage: `test_valid_container_rows_are_existing_examples`
requires each container association row to have a matching standalone example.
