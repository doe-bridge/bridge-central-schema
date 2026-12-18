# Identifiers in BRIDGE

BRIDGE expects that data submitters provide persistent, resolvable identifiers.

Examples of entities that require identifiers:

* Samples
* Taxa (e.g. NCBITaxon or GTDB)
* Genes, Proteins
* Sequences (e.g. genome/transcriptome)
* Ontology terms and other descriptors
    * functional orthologs, e.g. KEGG.orthology (KO) terms
    * pathways, e.g. KEGG.pathway, MetaCyc, GO
    * reactions/activities: KEGG, MetaCyc
    * chemical entities: CHEBI, CHEMBL
    * sequence feature types: SO, Rfam

Identifiers should be:

* Permanent
* Unique
* Resolvable

See [McMurry et al, PMID:28662064](https://www.ncbi.nlm.nih.gov/pubmed/28662064) for more desiderata.

## CURIEs - prefixed IDs

Following McMurry et al. we adopt the use of *prefixed identifiers*

The syntax is:

    Prefix:LocalId

Examples:

- GO:0008152
- biosample:SAMEA2397676
- doi:10.1038/nbt1156
- igsn:IEWDR015U

These prefixed identifiers are also known as CURIEs (Compact URIs). There is
a [W3C specification](https://www.w3.org/TR/curie) for these.

All prefixes should be registered with at least one standard identifier prefix system.  If a prefix is not already
registered, please open a ticket at Bioregistry.io to request registration.  If an entity is registered in multiple 
registries (possibly with differing syntax or case), we recommend using the bioregistry.io registry as the primary
source of truth.

Write each prefix as Bioregistry's preferred prefix, with exactly its case. `https://bioregistry.io/api/registry/<prefix>` returns it as `preferred_prefix`, and when a record has none, use its `prefix`. That gives ontology prefixes their usual case, such as `GO`, `ENVO` and `NCBITaxon`, and Bioregistry's spelling wins where another registry differs. Many database prefixes are lower case, such as `gold`, `doi` and `biosample`.

Some prefixes the schema declares have no Bioregistry record. They keep the spelling and expansion of the source that defines them:

- `gff3` names GFF3 columns and attribute tags, which the feature model uses as mapping targets. It follows Biolink Model, which declares the same prefix and expansion. A `gff3:` IRI opens the GFF3 specification at https://github.com/The-Sequence-Ontology/Specifications/blob/master/gff3.md, but not the section for that column or tag.
- `basalt_schema`, `odm2rel` and `odm2sft` expand to the BASALT schema documentation and the ODM2 vocabularies. Each resolved when checked on 2026-12-18.
- `bridge_central_schema`, `bridge_property` and `ber_registry` are this project's own prefixes, under https://w3id.org/ber-data/, and `kb_cdm` is the KBase CDM schema's. None of these four resolved when checked on 2026-12-18.
- `example` expands to https://example.org/ and marks made-up ids in examples. It isn't meant to resolve.

Popular choices for identifier registry services include:

* https://bioregistry.io
* http://n2t.net
* http://identifiers.org

## Examples

#### 1. INSDC BioSamples (Example CURIE: `biosample:SAMEA2397676`)

| Description        | Registry Entry                                                                                      | Resolvable Link                                             |
|--------------------|----------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| **Bioregistry.io** | [https://bioregistry.io/registry/biosample](https://bioregistry.io/registry/biosample)              | [https://bioregistry.io/biosample:SAMEA2397676](https://bioregistry.io/biosample:SAMEA2397676)        |
| **Identifiers.org**| [https://registry.identifiers.org/registry/biosample](https://registry.identifiers.org/registry/biosample) | [https://identifiers.org/BIOSAMPLE:SAMEA2397676](https://identifiers.org/BIOSAMPLE:SAMEA2397676)      |
| **N2T.net**        |                                                                                              | [http://n2t.net/BIOSAMPLE:SAMEA2397676](http://n2t.net/BIOSAMPLE:SAMEA2397676)                        |


#### 2. GOLD identifiers (Example CURIE: `gold:Gp0119849`)

| Description        | Registry Entry                                                                                         | Resolvable Link                                                    |
|--------------------|-------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| **Bioregistry.io** | [https://bioregistry.io/registry/gold](https://bioregistry.io/registry/gold)                           | [https://bioregistry.io/gold:Gp0119849](https://bioregistry.io/gold:Gp0119849)                       |
| **Identifiers.org**| [https://registry.identifiers.org/registry/gold](https://registry.identifiers.org/registry/gold)       | [https://identifiers.org/GOLD:Gp0119849](https://identifiers.org/GOLD:Gp0119849)                     |
| **N2T.net**        | N/A                                                                                                   | [http://n2t.net/GOLD:Gp0119849](http://n2t.net/GOLD:Gp0119849)                                       |


### identifiers for ontology terms and function descriptors

Most of the ontologies we use are in OBO. All OBO IDs are prefixed using the ontology ID space. 
The list of ID spaces can be found on: http://obofoundry.org, and use a special resolver service called "PURL" 
(Permanent URL) to resolve the ID to a URL.

For example the ID/CURIE `ENVO:00002007` represents the class `sediment` and is expanded to a URI
of http://purl.obolibrary.org/obo/ENVO_00002007


#### International Generic Sample Numbers (IGSN) Organization
[IGSN e.V.](https://ev.igsn.org/home) is an organization which supports the creation of persistent sample identifiers. IGSN identifiers are a good example of acceptable sample identifiers for BRIDGE.
