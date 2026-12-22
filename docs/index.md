# BRIDGE Central Schema

<figure class="bridge-hero" markdown>
![Five colored streams of data merge into a single harmonized channel, their scattered data glyphs coming out aligned on the unified stream](assets/images/bridge-hero.svg)
</figure>

The BRIDGE Central Schema is the shared [LinkML](https://linkml.io) data
model for **BRIDGE** — the Biological and enviRonmental Infrastructure for
Data manaGement and Exploration — the data-hub layer of the U.S. Department
of Energy [Biological and Environmental Research (BER)](https://www.energy.gov/science/ber/biological-and-environmental-research)
program's federated data-lakehouse effort. It defines the harmonized tables
through which observations held by BER data systems and user facilities —
NMDC, JGI (IMG and GOLD), EMSL, ESS-DIVE, and partners — can be loaded,
cross-referenced, and queried side by side.

The schema answers one question consistently across domains: *what was
measured, on what entity, under what conditions, and on whose authority?*
Samples, measurements, taxa, strains, genotypes, sequence features, spatial
features, and experimental designs are each modeled as flat, relational
tables that keep their source system's native identifiers.

## Modules

<div class="grid cards" markdown>

- **Samples and provenance**

    ---

    `Sample` as a material entity with derivation chains and the
    population or target it represents, plus the `Process` classes
    (material transformation, data generation, data transformation) that
    connect inputs to outputs.

- **Measurements and experimental design**

    ---

    Quantitative, qualitative, and phenotypic `Measurement` rows anchored
    to ontology-coded observed properties and units, with `Experiment`,
    `ExperimentalFactor`, and `TreatmentGroup` capturing what a study
    varied.

- **Biological identity and sequence features**

    ---

    `NCBITaxon`, `TaxonName`, `Strain`, `Genotype`, and `Variant` as
    catalog records grounded in their naming authorities, and a unified
    feature model for contigs, genes, and the annotation evidence behind
    them.

- **Projects, credit, and packaging**

    ---

    `ResearchProject` and DataCite/Crossref-aligned credit metadata, the
    `PhysicalFeature` module for spatial context, and a `Database`
    container that packages rows from every module into one loadable,
    queryable unit.

</div>

The complete, auto-generated reference for every class, slot, and
enumeration is in the [schema documentation](elements/index.md).

## Design principles

- **Relational first.** Data lives in flat tables and association rows, not
  nested documents, so a container validates with LinkML and loads directly
  into [DuckDB or any relational store](load-container-duckdb.md).
- **No new identifiers.** BRIDGE mints no IDs; every record carries the
  identifier of its source authority as a CURIE under
  [documented prefix rules](identifiers.md).
- **Ontology-grounded.** Enum meanings and mappings cite terms from
  community ontologies and are validated term-by-term against their source
  vocabularies in continuous integration.
- **Evidence by example.** Every schema element ships with valid and
  intentionally invalid example data that run as the test suite, each file
  citing where its values came from.

## Getting started

| To... | See |
|---|---|
| Browse every class, slot, and enum | [Schema reference](elements/index.md) |
| Understand identifier and prefix conventions | [Identifiers](identifiers.md) |
| Load a packaged container into a database | [Loading into DuckDB](load-container-duckdb.md) |
| Pivot `Attribute` rows into sample sheets | [Sample sheets from Attribute rows](attribute-pivot-view.md) |
| Read the modeling decision record | [Sample is material](decisions/sample-is-material.md) |
| Contribute a change | [Contributing guide](https://github.com/doe-bridge/bridge-central-schema/blob/main/CONTRIBUTING.md) |
