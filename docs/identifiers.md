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
    * chemical entities: CHEBI, CHEMBL, INCHI, ...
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
- BIOSAMPLE:SAMEA2397676
- DOI:10.1038/nbt1156

These prefixed identifiers are also known as CURIEs (Compact URIs). There is
a [W3C specification](https://www.w3.org/TR/curie) for these.

All prefixes should be registered with at least one standard identifier prefix system.  If a prefix is not already
registered, please open a ticket at Bioregistry.io to request registration.  If an entity is registered in multiple 
registries (possibly with differing syntax or case), we recommend using the bioregistry.io registry as the primary
source of truth.

Popular choices for identifier registry services include:

* https://bioregistry.io
* http://n2t.net
* http://identifiers.org

## Examples

#### 1. INSDC BioSamples (Example CURIE: `BIOSAMPLE:SAMEA2397676`)

| Description        | Registry Entry                                                                                      | Resolvable Link                                             |
|--------------------|----------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| **Bioregistry.io** | [https://bioregistry.io/registry/biosample](https://bioregistry.io/registry/biosample)              | [https://bioregistry.io/biosample:SAMEA2397676](https://bioregistry.io/biosample:SAMEA2397676)        |
| **Identifiers.org**| [https://registry.identifiers.org/registry/biosample](https://registry.identifiers.org/registry/biosample) | [https://identifiers.org/BIOSAMPLE:SAMEA2397676](https://identifiers.org/BIOSAMPLE:SAMEA2397676)      |
| **N2T.net**        |                                                                                              | [http://n2t.net/BIOSAMPLE:SAMEA2397676](http://n2t.net/BIOSAMPLE:SAMEA2397676)                        |


#### 2. GOLD identifiers (Example CURIE: `GOLD:Gp0119849`)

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

#### KEGG

KEGG is actually a set of databases, each with its own prefix, usually of form `KEGG.$database`, e.g.

* [KEGG.ORTHOLOGY](https://registry.identifiers.org/registry/kegg.orthology) (aka KO), e.g. KEGG.ORTHOLOGY:K00001
* [KEGG.COMPOUND](https://registry.identifiers.org/registry/kegg.compound), e.g. KEGG.COMPOUND:C12345
