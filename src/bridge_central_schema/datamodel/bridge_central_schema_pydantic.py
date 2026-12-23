from __future__ import annotations

import re
import sys
from datetime import (
    date,
    datetime,
    time
)
from decimal import Decimal
from enum import Enum
from typing import (
    Any,
    ClassVar,
    Literal,
    Optional,
    Union
)

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    RootModel,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    field_validator,
    model_serializer
)


metamodel_version = "1.12.0"
version = "None"


class ConfiguredBaseModel(BaseModel):
    model_config = ConfigDict(
        serialize_by_alias = True,
        validate_by_name = True,
        validate_assignment = True,
        validate_default = True,
        extra = "forbid",
        arbitrary_types_allowed = True,
        use_enum_values = True,
        strict = False,
    )





class LinkMLMeta(RootModel):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str):
        return getattr(self.root, key)

    def __getitem__(self, key:str):
        return self.root[key]

    def __setitem__(self, key:str, value):
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'comments': ['Root classes and mixins (Thing, Identified, Measurable) are in '
                  'core.yaml. Standards consulted for them and for Sample, each '
                  'cited where it is used: entity-relationship modeling (Chen '
                  '1976), Biolink Model, W3C SOSA/SSN, ISO 19156 Observations, '
                  'measurements and samples, ODM2, iSamples, the ESS-DIVE sample '
                  'ID and metadata reporting format, the Darwin Core Data Package, '
                  'PROV-O and OBI.'],
     'default_prefix': 'bridge_central_schema',
     'default_range': 'string',
     'description': 'The central BRIDGE schema for harmonized cross-BER data '
                    'access. Defines shared base elements and composes domain '
                    'modules.',
     'id': 'https://w3id.org/ber-data/bridge-central-schema',
     'imports': ['linkml:types',
                 'core',
                 'measurements',
                 'samples',
                 'biological_identity',
                 'physical_features',
                 'attributes',
                 'phenotypic_measurements',
                 'credit_metadata',
                 'ber_feature_model',
                 'research_project',
                 'process',
                 'cross_references',
                 'dataset',
                 'experimental_design'],
     'license': 'Apache-2.0',
     'name': 'bridge-central-schema',
     'prefixes': {'CRO': {'prefix_prefix': 'CRO',
                          'prefix_reference': 'http://purl.obolibrary.org/obo/CRO_'},
                  'EDAM': {'prefix_prefix': 'EDAM',
                           'prefix_reference': 'http://edamontology.org/'},
                  'EFO': {'prefix_prefix': 'EFO',
                          'prefix_reference': 'http://www.ebi.ac.uk/efo/EFO_'},
                  'MIXS': {'prefix_prefix': 'MIXS',
                           'prefix_reference': 'https://w3id.org/mixs/'},
                  'TAXRANK': {'prefix_prefix': 'TAXRANK',
                              'prefix_reference': 'http://purl.obolibrary.org/obo/TAXRANK_'},
                  'bioportal': {'prefix_prefix': 'bioportal',
                                'prefix_reference': 'https://bioportal.bioontology.org/ontologies/'},
                  'bridge_central_schema': {'prefix_prefix': 'bridge_central_schema',
                                            'prefix_reference': 'https://w3id.org/ber-data/bridge-central-schema/'},
                  'commonmeta': {'prefix_prefix': 'commonmeta',
                                 'prefix_reference': 'https://commonmeta.org/'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'orcid': {'prefix_prefix': 'orcid',
                            'prefix_reference': 'https://orcid.org/'},
                  'rdfs': {'prefix_prefix': 'rdfs',
                           'prefix_reference': 'http://www.w3.org/2000/01/rdf-schema#'},
                  'ror': {'prefix_prefix': 'ror',
                          'prefix_reference': 'https://bioregistry.io/ror:'},
                  'schema': {'prefix_prefix': 'schema',
                             'prefix_reference': 'http://schema.org/'},
                  'skos': {'prefix_prefix': 'skos',
                           'prefix_reference': 'http://www.w3.org/2004/02/skos/core#'}},
     'see_also': ['https://github.com/doe-bridge/bridge-central-schema',
                  'https://github.com/doe-bridge/lakehouse-registry'],
     'source_file': 'src/bridge_central_schema/schema/bridge_central_schema.yaml',
     'title': 'BRIDGE Central Schema'} )

class ComparatorEnum(str, Enum):
    """
    How a reported number relates to the true value.
    """
    less_than = "less_than"
    """
    The true value is below numeric_value.
    """
    less_than_or_equal = "less_than_or_equal"
    """
    The true value is at or below numeric_value.
    """
    greater_than = "greater_than"
    """
    The true value is above numeric_value.
    """
    greater_than_or_equal = "greater_than_or_equal"
    """
    The true value is at or above numeric_value.
    """
    approximately = "approximately"
    """
    The source gave numeric_value as an approximation.
    """


class StatisticEnum(str, Enum):
    """
    Summary statistics a measurement value can report.
    """
    mean = "mean"
    """
    The arithmetic mean of the readings or individuals.
    """
    median = "median"
    """
    The median of the readings or individuals.
    """
    minimum = "minimum"
    """
    The smallest of the readings or individuals.
    """
    maximum = "maximum"
    """
    The largest of the readings or individuals.
    """
    standard_deviation = "standard_deviation"
    """
    numeric_value is itself a standard deviation, for sources that report it as its own value.
    """
    sum = "sum"
    """
    The total of the readings, such as a daily precipitation total.
    """


class ValueRoleEnum(str, Enum):
    """
    How a value came to be recorded.
    """
    measured = "measured"
    """
    The value was measured, including a summary of several measurements, such as a spatial or daily mean (give the summary in statistic).
    """
    setting = "setting"
    """
    The value was set as an experimental condition, for example growth at 5 degrees Celsius for 2 hours.
    """
    interpreted = "interpreted"
    """
    A person assigned the value after interpreting other measurements, for example a strain labelled mesophilic.
    """
    derived = "derived"
    """
    The value of one property was computed from values of other properties, for example a projected shoot area calculated from a pixel count and an image scale. A mean of readings of the same property is measured, not derived.
    """


class ValueQualifierEnum(str, Enum):
    """
    Qualifiers a source attaches to a value.
    """
    optimum = "optimum"
    """
    The value at which a process (usually growth) is best.
    """
    tolerated = "tolerated"
    """
    A value or range within which a process can occur.
    """


class MissingValueReasonEnum(str, Enum):
    """
    Reasons a measurement has no usable value.
    """
    not_determined = "not_determined"
    """
    The source says the value was not determined.
    """
    not_applicable = "not_applicable"
    """
    The property does not apply to this target.
    """
    not_reported = "not_reported"
    """
    The source leaves the value empty and gives no reason.
    """
    below_detection_limit = "below_detection_limit"
    """
    The value was below the method's detection limit.
    """
    above_detection_limit = "above_detection_limit"
    """
    The value was above the method's upper detection limit.
    """
    unknown = "unknown"
    """
    The source says the value is unknown, for example by writing unknown where the value would be.
    """
    out_of_range = "out_of_range"
    """
    The source used a sentinel value meaning the reading was outside the instrument's range.
    """


class TaxonRankEnum(str, Enum):
    """
    The rank vocabulary NCBI uses in the rank field of nodes.dmp.
    """
    acellular_root = "acellular root"
    biotype = "biotype"
    cellular_root = "cellular root"
    clade = "clade"
    class_ = "class"
    cohort = "cohort"
    domain = "domain"
    family = "family"
    forma = "forma"
    forma_specialis = "forma specialis"
    genotype = "genotype"
    genus = "genus"
    infraclass = "infraclass"
    infraorder = "infraorder"
    isolate = "isolate"
    kingdom = "kingdom"
    morph = "morph"
    no_rank = "no rank"
    order = "order"
    parvorder = "parvorder"
    pathogroup = "pathogroup"
    phylum = "phylum"
    realm = "realm"
    section = "section"
    series = "series"
    serogroup = "serogroup"
    serotype = "serotype"
    species = "species"
    species_group = "species group"
    species_subgroup = "species subgroup"
    strain = "strain"
    subclass = "subclass"
    subcohort = "subcohort"
    subfamily = "subfamily"
    subgenus = "subgenus"
    subkingdom = "subkingdom"
    suborder = "suborder"
    subphylum = "subphylum"
    subsection = "subsection"
    subspecies = "subspecies"
    subtribe = "subtribe"
    subvariety = "subvariety"
    superclass = "superclass"
    superfamily = "superfamily"
    superorder = "superorder"
    superphylum = "superphylum"
    tribe = "tribe"
    varietas = "varietas"


class TaxonNameClassEnum(str, Enum):
    """
    The name classes NCBI uses in the name class field of names.dmp. The values are the eleven classes present in the names.dmp downloaded 2026-12-21.
    """
    acronym = "acronym"
    authority = "authority"
    blast_name = "blast name"
    common_name = "common name"
    equivalent_name = "equivalent name"
    genbank_common_name = "genbank common name"
    in_part = "in-part"
    includes = "includes"
    scientific_name = "scientific name"
    synonym = "synonym"
    type_material = "type material"


class ZygosityEnum(str, Enum):
    """
    The zygosity of one variant call: VCF's GT field reduced to a term, reading 0 as the reference allele and 1 as the record's alternate allele.
    """
    heterozygous = "heterozygous"
    """
    One copy of the alternate allele (GT 0/1).
    """
    homozygous = "homozygous"
    """
    Two copies of the alternate allele (GT 1/1).
    """
    hemizygous = "hemizygous"
    """
    One allele present where only one can be (GT 1), as at a haploid or sex-chromosome locus; the usual case for bacteria and archaea.
    """
    unspecified = "unspecified"
    """
    The variant is carried but the copy number is not stated (GT ./1 or unknown).
    """


class FeatureShapeEnum(str, Enum):
    """
    Geometric shapes adopted from the point, curve, and surface entries in the Open Geospatial Consortium Observations, measurements and samples specification (OGC 20-082r4, version 3.0), The OGC codelist also has solid, which could be added if needed;
    """
    point = "point"
    """
    A zero-dimensional point geometry.
    """
    curve = "curve"
    """
    A one-dimensional line or curve geometry.
    """
    surface = "surface"
    """
    A two-dimensional area or surface geometry.
    """


class LocationConfidenceEnum(str, Enum):
    high = "high"
    """
    There is high confidence in the location coordinate information provided.
    """
    low = "low"
    """
    There is low confidence in the location coordinate information provided.
    """
    unknown = "unknown"
    """
    There is unknown confidence in the location coordinate information provided.
    """


class AltCoordinateUnitEnum(str, Enum):
    meter = "meter"
    """
    meter
    """
    feet = "feet"
    """
    feet
    """
    degree = "degree"
    """
    degree
    """
    other = "other"
    """
    Specialized, uncommon, or local unit.
    """


class ElevationDatumEnum(str, Enum):
    EGM96 = "EGM96"
    """
    Earth Gravitational Model 1996, a global geopotential model with spherical harmonic coefficients through degree and order 360.
    """
    MSL = "MSL"
    """
    Mean sea level.
    """
    NAVD88 = "NAVD88"
    """
    North American Vertical Datum of 1988.
    """
    NGVD29 = "NGVD29"
    """
    National Geodetic Vertical Datum of 1929.
    """
    WGS84 = "WGS84"
    """
    Vertical component of the World Geodetic System 1984
    """
    unknown = "unknown"
    """
    The datum used for elevation is not known.
    """
    other = "other"
    """
    A specialized or uncommon elevation datum.
    """


class VerticalPositionReferenceEnum(str, Enum):
    ground_surface = "ground_surface"
    """
    The local ground surface.
    """
    well_casing_top = "well_casing_top"
    """
    The top of the well casing.
    """
    water_bed = "water_bed"
    """
    The bottom of a water body, such as a lake, river, or stream.
    """
    water_surface = "water_surface"
    """
    The surface of a water body, such as a lake, river, or stream.
    """
    mean_sea_level = "mean_sea_level"
    """
    Mean sea level.
    """
    unknown = "unknown"
    """
    The reference used for vertical position is not known.
    """
    other = "other"
    """
    A specialized or uncommon vertical position reference.
    """


class CreditEnum(str, Enum):
    Conceptualization = "Conceptualization"
    Data_curation = "Data curation"
    Formal_analysis = "Formal analysis"
    Funding_acquisition = "Funding acquisition"
    Investigation = "Investigation"
    Methodology = "Methodology"
    Project_administration = "Project administration"
    Resources = "Resources"
    Software = "Software"
    Supervision = "Supervision"
    Validation = "Validation"
    Visualization = "Visualization"
    Writing___original_draft = "Writing original draft"
    Writing___review_AMPERSAND_editing = "Writing review and editing"
    Principal_Investigator = "Principal Investigator"
    """
    principal investigator role
    """
    Submitter = "Submitter"
    """
    the person(s) who enter study and biosample metadata into the BRIDGE submission portal
    """
    Contact_Person = "Contact Person"
    """
    The person to contact regarding the study or dataset.
    """
    Contributor = "Contributor"
    """
    The person or organization is named as a contributor to the resource, but the source does not say what their role was. Use this value only when the source gives no role. If the source gives a role that matches another value in this enum, use that value instead.
    """


class DescriptionType(str, Enum):
    """
    The type of text being represented.
    """
    abstract = "abstract"
    """
    A brief description of the resource and the context in which the resource was created.
    """
    description = "description"
    summary = "summary"
    methods = "methods"
    """
    The methodology employed for the study or research.
    """
    series_information = "series_information"
    """
    Information about a repeating series, such as volume, issue, or number.
    """
    table_of_contents = "table_of_contents"
    """
    A listing of the table of contents.
    """
    technical_info = "technical_info"
    """
    Detailed information that may be associated with design, implementation, operation, use, and/or maintenance of a process, system, or instrument. For software, this may include the contents of a README file.
    """
    acknowledgement = "acknowledgement"
    """
    Acknowledgement of contributions to the resource that are not otherwise credited.
    """
    accessibility_statement = "accessibility_statement"
    """
    Statement about the accessibility of the resource.
    """
    ai_use_statement = "ai_use_statement"
    """
    Statement about the use of artificial intelligence tools in the creation of the resource.
    """
    conflict_of_interest_statement = "conflict_of_interest_statement"
    """
    Statement disclosing any competing interests of the creators.
    """
    copyright_statement = "copyright_statement"
    """
    Statement of copyright for the resource.
    """
    data_availability_statement = "data_availability_statement"
    """
    Statement about where the data underlying the resource can be accessed, and any conditions of access.
    """
    ethics_statement = "ethics_statement"
    """
    Statement about ethical approval or ethical considerations for the work.
    """
    funding_statement = "funding_statement"
    """
    Free text statement of the funding received for the work. Use 'funding_references' for structured funding information.
    """
    versioning_statement = "versioning_statement"
    """
    Statement describing the version of the resource and how it differs from other versions.
    """
    other = "other"
    """
    Other description information that does not fit into an existing category.
    """


class EventType(str, Enum):
    """
    The type of date being represented.
    """
    accepted = "accepted"
    """
    The date that the publisher accepted the resource into their system. To indicate the start of an embargo period, use Submitted or Accepted, as appropriate.

    """
    accessed = "accessed"
    """
    The date the resource was accessed, e.g. when the resource content was retrieved for use in another resource.

    """
    approved = "approved"
    """
    The date on which a dissertation was accepted by the institution awarding the degree, a report was approved, or a standard was accepted.

    """
    available = "available"
    """
    The date the resource is made publicly available. To indicate the end of an embargo period, use Available.

    """
    copyrighted = "copyrighted"
    """
    The specific, documented date at which the resource receives a copyrighted status, if applicable.

    """
    collected = "collected"
    """
    The date or date range in which the resource content was collected. To indicate precise or particular timeframes in which research was conducted.

    """
    coverage = "coverage"
    """
    The date or date range that the content of the resource is about, e.g. the time period covered by a set of observations or a report.

    """
    created = "created"
    """
    The date the resource itself was put together; this could refer to a timeframe in ancient history, be a date range or a single date for a final component, e.g., the finalized file with all of the data.

    """
    issued = "issued"
    """
    The date that the resource is published or distributed e.g. to a data centre

    """
    submitted = "submitted"
    """
    The date the creator submits the resource to the publisher. This could be different from Accepted if the publisher then applies a selection process. To indicate the start of an embargo period, use Submitted or Accepted, as appropriate.

    """
    updated = "updated"
    """
    The date of the last update to the resource, when the resource is being added to.

    """
    valid = "valid"
    """
    The date (or date range) during which the dataset or resource is accurate.

    """
    withdrawn = "withdrawn"
    """
    The date the resource is removed.

    """
    other = "other"


class ResourceRelationshipType(str, Enum):
    """
    The relationship between two entities. For example, when a PermanentID is used to represent one of CreditMetadata's related_identifiers, the 'relationship_type' field captures the relationship between the resource being registered (A) and this ID (B).
    """
    based_on_data = "based_on_data"
    cites = "cites"
    """
    Indicates that A includes B in a citation.
    """
    collects = "collects"
    """
    Indicates that A is used to collect B, e.g. an instrument (A) used to collect a dataset (B).
    """
    compiles = "compiles"
    """
    Indicates B is the result of a compile or creation event using A. May be used for software and text, as a compiler can be a computer program or a person.
    """
    continues = "continues"
    """
    Indicates A is a continuation of the work B.
    """
    describes = "describes"
    """
    Indicates A describes B.
    """
    documents = "documents"
    """
    Indicates A is documentation about B; e.g. points to software documentation.
    """
    finances = "finances"
    has_comment = "has_comment"
    has_derivation = "has_derivation"
    has_expression = "has_expression"
    has_format = "has_format"
    has_manifestation = "has_manifestation"
    has_manuscript = "has_manuscript"
    has_metadata = "has_metadata"
    """
    Indicates resource A has additional metadata B.
    """
    has_part = "has_part"
    """
    Indicates A includes the part B. Primarily this relation is applied to container-contained type relationships. May be used for individual software modules; note that code repository-to-version relationships should be modeled using IsVersionOf and HasVersion.
    """
    has_preprint = "has_preprint"
    has_related_material = "has_related_material"
    has_reply = "has_reply"
    has_review = "has_review"
    has_translation = "has_translation"
    """
    Indicates B is a translation of A.
    """
    has_version = "has_version"
    """
    Indicates A has a version (B). The registered resource such as a software package or code repository has a versioned instance (indicates A has the instance B) e.g. it may be used to relate an un-versioned code repository to one of its specific software versions.
    """
    is_based_on = "is_based_on"
    is_basis_for = "is_basis_for"
    is_cited_by = "is_cited_by"
    """
    Indicates that B includes A in a citation.
    """
    is_collected_by = "is_collected_by"
    """
    Indicates that A is collected by B, e.g. a dataset (A) collected using an instrument (B).
    """
    is_comment_on = "is_comment_on"
    is_compiled_by = "is_compiled_by"
    """
    Indicates B is used to compile or create A. May be used for software and text, as a compiler can be a computer program or a person.
    """
    is_continued_by = "is_continued_by"
    """
    Indicates A is continued by the work B.
    """
    is_data_basis_for = "is_data_basis_for"
    is_derived_from = "is_derived_from"
    """
    Indicates B is a source upon which A is based. IsDerivedFrom should be used for a resource that is a derivative of an original resource. For example, 'A isDerivedFrom B' could describe a dataset (A) derived from a larger dataset (B) where data values have been manipulated from their original state.
    """
    is_described_by = "is_described_by"
    """
    Indicates A is described by B.
    """
    is_documented_by = "is_documented_by"
    """
    Indicates B is documentation about/explaining A; e.g. points to software documentation.
    """
    is_expression_of = "is_expression_of"
    is_financed_by = "is_financed_by"
    is_format_of = "is_format_of"
    is_identical_to = "is_identical_to"
    """
    Indicates that A is identical to B, for use when there is a need to register two separate instances of the same resource. Should be used for a resource that is the same as the registered resource but is saved in another location, e.g. another institution.
    """
    is_manifestation_of = "is_manifestation_of"
    is_manuscript_of = "is_manuscript_of"
    is_metadata_for = "is_metadata_for"
    """
    Indicates additional metadata A for a resource B.
    """
    is_new_version_of = "is_new_version_of"
    """
    Indicates A is a new edition of B, where the new edition has been modified or updated.
    """
    is_obsoleted_by = "is_obsoleted_by"
    """
    Indicates A is replaced by B.
    """
    is_original_form_of = "is_original_form_of"
    """
    Indicates A is the original form of B. May be used for different software operating systems or compiler formats, for example.
    """
    is_part_of = "is_part_of"
    """
    Indicates A is a portion of B; may be used for elements of a series. Primarily this relation is applied to container-contained type relationships. May be used for individual software modules; note that code repository-to-version relationships should be modeled using IsVersionOf and HasVersion.
    """
    is_preprint_of = "is_preprint_of"
    is_previous_version_of = "is_previous_version_of"
    """
    Indicates A is a previous edition of B.
    """
    is_published_in = "is_published_in"
    """
    Indicates A is published inside B, but is independent of other things published inside of B.
    """
    is_referenced_by = "is_referenced_by"
    """
    Indicates A is used as a source of information by B.
    """
    is_related_material = "is_related_material"
    is_replaced_by = "is_replaced_by"
    is_reply_to = "is_reply_to"
    is_required_by = "is_required_by"
    """
    Indicates A is required by B. May be used to indicate software dependencies.
    """
    is_review_of = "is_review_of"
    is_reviewed_by = "is_reviewed_by"
    """
    Indicates that A is reviewed by B.
    """
    is_same_as = "is_same_as"
    is_source_of = "is_source_of"
    """
    Indicates A is a source upon which B is based. IsSourceOf is the original resource from which a derivative resource was created. For example, 'A isSourceOf B' could describe a dataset (A) which acts as the source of a derived dataset (B) where the values have been manipulated.
    """
    is_supplement_to = "is_supplement_to"
    """
    Indicates that A is a supplement to B.
    """
    is_supplemented_by = "is_supplemented_by"
    """
    Indicates that B is a supplement to A.
    """
    is_translation_of = "is_translation_of"
    """
    Indicates A is a translation of B.
    """
    is_variant_form_of = "is_variant_form_of"
    """
    Indicates A is a variant or different form of B. Use for a different form of one thing. May be used for different software operating systems or compiler formats, for example.
    """
    is_version_of = "is_version_of"
    """
    Indicates A is a version of B. The registered resource is an instance of a target resource (indicates that A is an instance of B) e.g. it may be used to relate a specific version of a software package to its software code repository.
    """
    obsoletes = "obsoletes"
    """
    Indicates A replaces B.
    """
    other = "other"
    """
    Indicates A is related to B in a way not covered by the other relationship types. Describe the relationship in the 'relationship_type_information' field.
    """
    references = "references"
    """
    Indicates B is used as a source of information for A.
    """
    replaces = "replaces"
    requires = "requires"
    """
    Indicates A requires B. May be used to indicate software dependencies.
    """
    reviews = "reviews"
    """
    Indicates that A is a review of B.
    """
    unknown = "unknown"
    """
    The relationship between subject and object is unknown.
    """


class ResourceType(str, Enum):
    """
    The type of resource being represented. Values combine the DataCite resourceTypeGeneral vocabulary (v4.7) with the resource types used by Commonmeta, Crossref, and OSTI. Where a resource type exists in DataCite, the DataCite term is used.
    """
    article = "article"
    """
    An article not published in a journal or proceedings, e.g. a magazine or newspaper article.
    """
    audiovisual = "audiovisual"
    """
    A series of visual representations imparting an impression of motion when shown in succession. May or may not include sound.
    """
    award = "award"
    """
    Funding or support provided to an individual or organization to conduct research or academic work, e.g. a grant.
    """
    blog = "blog"
    """
    A blog; a collection of blog posts.
    """
    blog_post = "blog_post"
    """
    A single post in a blog.
    """
    book = "book"
    """
    A medium for recording information in the form of writing or images, typically composed of many pages bound together and protected by a cover.
    """
    book_chapter = "book_chapter"
    """
    One of the main divisions of a book.
    """
    book_part = "book_part"
    """
    A part of a book that is larger than a chapter.
    """
    book_section = "book_section"
    """
    A section of a book that is smaller than a chapter.
    """
    book_series = "book_series"
    """
    A series of books.
    """
    book_set = "book_set"
    """
    A set of books published together, e.g. a multi-volume work.
    """
    collection = "collection"
    """
    An aggregation of resources, which may encompass collections of one resource type as well as those of mixed types.
    """
    component = "component"
    """
    A component of another resource, e.g. a figure, table, or supplementary file.
    """
    computational_notebook = "computational_notebook"
    """
    A virtual notebook environment used for literate programming.
    """
    conference_paper = "conference_paper"
    """
    Article that is written with the goal of being accepted to a conference.
    """
    conference_proceeding = "conference_proceeding"
    """
    Collection of academic papers published in the context of an academic conference.
    """
    data_paper = "data_paper"
    """
    A factual and objective publication with a focused intent to identify and describe specific data, sets of data, or data collections to facilitate discoverability.
    """
    database = "database"
    """
    A database, i.e. an organized collection of datasets or records.
    """
    dataset = "dataset"
    """
    Data encoded in a defined structure.
    """
    dissertation = "dissertation"
    """
    A written essay, treatise, or thesis, especially one written by a candidate for the degree of Doctor of Philosophy.
    """
    document = "document"
    """
    A document that does not fit into the other text-based categories.
    """
    entry = "entry"
    """
    An entry in a reference work, e.g. an encyclopedia or dictionary.
    """
    event = "event"
    """
    A non-persistent, time-based occurrence.
    """
    image = "image"
    """
    A visual representation other than text.
    """
    instrument = "instrument"
    """
    A device, tool or apparatus used to obtain, measure and/or analyze data.
    """
    interactive_resource = "interactive_resource"
    """
    A resource requiring interaction from the user to be understood, executed, or experienced.
    """
    journal = "journal"
    """
    A scholarly publication consisting of articles that is published regularly throughout the year.
    """
    journal_article = "journal_article"
    """
    A written composition on a topic of interest, which forms a separate part of a journal.
    """
    journal_issue = "journal_issue"
    """
    An issue of a journal.
    """
    journal_volume = "journal_volume"
    """
    A volume of a journal.
    """
    letter = "letter"
    """
    A short communication, e.g. a letter to the editor.
    """
    model = "model"
    """
    An abstract, conceptual, graphical, mathematical or visualization model that represents empirical objects, phenomena, or physical processes.
    """
    output_management_plan = "output_management_plan"
    """
    A formal document that outlines how research outputs are to be handled both during a research project and after the project is completed, e.g. a data management plan.
    """
    patent = "patent"
    """
    A patent or patent application.
    """
    peer_review = "peer_review"
    """
    Evaluation of scientific, academic, or professional work by others working in the same field.
    """
    physical_object = "physical_object"
    """
    An inanimate, three-dimensional object or substance, e.g. a physical sample.
    """
    poster = "poster"
    """
    A visual presentation of research, typically displayed at a conference.
    """
    preprint = "preprint"
    """
    A version of a scholarly or scientific paper that precedes formal peer review and publication in a peer-reviewed scholarly or scientific journal.
    """
    presentation = "presentation"
    """
    A set of slides or other material used to deliver a talk.
    """
    proceedings_series = "proceedings_series"
    """
    A series of conference proceedings.
    """
    project = "project"
    """
    A planned endeavor or activity, frequently collaborative, intended to achieve a particular aim using allocated resources such as budget, time, and expertise.
    """
    protocol = "protocol"
    """
    A detailed description of the procedures used in an experiment or study.
    """
    registered_report = "registered_report"
    """
    A study design and analysis plan that is peer reviewed before the research is conducted.
    """
    report = "report"
    """
    A document that presents information in an organized format for a specific audience and purpose, e.g. a technical report.
    """
    report_component = "report_component"
    """
    A component of a report, e.g. a chapter.
    """
    report_series = "report_series"
    """
    A series of reports.
    """
    service = "service"
    """
    An organized system of apparatus, appliances, staff, etc., for supplying some function(s) required by end users.
    """
    software = "software"
    """
    A computer program other than a computational notebook, in either source code (text) or compiled form.
    """
    sound = "sound"
    """
    A resource primarily intended to be heard.
    """
    standard = "standard"
    """
    Something established by authority, custom, or general consent as a model, example, or point of reference.
    """
    study_registration = "study_registration"
    """
    A detailed, time-stamped description of a research plan, often openly shared in a registry or published in a journal before the study is conducted.
    """
    text = "text"
    """
    A resource consisting primarily of words for reading that is not covered by any other textual resource type.
    """
    web_page = "web_page"
    """
    A web page or web site.
    """
    workflow = "workflow"
    """
    A structured series of steps which can be executed to produce a final outcome, allowing users a means to specify and enact their work in a more reproducible manner.
    """
    other = "other"
    """
    A resource that does not fit into any of the other categories. Describe the resource type in the 'resource_type_detail' field.
    """


class TitleType(str, Enum):
    """
    The type of title being represented.
    """
    subtitle = "subtitle"
    """
    Any subtitle for the resource.
    """
    alternative_title = "alternative_title"
    """
    Other title(s) or names for the resource.
    """
    translated_title = "translated_title"
    """
    Translation of the title into another language.
    """
    other = "other"
    """
    Anything that doesn't fit into the above categories.
    """


class ContigCollectionTypeEnum(str, Enum):
    """
    Kind of contig collection, using the values and descriptions of KBase CDM ContigCollectionType.
    """
    isolate = "isolate"
    """
    Sequences assembled from DNA of isolated organism.
    """
    Metagenome_Assembled_Genome = "mag"
    """
    Sequences assembled from DNA of mixed community and binned.
    """
    metagenome = "metagenome"
    """
    Sequences assembled from DNA of mixed community.
    """
    metatranscriptome = "metatranscriptome"
    """
    Sequences assembled from RNA of mixed community.
    """
    Single_Amplified_Genome = "sag"
    """
    Sequences assembled from DNA of single cell.
    """
    virus = "virus"
    """
    Sequences assembled from uncultivated virus genome (DNA/RNA).
    """
    marker = "marker"
    """
    Sequences from targeted region of DNA.
    """


class ScoreTypeEnum(str, Enum):
    """
    Kind of number in a feature's score column.
    """
    Bit_score = "bit_score"
    """
    A score normalised so that scores from different searches compare, in bits.
    """
    E_value = "e_value"
    """
    Expected number of hits at least this good by chance.
    """
    P_value = "p_value"
    """
    Probability of a result at least this extreme by chance.
    """
    score = "score"
    """
    A tool-specific score of no more specific kind.
    """


class MethodEnum(str, Enum):
    """
    Annotation method or reference database that produced an evidence hit.
    """
    pfam = "pfam"
    """
    Pfam protein families, https://www.ebi.ac.uk/interpro/entry/pfam/
    """
    cog = "cog"
    """
    Clusters of Orthologous Genes, https://www.ncbi.nlm.nih.gov/research/cog/
    """
    tigrfam = "tigrfam"
    """
    TIGRFAMs protein families, https://www.ncbi.nlm.nih.gov/genome/annotation_prok/tigrfams/
    """
    smart = "smart"
    """
    SMART protein domains, https://smart.embl.de/
    """
    supfam = "supfam"
    """
    SUPERFAMILY structural domain assignments, https://supfam.org/
    """
    cath_funfam = "cath_funfam"
    """
    CATH functional families (FunFams), https://www.cathdb.info/
    """
    ko_ec = "ko_ec"
    """
    KEGG Orthology assignments and the EC numbers that come with them, https://www.genome.jp/kegg/ko.html
    """
    tmhmm = "tmhmm"
    """
    TMHMM transmembrane helix predictions.
    """
    signalp = "signalp"
    """
    SignalP signal peptide predictions.
    """


class TopologyEnum(str, Enum):
    """
    Reference topology used by location validation and distance queries.
    """
    linear = "linear"
    """
    Linear reference with no origin wrap.
    """
    circular = "circular"
    """
    Circular reference whose final base is adjacent to base one.
    """


class LocationOperatorEnum(str, Enum):
    """
    Relationship between ordered location parts.
    """
    single = "single"
    """
    One interval.
    """
    join = "join"
    """
    Parts are joined end to end.
    """
    order = "order"
    """
    Parts have known order without asserting a joined sequence.
    """


class EndpointStatusEnum(str, Enum):
    """
    Relationship of the true endpoint to the reported position.
    """
    exact = "exact"
    """
    Exact coordinate.
    """
    before = "before"
    """
    Endpoint is before the reported coordinate, possibly outside the presented sequence.
    """
    after = "after"
    """
    Endpoint is after the reported coordinate, possibly outside the presented sequence.
    """


class StrandEnum(str, Enum):
    """
    GFF3 column-7 strand values.
    """
    PLUS_SIGN = "+"
    """
    Plus/forward strand.
    """
    _ = "-"
    """
    Minus/reverse strand.
    """
    FULL_STOP = "."
    """
    Not stranded (GFF3 default).
    """
    QUESTION_MARK = "?"
    """
    Strand is relevant but unknown (GFF3 allowance).
    """


class CoordinateSystemEnum(str, Enum):
    """
    Which coordinate space a SequenceFeature's start/end are measured in.
    """
    contig = "contig"
    """
    start/end are nucleotide positions on the referenced Contig.
    """
    protein = "protein"
    """
    start/end are amino-acid positions within the parent feature's translated sequence, not nucleotide positions on any contig.
    """


class MaterialProcessingEnum(str, Enum):
    """
    A set of labels for common processes that involve the transformation of physical materials.
    """
    extraction = "extraction"
    pooling = "pooling"
    mixing = "mixing"
    fractionation = "fractionation"
    filtration = "filtration"
    cultivation = "cultivation"


class DataGenerationEnum(str, Enum):
    """
    A set of labels for common processes that involve the generation of data about physical entities.
    """
    nucleic_acid_sequencing = "nucleic_acid_sequencing"
    mass_spectrometry = "mass_spectrometry"
    imaging = "imaging"


class DataTransformationEnum(str, Enum):
    """
    A set of labels for common processes that involve the transformation of data.
    """
    annotation = "annotation"
    assembly = "assembly"
    taxonomy_analysis = "taxonomy_analysis"
    molecular_formula_assignment = "molecular_formula_assignment"


class MappingPredicateEnum(str, Enum):
    """
    SKOS match relations, the predicate vocabulary SSSOM uses.
    """
    exactMatch = "exactMatch"
    closeMatch = "closeMatch"
    broadMatch = "broadMatch"
    """
    The object is broader than the subject.
    """
    narrowMatch = "narrowMatch"
    """
    The object is narrower than the subject.
    """
    relatedMatch = "relatedMatch"



class Thing(ConfiguredBaseModel):
    """
    Anything about which the schema records facts in one whole row of its own table, in a schema normalized to third normal form, other than a table that only joins rows of other tables.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'aliases': ['entity', 'entity type', 'record subject'],
         'comments': ['The root class. It has no slots of its own, so a class that is '
                      'a Thing does not have to have an identifier. Measurement is a '
                      'Thing but not Identified, because most measurements have no '
                      'identifier of their own.',
                      'A table that only joins other tables is one whose primary key '
                      'is made only of foreign keys to other tables. '
                      'Entity-relationship modeling calls these relationship tables or '
                      'associative entities.',
                      'The definition says which things the schema keeps rows for. It '
                      'does not claim that the thing is a row.',
                      "Before Thing was added, the schema's only class was NamedThing, "
                      'with class_uri schema:Thing. schema:Thing is now a related '
                      'mapping on Thing.'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/core',
         'related_mappings': ['biolink:Entity', 'schema:Thing', 'BFO:0000001'],
         'see_also': ['https://doi.org/10.1145/320434.320440']})

    pass


class Identified(ConfiguredBaseModel):
    """
    A mixin for classes whose instances each have a required, unique identifier.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'aliases': ['identifiable', 'has identifier', 'identified thing'],
         'comments': ['Sample is a Thing with this mixin, so every Sample requires an '
                      'id.'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/core',
         'mixin': True})

    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class Measurable(ConfiguredBaseModel):
    """
    A mixin for classes whose instances can be the Thing whose property a measurement reports.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'aliases': ['feature of interest', 'measured thing', 'observable thing'],
         'close_mappings': ['sosa:FeatureOfInterest'],
         'comments': ['Measurable has no slots. It marks which classes can be the '
                      'feature_of_interest of a Measurement.',
                      'Measurement.feature_of_interest keeps range uriorcurie rather '
                      'than Measurable, because gen-sqlddl would turn a Measurable '
                      'range into an integer foreign key to an empty Measurable '
                      'table.'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/core',
         'mixin': True})

    pass


class Measurement(Thing):
    """
    A Thing that states one value of one property of one target, as reported by a source.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'any_of': [{'slot_conditions': {'raw_value': {'name': 'raw_value',
                                                       'required': True}}},
                    {'slot_conditions': {'numeric_value': {'name': 'numeric_value',
                                                           'required': True}}},
                    {'slot_conditions': {'minimum_numeric_value': {'name': 'minimum_numeric_value',
                                                                   'required': True}}},
                    {'slot_conditions': {'maximum_numeric_value': {'name': 'maximum_numeric_value',
                                                                   'required': True}}},
                    {'slot_conditions': {'coded_value': {'name': 'coded_value',
                                                         'required': True}}},
                    {'slot_conditions': {'missing_value_reason': {'name': 'missing_value_reason',
                                                                  'required': True}}}],
         'close_mappings': ['sosa:Observation', 'nmdc:QuantityValue'],
         'comments': ['A measurement may carry a number with a unit, a range, a '
                      'summary statistic, a categorical term, or only the source text, '
                      'and it may say why no value is present. The 2026-09-30 '
                      'hackathon chose to start with this single class and add an '
                      'Observation class only when data shows a need for one.',
                      'Measurement is a Thing without the Identified mixin, so it has '
                      'no required identifier (see measurement_id). This keeps '
                      'hackathon raised item R43: a measurement is a specific event, '
                      'not a named entity.',
                      'A measurement must carry at least one of raw_value, '
                      'numeric_value, minimum_numeric_value, maximum_numeric_value, '
                      'coded_value or missing_value_reason, so an empty measurement '
                      'fails validation.',
                      'A measurement names its property with exactly one of '
                      'observed_property (an identifier) or property_label (free '
                      'text). property_label is the catch-all for values whose '
                      'property has no identifier yet, as MIxS misc_param, NMDC '
                      'PropertyAssertion and BERtron Attribute allow.',
                      'The value slots come in two groups. raw_value, numeric_value, '
                      'minimum_numeric_value, maximum_numeric_value, unit and '
                      'coded_value hold the value itself: raw_value as the source '
                      'wrote it, the others as parsed from it (numeric_value for a '
                      'number, coded_value for a category). comparator, statistic, '
                      'standard_deviation, sample_size, value_role, value_qualifier '
                      'and missing_value_reason say something about that value.',
                      'A source cell that holds several values (for example a width '
                      'and a length) becomes several measurements that share '
                      'source_record_id and source_field.',
                      'A measurement carries no treatment slot. Treatment is design '
                      'information about the target, not about the act of measuring, '
                      "so it lives in the experimental design module: a sample's arm "
                      'is its treatment_group, and the path from a measurement on a '
                      'physical feature to its arm is tracked in issue #156. A '
                      'free-text treatment slot sat here until pull request #155 '
                      'removed it.'],
         'exactly_one_of': [{'slot_conditions': {'observed_property': {'name': 'observed_property',
                                                                       'required': True}}},
                            {'slot_conditions': {'property_label': {'name': 'property_label',
                                                                    'required': True}}}],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/measurements',
         'slot_usage': {'observed_property': {'name': 'observed_property',
                                              'recommended': True},
                        'raw_value': {'name': 'raw_value', 'recommended': True}}})

    measurement_id: Optional[str] = Field(default=None, description="""An identifier for this measurement, when the source has one or BRIDGE mints one on ingest. Optional, because many sources (ESS-DIVE among them) do not identify individual measurements.""", json_schema_extra = { "linkml_meta": {'comments': ["Not named id: the central schema's id slot is an identifier, "
                      'which LinkML makes required, and most measurements have no '
                      'identifier.'],
         'domain_of': ['Measurement']} })
    observed_property: Optional[str] = Field(default=None, description="""The property that was measured, as a BRIDGE property identifier (bridge_property:).""", json_schema_extra = { "linkml_meta": {'aliases': ['measurement_type', 'variable'],
         'comments': ['Each bridge_property: term has an ID, a label and a definition '
                      'in terms/bridge_property.tsv, and mappings to BERVO, MIxS and '
                      'other vocabularies in mappings/observed_property.sssom.tsv. New '
                      "terms are added by pull request. A term's ID does not change "
                      'once merged; its label and definition can be edited.'],
         'domain_of': ['Measurement'],
         'exact_mappings': ['sosa:observedProperty'],
         'recommended': True} })
    property_label: Optional[str] = Field(default=None, description="""The name of the measured property as free text, for values whose property has no BRIDGE identifier yet. Use observed_property instead whenever an identifier exists.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:has_attribute_label', 'MIXS:0000752'],
         'domain_of': ['Measurement']} })
    feature_of_interest: Optional[str] = Field(default=None, description="""A reference to the thing a record describes. For an Attribute, it is the record that the key and value are about. For a Measurement, it is the target whose property was measured: a sample, an organism, a site or plot, a stream. Only a reference: classes for samples belong to the Samples, Projects, and Processes Modelling Squad, and classes for sites, plots and other landscape features to the Landscape/Physical Features module proposed in the 2026-10-07 BRIDGE DM notes.""", json_schema_extra = { "linkml_meta": {'comments': ['Defined here rather than in measurements.yaml so that Attribute '
                      'and Measurement share one definition, and attributes.yaml needs '
                      'only core, not the Measurement module.',
                      'sosa:hasFeatureOfInterest links an observation, actuation or '
                      'sampling to the thing it is about. That fits Measurement '
                      "exactly, which is the slot's first use. It fits Attribute only "
                      'loosely, because an Attribute is not an observation.',
                      'The range stays uriorcurie until '
                      'https://github.com/doe-bridge/bridge-central-schema/issues/71 '
                      'decides it.'],
         'domain_of': ['Measurement', 'Attribute'],
         'exact_mappings': ['sosa:hasFeatureOfInterest']} })
    raw_value: Optional[str] = Field(default=None, description="""The value exactly as it appeared at the source, including its unit text, ranges, qualifiers and any non-ASCII characters. Never edited. The other value slots are parsed from it.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:has_raw_value'],
         'domain_of': ['Measurement'],
         'recommended': True} })
    numeric_value: Optional[float] = Field(default=None, title="Numeric value", description="""A single number parsed from the source's text: raw_value on a Measurement, value on an Attribute.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:has_numeric_value', 'OBI:0001937'],
         'comments': ['Defined here rather than in measurements.yaml or '
                      'attributes.yaml so that Attribute and Measurement share one '
                      'definition. Before this, each module defined its own '
                      'numeric_value with the same URI.'],
         'domain_of': ['Measurement', 'Attribute']} })
    minimum_numeric_value: Optional[float] = Field(default=None, description="""The lower end of a range, or the lower bound of a one-sided value.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:has_minimum_numeric_value'],
         'domain_of': ['Measurement']} })
    maximum_numeric_value: Optional[float] = Field(default=None, description="""The upper end of a range, or the upper bound of a one-sided value.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:has_maximum_numeric_value'],
         'domain_of': ['Measurement']} })
    unit: Optional[str] = Field(default=None, description="""The unit as a UCUM code, written in printable ASCII (for example um, not µm). Leave empty for values without a unit, such as pH. The source's own spelling stays in raw_value. UCUM is a grammar rather than a fixed list, so most units can be written even when no common code exists, and annotations in braces cover counted things ({cells}/g). When a unit cannot be written in UCUM, leave unit empty and keep the source's unit in raw_value. Many units from QUDT (used by ESS-DIVE) carry a UCUM code (qudt:ucumCode) that can go here.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:has_unit'],
         'domain_of': ['Measurement', 'TreatmentGroupFactorValueAssociation']} })
    unit_basis: Optional[str] = Field(default=None, description="""What the unit is expressed relative to, when the unit alone does not say, such as dry weight. Some bases fit UCUM annotations (mg{C}/L); this slot is for those that do not. Free text until examples settle a vocabulary.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    coded_value: Optional[str] = Field(default=None, description="""A categorical value as a code from an ontology or controlled vocabulary, parsed from raw_value the way numeric_value is parsed for a number, such as METPO:1000615 (mesophilic). The source wording stays in raw_value.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    comparator: Optional[ComparatorEnum] = Field(default=None, description="""How the true value relates to numeric_value, for values reported as above or below a number, such as below a detection limit. When the source gives the limit as a number, record it in numeric_value with a comparator; when it gives no number, use missing_value_reason below_detection_limit instead.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    statistic: Optional[StatisticEnum] = Field(default=None, description="""The summary statistic that numeric_value reports, when the source value summarizes several readings or individuals.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    standard_deviation: Optional[float] = Field(default=None, description="""The standard deviation reported with a mean, in the same unit.""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    sample_size: Optional[int] = Field(default=None, description="""How many readings, replicates or individuals a statistic summarizes.""", ge=1, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    value_role: Optional[ValueRoleEnum] = Field(default=None, description="""Whether the value was measured, set as an experimental condition, or assigned by a person interpreting other measurements.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    value_qualifier: Optional[ValueQualifierEnum] = Field(default=None, description="""A qualifier the source attaches to the value, such as an optimum (optimal growth at 10 MPa).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    missing_value_reason: Optional[MissingValueReasonEnum] = Field(default=None, description="""Why no usable value is present. Sources often write these as text (not determined) or as sentinel numbers (-9999); record the source text in raw_value.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    measurement_method: Optional[str] = Field(default=None, description="""How the value was obtained: a protocol name, a method reference, or the source's companion method field (for example an NMDC ph_meth value).""", json_schema_extra = { "linkml_meta": {'close_mappings': ['sosa:usedProcedure'], 'domain_of': ['Measurement']} })
    instrument: Optional[str] = Field(default=None, description="""The instrument or sensor that produced the value.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['sosa:madeBySensor'], 'domain_of': ['Measurement']} })
    observed_time: Optional[str] = Field(default=None, description="""When the property was observed, in ISO 8601 at whatever resolution the source gives: a year (2021), a year and month (2021-06), a date (2021-06-15), or a date-time with a UTC offset (2021-06-15T14:30:00-07:00). A time of day must carry an offset; a date or coarser does not.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['sosa:phenomenonTime'], 'domain_of': ['Measurement']} })
    observed_start_time: Optional[str] = Field(default=None, description="""The start of the period a value covers, for sources that report a start and an end instead of one time. Same format as observed_time.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    observed_end_time: Optional[str] = Field(default=None, description="""The end of the period a value covers. Same format as observed_time.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    source_system: Optional[str] = Field(default=None, description="""The system the value came from. Use the BER lakehouse registry entry (https://github.com/doe-bridge/lakehouse-registry) for the source's schema when it has one, such as ber_registry:schema-jgi-gold; otherwise the system's name, such as BASIN-3D (USGS).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    source_record_id: Optional[str] = Field(default=None, description="""The identifier of the source record the value came from, in the source's own format. The schema does not impose a format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    source_field: Optional[str] = Field(default=None, description="""The source field, column or slot the value came from, named as the source names it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    quality_flag: Optional[str] = Field(default=None, description="""A flag from the source or from BRIDGE curation, such as needs_review for a value that could not be parsed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })

    @field_validator('observed_property')
    def pattern_observed_property(cls, v):
        pattern=re.compile(r"^bridge_property:[a-z0-9_]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid observed_property format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid observed_property format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('unit')
    def pattern_unit(cls, v):
        pattern=re.compile(r"^[!-~]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid unit format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid unit format: {v}"
            raise ValueError(err_msg)
        return v


class Sample(Measurable, Identified, Thing):
    """
    A material entity that is part of a target or a member of a population, and that was selected or collected so that what is learned from it can be generalized to that target or population.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'aliases': ['specimen',
                     'subsample',
                     'aliquot',
                     'material sample',
                     'sampling unit',
                     'portion',
                     'fraction'],
         'close_mappings': ['sosa:Sample'],
         'comments': ['A part of a target can be a portion of something continuous, '
                      'such as a leaf from a tree or a scoop of mud from a beach. A '
                      'member of a population can be one individual, such as a tree in '
                      'a forest or a bacterium in a colony.',
                      'Material means it has mass and takes up space. A transect, a '
                      'plot or a subset of a dataset is not a Sample. A measurement on '
                      'one names it in feature_of_interest.',
                      'Something taken from a sample that represents nothing, such as '
                      'a discarded supernatant or a colony picked because it looked '
                      'unusual, is an output of processing and not a Sample.'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/samples',
         'mixins': ['Identified', 'Measurable'],
         'narrow_mappings': ['OBI:0000747',
                             'OBI:0100051',
                             'dwc:MaterialSample',
                             'odm2sft:specimen'],
         'see_also': ['https://doe-bridge.github.io/bridge-central-schema/decisions/sample-is-material/']})

    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:description'} })
    derived_from_samples: Optional[list[str]] = Field(default=None, description="""The samples this sample was taken or made from, such as the scoop of mud a silt fraction was separated from, or the cores pooled into a composite.""", json_schema_extra = { "linkml_meta": {'aliases': ['subsample of', 'child of', 'parent sample'],
         'close_mappings': ['prov:wasDerivedFrom',
                            'RO:0001000',
                            'odm2rel:isDerivedFrom'],
         'domain_of': ['Sample']} })
    sample_of: Optional[str] = Field(default=None, description="""The target or population this sample is intended to represent, such as a beach, the silt of a beach, a forest, or the red blood cells of a person.""", json_schema_extra = { "linkml_meta": {'aliases': ['sampled feature',
                     'is sample of',
                     'represents',
                     'target',
                     'population'],
         'comments': ['Prefer the id of a specific instance, such as the sample a '
                      'subsample was taken to represent, a physical feature, or an '
                      'outside record such as the UniProt accession of the protein an '
                      'enzyme sample represents. An ontology class, such as an ENVO '
                      'term, is accepted when the target has no id of its own, but it '
                      'says only what kind of target it is, not which one. Leave '
                      'sample_of out when neither is known.',
                      'Range is uriorcurie rather than a class because the target can '
                      'be of any type, and a polymorphic range would give the SQL DDL '
                      'a foreign key to an empty table.',
                      'Recommended rather than required because, as the SOSA '
                      'definition notes, the identity and even the type of the target '
                      'may not be known when observations are made.'],
         'domain_of': ['Sample'],
         'exact_mappings': ['sosa:isSampleOf'],
         'recommended': True} })
    part_of_experiment: Optional[str] = Field(default=None, description="""The Experiment this record belongs to.""", json_schema_extra = { "linkml_meta": {'comments': ['One slot for both edges. On a TreatmentGroup it is recommended: '
                      "an arm is one cell of a specific experiment's design, stated "
                      'whenever the source states one. On a Sample it is the '
                      "membership edge, and optional: every sample in an experiment's "
                      'scope carries it, whether or not the sample was assigned to a '
                      'treatment group, so observational samples connect to their '
                      'experiment directly.',
                      'Sources that do not collect information at the experiment grain '
                      'have no rows in these tables, rather than rows with the slot '
                      'empty.'],
         'domain_of': ['Sample', 'TreatmentGroup']} })
    treatment_group: Optional[str] = Field(default=None, description="""The treatment group a record belongs to. For a TreatmentGroupFactorValueAssociation, the group whose recipe it itemizes. For a Sample, the arm the sample was assigned to.""", json_schema_extra = { "linkml_meta": {'comments': ['Optional on Sample: samples in an observational experiment have '
                      'none. When a sample has one and both the group and the sample '
                      'state an experiment, they must name the same one. A container '
                      'query checks that, because the schema cannot: '
                      'test_sample_and_its_treatment_group_name_the_same_experiment in '
                      'tests/test_database.py.'],
         'domain_of': ['Sample', 'TreatmentGroupFactorValueAssociation'],
         'structured_aliases': [{'literal_form': 'assigned group',
                                 'predicate': 'EXACT_SYNONYM'},
                                {'literal_form': 'arm', 'predicate': 'EXACT_SYNONYM'}]} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class NCBITaxon(Measurable, Identified, Thing):
    """
    An entry in the NCBI Taxonomy: the reference identity shared by everything classified under it, such as its scientific name, rank and common names. It records what does not change when an individual is mutated, bred or modified. Line-level identity is a Strain, and the material individual is a Sample.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['dwc:Taxon',
                            'schema:Taxon',
                            'NCIT:C40098',
                            'edam:data_1868'],
         'close_mappings': ['biolink:OrganismTaxon', 'nmdc:NcbiTaxon'],
         'comments': ['Named NCBITaxon, not Taxon or OrganismTaxon, because the class '
                      'is at once narrower and broader than those names: narrower than '
                      'a generic Taxon, which can be a node of any classification '
                      'hierarchy, because every record here is an NCBI Taxonomy entry; '
                      'and broader than a classification of specific organisms, '
                      'because NCBI Taxonomy includes environmental and metagenome '
                      'entries, such as soil metagenome (NCBITaxon:410658), which '
                      'classify a whole community in a sample rather than one kind of '
                      'organism.',
                      'Records are reference data: bulk loads from NCBI Taxonomy '
                      'covering the taxa BRIDGE data references, not rows entered one '
                      'at a time by data stewards, and not a mirror of the whole '
                      'hierarchy.',
                      'Slots mirror what the NCBI taxdump publishes, so rows load from '
                      'it without invented values (#138): id, parent_taxon and '
                      'taxon_rank come from nodes.dmp, and name and common_names from '
                      'names.dmp rows (name classes scientific name, common name and '
                      'genbank common name). Fields NCBI does not publish, such as a '
                      'genus or specific-epithet field, are not slots here.',
                      'The id is the NCBI Taxonomy CURIE, such as NCBITaxon:3694 for '
                      'Populus trichocarpa, so records join across sources without '
                      'minting. A retired id that NCBI has merged away (merged.dmp) is '
                      'resolved to its current id at load time, not stored. Ids from '
                      'other authorities, such as GTDB, LPSN, SeqCode or tool-assigned '
                      'taxon ids on JGI MAG records, are not NCBI fields and are not '
                      'stored on this class (#138).',
                      'Ancestor queries, such as every Proteobacteria record with some '
                      'measured property, are served by a taxonomy closure '
                      'materialized from parent_taxon at load time; that is why there '
                      'are no per-rank slots such as kingdom, phylum or genus.',
                      'Linking a Sample to a taxon through sample_of is recommended, '
                      'not required; some submission targets require it for particular '
                      'sample kinds, as JGI does for viral samples.',
                      'Taxon-level facts, such as an expected genome size or a '
                      "tolerated pressure range (nmdc:Organism's estimated_size and "
                      "gc_content, GOLD's per-organism measurements), are plain "
                      'Measurements whose feature_of_interest is the taxon: the class '
                      'is Measurable. A reference-scoped Measurement subclass, which '
                      'would only have constrained feature_of_interest to a reference '
                      'record, was judged not enough of an extension to warrant its '
                      'own table in this first iteration; the same decision removed '
                      'VariantMeasurement.',
                      'Measurement-populus-trichocarpa-expected-genome-size.yaml is a '
                      'Measurement of this kind, with NCBITaxon:3694 as its '
                      'feature_of_interest.'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/biological_identity',
         'mixins': ['Identified', 'Measurable'],
         'related_mappings': ['nmdc:Organism', 'COB:0000022'],
         'slot_usage': {'name': {'close_mappings': ['dwc:scientificName'],
                                 'description': 'The scientific name of the taxon, '
                                                'such as Populus trichocarpa.',
                                 'name': 'name'}},
         'structured_aliases': [{'contexts': ['https://biolink.github.io/biolink-model/OrganismTaxon/'],
                                 'description': 'The name Biolink gives this concept; '
                                                'this class is named for the authority '
                                                'instead, so the ontology name rides '
                                                'as an alias.',
                                 'literal_form': 'OrganismTaxon',
                                 'predicate': 'EXACT_SYNONYM'},
                                {'description': 'Broader: Darwin Core, schema.org and '
                                                "NCIT's Taxon is a node of any "
                                                'taxonomy, not specifically an NCBI '
                                                'Taxonomy entry.',
                                 'literal_form': 'taxon',
                                 'predicate': 'BROAD_SYNONYM'}]})

    name: Optional[str] = Field(default=None, description="""The scientific name of the taxon, such as Populus trichocarpa.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'close_mappings': ['dwc:scientificName'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    taxon_rank: Optional[TaxonRankEnum] = Field(default=None, description="""The rank of the taxon, from the fixed vocabulary NCBI uses in the rank field of nodes.dmp: species, genus, strain, no rank.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['schema:taxonRank'],
         'domain_of': ['NCBITaxon'],
         'exact_mappings': ['dwc:taxonRank'],
         'examples': [{'value': 'species'}, {'value': 'genus'}]} })
    common_names: Optional[list[str]] = Field(default=None, description="""The common (vernacular) names of the taxon. Multivalued because names.dmp holds one row per name and a taxon can have several: Populus trichocarpa has black cottonwood and western balsam poplar. Loads take the common name and genbank common name classes.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NCBITaxon'], 'exact_mappings': ['dwc:vernacularName']} })
    parent_taxon: Optional[str] = Field(default=None, description="""The taxon one rank up that this taxon belongs to: Populus trichocarpa's parent_taxon is the genus Populus.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['dwc:parentNameUsageID'],
         'domain_of': ['NCBITaxon'],
         'exact_mappings': ['schema:parentTaxon']} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class Strain(Measurable, Identified, Thing):
    """
    A named genetic line of organisms within one taxon, maintained and propagated as a unit of genetic identity: a microbial strain or isolate, a plant germplasm accession or cultivar, or an animal breed or stock. Deriving a line by breeding, mutagenesis, engineering or isolation creates a new Strain; the taxon it is classified_as stays the same.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['GENO:0000112'],
         'comments': ['GENO:0000112 defines a strain or breed as organisms "bred or '
                      'experimentally manipulated with the goal of being genetically '
                      'identical". This class also takes lines maintained and named '
                      'without being isogenic: a heterogeneous landrace accession is a '
                      'Strain.',
                      'An isolate (the lineage from one isolation event, possibly not '
                      'yet designated) and a strain (the named, propagated identity) '
                      "share this class; an isolate's name goes in name or "
                      'alternative_names, where nmdc-schema uses a separate '
                      'isolate_name slot.',
                      'The material individuals and portions of a line are Samples '
                      'whose sample_of points at the Strain; a Sample whose line is '
                      'unknown points sample_of at the NCBITaxon. The act that creates '
                      'a line can be recorded as a Process whose has_inputs names the '
                      'parent Strain or source Sample and whose has_outputs names the '
                      'new Strain.',
                      'Examples. A microbial isolate: id '
                      'example:strain-shewanella-pv-4, name PV-4, classified_as '
                      'NCBITaxon:359303 (Shewanella loihica), alternative_names [DSM '
                      '17748], source_accessions [atcc:BAA-1088]. A plant germplasm '
                      'accession: id example:strain-besc-97, name BESC-97, '
                      'classified_as NCBITaxon:3694 (Populus trichocarpa). An '
                      'engineered derivative of PV-4 would be a new Strain whose '
                      'derived_from_strains names example:strain-shewanella-pv-4 and '
                      'whose classified_as stays NCBITaxon:359303. Full records are in '
                      'tests/data/valid (Strain-*.yaml).'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/biological_identity',
         'mixins': ['Identified', 'Measurable'],
         'related_mappings': ['EFO:0007059', 'nmdc:Organism'],
         'slot_usage': {'name': {'description': "The line's designation, such as PV-4, "
                                                'DSM 17748 or BESC-97.',
                                 'name': 'name'}},
         'structured_aliases': [{'literal_form': 'line', 'predicate': 'EXACT_SYNONYM'},
                                {'description': 'A named plant variety propagated for '
                                                'cultivation.',
                                 'literal_form': 'cultivar',
                                 'predicate': 'NARROW_SYNONYM'},
                                {'description': 'A named animal line.',
                                 'literal_form': 'breed',
                                 'predicate': 'NARROW_SYNONYM'},
                                {'description': 'A maintained laboratory or breeding '
                                                'population.',
                                 'literal_form': 'stock',
                                 'predicate': 'NARROW_SYNONYM'},
                                {'description': 'The microbial lineage from one '
                                                'isolation event, possibly not yet '
                                                'designated as a named strain.',
                                 'literal_form': 'isolate',
                                 'predicate': 'NARROW_SYNONYM'},
                                {'description': 'Related, not equivalent: a germplasm '
                                                'accession may be a heterogeneous '
                                                'collection of slightly different '
                                                'genotypes maintained together, not '
                                                'one genetically uniform line.',
                                 'literal_form': 'germplasm',
                                 'predicate': 'RELATED_SYNONYM'},
                                {'description': 'Related, not equivalent: an accession '
                                                "is strictly a repository's catalog "
                                                'entry for deposited material, and '
                                                'those catalog ids go in '
                                                'source_accessions; plant collections '
                                                'also use the word for the maintained '
                                                'line itself.',
                                 'literal_form': 'accession',
                                 'predicate': 'RELATED_SYNONYM'}]})

    name: Optional[str] = Field(default=None, description="""The line's designation, such as PV-4, DSM 17748 or BESC-97.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:description'} })
    classified_as: str = Field(default=..., description="""The taxon this strain belongs to: the classification that does not change when the line is bred, mutated or engineered.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:classified_as', 'biolink:in_taxon'],
         'comments': ['Single-valued: a strain is classified under one NCBI taxon; '
                      'nmdc:classified_as is multivalued.'],
         'domain_of': ['Strain']} })
    derived_from_strains: Optional[list[str]] = Field(default=None, description="""The strains this strain was derived from: the pedigree parents of a cross, the background line of an engineered mutant, or the strain an isolate was subcultured from. Named apart from Sample's derived_from_samples, which records material lineage.""", json_schema_extra = { "linkml_meta": {'aliases': ['parent line', 'background', 'pedigree parent'],
         'close_mappings': ['prov:wasDerivedFrom'],
         'domain_of': ['Strain']} })
    alternative_names: Optional[list[str]] = Field(default=None, description="""Other designations the line is known by, such as another collection's strain number or a synonymous cultivar name.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Strain']} })
    source_accessions: Optional[list[str]] = Field(default=None, description="""Identifiers for this line in germplasm repositories or culture collections, such as atcc:BAA-1088 or a GRIN accession URL.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Strain']} })
    reference_publications: Optional[list[str]] = Field(default=None, description="""A publication, genome report or database record describing this line, taxon or genotype, as a DOI, PMID or URL, following the MIxS ref_biomaterial pattern.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:ref_biomaterial', 'MIXS:0000025'],
         'domain_of': ['Strain', 'Genotype']} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class Genotype(Identified, Thing):
    """
    Information about the genetic makeup of a line: a genomic background plus the variations known relative to it. A Genotype is a description, not material. The line it describes is a Strain, named by genotype_of_strains; the material individuals are Samples, which point sample_of at the Strain or taxon, never at a Genotype.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Revising the known variants makes a new Genotype record; the '
                      'Strain it describes stays the same record. Strain and Genotype '
                      'are many-to-many: independently derived lines can carry the '
                      'same genotype, and one line can have several Genotype records.',
                      'A Strain with no Genotype rows is an uncharacterized line. A '
                      'genotype reported with no named line is recorded as a minimal '
                      'Strain (its taxon and nothing more) that the Genotype '
                      'describes.',
                      'Measurements target the thing they describe: an inbreeding '
                      'coefficient or heterozygosity targets the Strain, an allele '
                      'frequency targets the Variant, and call-set quality stays with '
                      'the dataset reference_publications points at.',
                      'Per-locus detail is GenotypeVariantAssociation rows. A genotype '
                      'whose variation complement is a whole dataset, such as '
                      'resequencing variant calls, points reference_publications at '
                      'the dataset.',
                      'Example: id example:genotype-besc-97, name BESC-97 resequencing '
                      'genotype, genotype_of_strains [example:strain-besc-97], '
                      'genomic_background example:strain-nisqually-1, and '
                      'reference_publications pointing at the resequencing variant '
                      'dataset; individually referenced calls become '
                      "GenotypeVariantAssociation rows, the rest stay in the dataset's "
                      'files.'],
         'exact_mappings': ['GENO:0000536', 'biolink:Genotype'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/biological_identity',
         'mixins': ['Identified'],
         'slot_usage': {'name': {'description': 'The genotype label as reported, such '
                                                'as pif4-101/pif4-101; Col-0 for a '
                                                'mutant line or BESC-97 resequencing '
                                                'genotype for a resequenced accession.',
                                 'name': 'name'}}})

    name: Optional[str] = Field(default=None, description="""The genotype label as reported, such as pif4-101/pif4-101; Col-0 for a mutant line or BESC-97 resequencing genotype for a resequenced accession.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:description'} })
    genotype_of_strains: Optional[list[str]] = Field(default=None, description="""The strains whose genetic makeup this genotype describes. More than one when independently derived lines carry the same genotype; empty for a designed genotype that no line carries yet.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Genotype']} })
    genomic_background: Optional[str] = Field(default=None, description="""The line relative to which the variations are expressed: the background strain of a constructed line, such as Col-0 for an Arabidopsis T-DNA insertion line, or the reference line variants were called against for a resequenced accession, such as Nisqually-1 for Populus trichocarpa.""", json_schema_extra = { "linkml_meta": {'aliases': ['background strain', 'reference line'], 'domain_of': ['Genotype']} })
    reference_publications: Optional[list[str]] = Field(default=None, description="""A publication, genome report or database record describing this line, taxon or genotype, as a DOI, PMID or URL, following the MIxS ref_biomaterial pattern.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:ref_biomaterial', 'MIXS:0000025'],
         'domain_of': ['Strain', 'Genotype']} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class Variant(Measurable, Identified, Thing):
    """
    One sequence variant as a VCF data line describes it: a chromosome, a 1-based position, a reference allele and one alternate allele, relative to a named reference assembly. A multi-allelic VCF line decomposes into one Variant record per alternate allele.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Only the site columns of VCF are modeled: CHROM, POS, ID, REF '
                      "and ALT. QUAL, FILTER and INFO describe one call set's evidence "
                      'about the site and go in Measurement rows whose '
                      'feature_of_interest is the Variant: QUAL as a site-quality row, '
                      'FILTER as a coded_value row, and each INFO field as its own '
                      'row. One site can carry rows from many call sets. The id plays '
                      "VCF's ID column: a dbSNP or EVA rs id when one exists, a minted "
                      'id otherwise.',
                      'chromosome and reference_assembly are free text, not references '
                      "to the feature model's Contig and ContigCollection records.",
                      'Variant rows are for sites referenced individually: queried '
                      'loci, characterized mutations, sites carrying Measurement '
                      'evidence. A bulk call set, such as hundreds of resequenced '
                      'accessions by millions of sites, stays in its VCF or other data '
                      "file, pointed at by the describing Genotype's "
                      'reference_publications (a dataset class can take that role once '
                      'one lands); sites are promoted to rows when something needs to '
                      'query them in place.',
                      'A Variant states only what a VCF data line can: one alternate '
                      'allele at one position of one assembly. Variation that does not '
                      'reduce to that, such as the presence or absence of a promoter '
                      'or the accumulated changes of an adaptive laboratory evolution '
                      'line, reaches only as far as VCF symbolic alleles; a '
                      'higher-level allele class is deferred until such data lands.'],
         'exact_mappings': ['SO:0001060', 'biolink:SequenceVariant'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/biological_identity',
         'mixins': ['Identified', 'Measurable'],
         'slot_usage': {'name': {'description': 'A human-readable label for the '
                                                'variant, such as Chr14:6906754 G>A.',
                                 'name': 'name'}},
         'structured_aliases': [{'literal_form': 'sequence variant',
                                 'predicate': 'EXACT_SYNONYM'},
                                {'description': 'A single-nucleotide variant; this '
                                                'class also takes indels and any other '
                                                'REF-to-ALT change a VCF line can '
                                                'state.',
                                 'literal_form': 'SNP',
                                 'predicate': 'NARROW_SYNONYM'},
                                {'description': 'One Variant is the site-column half '
                                                'of one decomposed VCF data line, '
                                                'without the per-call-set QUAL, '
                                                'FILTER, INFO and GT parts.',
                                 'literal_form': 'VCF record',
                                 'predicate': 'RELATED_SYNONYM'}]})

    name: Optional[str] = Field(default=None, description="""A human-readable label for the variant, such as Chr14:6906754 G>A.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:description'} })
    chromosome: Optional[str] = Field(default=None, description="""The chromosome, scaffold or contig the variant is on, as the reference assembly names it: the VCF CHROM field.""", json_schema_extra = { "linkml_meta": {'aliases': ['CHROM', 'contig name'],
         'domain_of': ['Variant'],
         'examples': [{'value': 'Chr14'}]} })
    position: Optional[int] = Field(default=None, description="""The 1-based position of the first base of reference_allele on the chromosome: the VCF POS field.""", json_schema_extra = { "linkml_meta": {'aliases': ['POS'],
         'domain_of': ['Variant'],
         'examples': [{'value': '6906754'}]} })
    reference_allele: Optional[str] = Field(default=None, description="""The allele the reference assembly carries at the position: the VCF REF field.""", json_schema_extra = { "linkml_meta": {'aliases': ['REF'], 'domain_of': ['Variant'], 'examples': [{'value': 'G'}]} })
    alternate_allele: Optional[str] = Field(default=None, description="""The one alternate allele this record describes: the VCF ALT field, after decomposing any multi-allelic line into one record per alternate.""", json_schema_extra = { "linkml_meta": {'aliases': ['ALT'], 'domain_of': ['Variant'], 'examples': [{'value': 'A'}]} })
    reference_assembly: Optional[str] = Field(default=None, description="""The genome assembly the chromosome name and position refer to, as an accession or release name: what the VCF header's ##reference line names. The assembled line itself is a Strain, reached through the genotype's genomic_background.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Variant'],
         'examples': [{'value': 'GCA_000002775.3'}, {'value': 'Ptrichocarpa_v4_1'}]} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class TaxonName(Thing):
    """
    One name of an NCBITaxon record with its name class, as one row of NCBI's names.dmp: Populus trichocarpa has a scientific name, a synonym, a common name, a genbank common name and two authority names.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['An association row with no id, like GenotypeVariantAssociation: '
                      'one row per (taxon, name, name_class) triple, the same key '
                      'names.dmp uses (#138).',
                      'NCBITaxon keeps name, the scientific name, and common_names for '
                      "the taxon's own row. TaxonName holds every name class, so "
                      'synonyms and authorities load without a slot for each class.'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/biological_identity',
         'slot_usage': {'name': {'description': 'The name as written in the name_txt '
                                                'field of names.dmp.',
                                 'name': 'name',
                                 'required': True}}})

    taxon: str = Field(default=..., description="""The NCBITaxon record this name belongs to.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TaxonName']} })
    name: str = Field(default=..., description="""The name as written in the name_txt field of names.dmp.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    unique_name: Optional[str] = Field(default=None, description="""The unique name variant from names.dmp, which NCBI fills only when the name is not unique, such as Bacillus <firmicutes> for the bacterial genus.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TaxonName']} })
    name_class: TaxonNameClassEnum = Field(default=..., description="""The kind of name, from the name class field of names.dmp.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TaxonName']} })


class GenotypeVariantAssociation(Thing):
    """
    The association between a Genotype and one Variant: the genotype carries the variant's alternate allele with the stated zygosity, which is what one VCF GT call records. A genotype's set of GenotypeVariantAssociation rows is its variation complement.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'aliases': ['variant call', 'allele association', 'GT'],
         'comments': ['An association row with no id, like Measurement: one row per '
                      "(genotype, variant) pair. zygosity carries VCF's GT field; with "
                      'biallelic Variant records, 0/1 is heterozygous and 1/1 '
                      'homozygous. An explicit reference call (GT 0/0) gets no row.',
                      'Rows scale as genotypes times sites, so the same tiering as '
                      'Variant applies: a genome-wide GT matrix stays in its call-set '
                      'file, and GenotypeVariantAssociation rows record the calls that '
                      'are referenced individually.'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/biological_identity'})

    genotype: str = Field(default=..., description="""The Genotype this call belongs to.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GenotypeVariantAssociation']} })
    variant: str = Field(default=..., description="""The Variant being called.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GenotypeVariantAssociation']} })
    zygosity: Optional[ZygosityEnum] = Field(default=None, description="""How many copies of the alternate allele the genotype carries, as VCF GT states it, reduced to a term for biallelic records.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['GENO:0000608'],
         'domain_of': ['GenotypeVariantAssociation']} })


class PhysicalFeature(Measurable, Identified, Thing):
    """
    An identifiable place or environmental feature where a property may be observed or measured, or which organizes smaller physical features. A plot, point, stream reach, tower, or modeled location can be a physical feature. A sample, sensor, or organism at a place has its own identity.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'aliases': ['location', 'environmental feature'],
         'any_of': [{'slot_conditions': {'latitude': {'name': 'latitude',
                                                      'required': True}}},
                    {'slot_conditions': {'longitude': {'name': 'longitude',
                                                       'required': True}}},
                    {'slot_conditions': {'alt_coordinate_x': {'name': 'alt_coordinate_x',
                                                              'required': True}}},
                    {'slot_conditions': {'alt_coordinate_y': {'name': 'alt_coordinate_y',
                                                              'required': True}}},
                    {'slot_conditions': {'alt_coordinate_reference_system': {'name': 'alt_coordinate_reference_system',
                                                                             'required': True}}},
                    {'slot_conditions': {'alt_coordinate_unit': {'name': 'alt_coordinate_unit',
                                                                 'required': True}}}],
         'comments': ['Every physical feature requires either latitude and longitude '
                      'in WGS84 or alternate x and y with their reference system and '
                      'unit, but not both sets. For a point they locate the feature; '
                      'for a curve or surface they give a representative point. '
                      'location_coordinates alone does not satisfy this requirement.',
                      'Physical features can be linked into hierarchical relationships '
                      'using parent_physical_feature to reference a higher-level '
                      'physical feature.',
                      'Data source location IDs may be scoped differently. Ingest '
                      'constructs a URI or CURIE for id, retains the source value in '
                      'source_location_id, and resolves parent_location_id to the '
                      "parent's BRIDGE identifier.",
                      'If data source physical feature does not have name, it is '
                      'recommended to reuse the source_location_id.',
                      'LinkML checks that vertical_position_bottom and '
                      'vertical_position_top are supplied together and are not '
                      'combined with vertical_position, but does not enforce their '
                      'numeric order. Any numeric vertical position, including zero, '
                      'requires vertical_position_reference.',
                      'The ESS-DIVE Location Reporting Format linked is version 2.',
                      "BASIN-3D's related feature classes and fields are currently "
                      'defined in Python, not as published LinkML elements with term '
                      'URIs. The upstream repository is based on Open Geospatial '
                      "Consortium's Observation and Measurement v2.0 (OGC 10-004r3; "
                      'ISO 19156:2011) and is a conceptual reference for this class. '
                      "This PhysicalFeatures class has close_mappings to BASIN-3D's "
                      'Feature > SamplingFeature > SpatialSamplingFeature > '
                      'MonitoringFeature class with feature_type and feature_shape '
                      'attributes.'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/physical_features',
         'mixins': ['Identified', 'Measurable'],
         'narrow_mappings': ['sio:SIO_000019', 'bfo:BFO_0000029'],
         'none_of': [{'slot_conditions': {'alt_coordinate_x': {'name': 'alt_coordinate_x',
                                                               'required': True},
                                          'latitude': {'name': 'latitude',
                                                       'required': True}}},
                     {'slot_conditions': {'vertical_position': {'name': 'vertical_position',
                                                                'required': True},
                                          'vertical_position_bottom': {'name': 'vertical_position_bottom',
                                                                       'required': True}}},
                     {'slot_conditions': {'vertical_position': {'name': 'vertical_position',
                                                                'required': True},
                                          'vertical_position_top': {'name': 'vertical_position_top',
                                                                    'required': True}}}],
         'rules': [{'description': 'Latitude and longitude must be supplied together.',
                    'postconditions': {'slot_conditions': {'longitude': {'name': 'longitude',
                                                                         'required': True}}},
                    'preconditions': {'slot_conditions': {'latitude': {'name': 'latitude',
                                                                       'required': True}}}},
                   {'description': 'Longitude and latitude must be supplied together.',
                    'postconditions': {'slot_conditions': {'latitude': {'name': 'latitude',
                                                                        'required': True}}},
                    'preconditions': {'slot_conditions': {'longitude': {'name': 'longitude',
                                                                        'required': True}}}},
                   {'description': 'Alternate coordinates must be supplied as a '
                                   'complete group.',
                    'postconditions': {'slot_conditions': {'alt_coordinate_reference_system': {'name': 'alt_coordinate_reference_system',
                                                                                               'required': True},
                                                           'alt_coordinate_unit': {'name': 'alt_coordinate_unit',
                                                                                   'required': True},
                                                           'alt_coordinate_x': {'name': 'alt_coordinate_x',
                                                                                'required': True},
                                                           'alt_coordinate_y': {'name': 'alt_coordinate_y',
                                                                                'required': True}}},
                    'preconditions': {'any_of': [{'slot_conditions': {'alt_coordinate_x': {'name': 'alt_coordinate_x',
                                                                                           'required': True}}},
                                                 {'slot_conditions': {'alt_coordinate_y': {'name': 'alt_coordinate_y',
                                                                                           'required': True}}},
                                                 {'slot_conditions': {'alt_coordinate_reference_system': {'name': 'alt_coordinate_reference_system',
                                                                                                          'required': True}}},
                                                 {'slot_conditions': {'alt_coordinate_unit': {'name': 'alt_coordinate_unit',
                                                                                              'required': True}}}]}},
                   {'description': 'Elevation requires its datum.',
                    'postconditions': {'slot_conditions': {'elevation_datum': {'name': 'elevation_datum',
                                                                               'required': True}}},
                    'preconditions': {'slot_conditions': {'elevation': {'name': 'elevation',
                                                                        'required': True}}}},
                   {'description': 'Numeric vertical positions require a reference.',
                    'postconditions': {'slot_conditions': {'vertical_position_reference': {'name': 'vertical_position_reference',
                                                                                           'required': True}}},
                    'preconditions': {'any_of': [{'slot_conditions': {'vertical_position': {'name': 'vertical_position',
                                                                                            'required': True}}},
                                                 {'slot_conditions': {'vertical_position_bottom': {'name': 'vertical_position_bottom',
                                                                                                   'required': True}}},
                                                 {'slot_conditions': {'vertical_position_top': {'name': 'vertical_position_top',
                                                                                                'required': True}}}]}},
                   {'description': 'A vertical interval bottom requires a top.',
                    'postconditions': {'slot_conditions': {'vertical_position_top': {'name': 'vertical_position_top',
                                                                                     'required': True}}},
                    'preconditions': {'slot_conditions': {'vertical_position_bottom': {'name': 'vertical_position_bottom',
                                                                                       'required': True}}}},
                   {'description': 'A vertical interval top requires a bottom.',
                    'postconditions': {'slot_conditions': {'vertical_position_bottom': {'name': 'vertical_position_bottom',
                                                                                        'required': True}}},
                    'preconditions': {'slot_conditions': {'vertical_position_top': {'name': 'vertical_position_top',
                                                                                    'required': True}}}},
                   {'description': 'Location coordinates require a feature shape.',
                    'postconditions': {'slot_conditions': {'physical_feature_shape': {'name': 'physical_feature_shape',
                                                                                      'required': True}}},
                    'preconditions': {'slot_conditions': {'location_coordinates': {'name': 'location_coordinates',
                                                                                   'required': True}}}}],
         'see_also': ['https://github.com/ess-dive-workspace/essdive-location-metadata/blob/main/term_guide.md',
                      'https://github.com/BASIN-3D/basin3d'],
         'slot_usage': {'description': {'close_mappings': ['essdive_location:location_description'],
                                        'name': 'description',
                                        'required': True},
                        'id': {'close_mappings': ['essdive_location:location_id'],
                               'name': 'id'},
                        'name': {'close_mappings': ['essdive_location:location_name'],
                                 'name': 'name',
                                 'required': True}}})

    name: str = Field(default=..., description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'close_mappings': ['essdive_location:location_name'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    description: str = Field(default=..., description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:location_description'],
         'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:description'} })
    source_location_id: Optional[str] = Field(default=None, description="""Identifier for this location as supplied by the source.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:location_id'],
         'domain_of': ['PhysicalFeature']} })
    physical_feature_type: Optional[str] = Field(default=None, description="""The kind of feature, such as plot, site, point, transect, or stream reach. This describes the feature independently of its geometric shape.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhysicalFeature']} })
    physical_feature_shape: Optional[FeatureShapeEnum] = Field(default=None, description="""Geometric form that best represents the feature.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:location_shape'],
         'domain_of': ['PhysicalFeature'],
         'recommended': True} })
    parent_physical_feature: Optional[str] = Field(default=None, description="""A physical feature at the organizational level above this one, such as the plot containing a point or a larger plot containing a smaller plot.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:parent_location_id'],
         'domain_of': ['PhysicalFeature']} })
    latitude: Optional[float] = Field(default=None, description="""WGS84 latitude in decimal degrees, actual or representative.""", ge=-90, le=90, json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:latitude'],
         'domain_of': ['PhysicalFeature'],
         'recommended': True} })
    longitude: Optional[float] = Field(default=None, description="""WGS84 longitude in decimal degrees, actual or representative.""", ge=-180, le=180, json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:longitude'],
         'domain_of': ['PhysicalFeature'],
         'recommended': True} })
    alt_coordinate_x: Optional[float] = Field(default=None, description="""X coordinate in the alternate reference system.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:alt_coordinate_x'],
         'domain_of': ['PhysicalFeature']} })
    alt_coordinate_y: Optional[float] = Field(default=None, description="""Y coordinate in the alternate reference system.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:alt_coordinate_y'],
         'domain_of': ['PhysicalFeature']} })
    alt_coordinate_reference_system: Optional[str] = Field(default=None, description="""Reference system for alternate coordinates, as an EPSG URL, WKT, or local.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:alt_coordinate_reference_system'],
         'domain_of': ['PhysicalFeature']} })
    alt_coordinate_unit: Optional[AltCoordinateUnitEnum] = Field(default=None, description="""Unit for alternate coordinates.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:alt_coordinate_unit'],
         'domain_of': ['PhysicalFeature']} })
    location_confidence: Optional[LocationConfidenceEnum] = Field(default=None, description="""Confidence in the reported representative coordinates.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:location_confidence'],
         'domain_of': ['PhysicalFeature']} })
    location_coordinates: Optional[str] = Field(default=None, description="""Source-provided text containing a 2D GeoJSON coordinate array for a point, curve, or surface, in the same reference system and unit as its representative position.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:location_coordinates'],
         'domain_of': ['PhysicalFeature']} })
    location_accuracy: Optional[str] = Field(default=None, description="""Source-reported positional accuracy, including its unit.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:location_accuracy'],
         'domain_of': ['PhysicalFeature']} })
    elevation: Optional[float] = Field(default=None, description="""Ground-surface elevation in meters relative to elevation_datum.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:elevation'],
         'domain_of': ['PhysicalFeature']} })
    elevation_datum: Optional[ElevationDatumEnum] = Field(default=None, description="""Vertical datum used for elevation.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:elevation_datum'],
         'domain_of': ['PhysicalFeature']} })
    vertical_position: Optional[float] = Field(default=None, description="""Position in meters relative to vertical_position_reference. Negative values are below the reference, positive values are above it, and zero is at the reference.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:vertical_position'],
         'domain_of': ['PhysicalFeature']} })
    vertical_position_bottom: Optional[float] = Field(default=None, description="""Bottom endpoint of a vertical interval in meters relative to vertical_position_reference. Negative values are below the reference, positive values are above it, and zero is at the reference.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:vertical_position_interval'],
         'domain_of': ['PhysicalFeature']} })
    vertical_position_top: Optional[float] = Field(default=None, description="""Top endpoint of a vertical interval in meters relative to vertical_position_reference. Negative values are below the reference, positive values are above it, and zero is at the reference.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:vertical_position_interval'],
         'domain_of': ['PhysicalFeature']} })
    vertical_position_reference: Optional[VerticalPositionReferenceEnum] = Field(default=None, description="""Reference for vertical_position, vertical_position_bottom, and vertical_position_top. Required when any of these numeric positions is supplied, including zero. Negative position values are below this reference and positive values are above it.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:vertical_position_reference'],
         'domain_of': ['PhysicalFeature']} })
    location_alias: Optional[str] = Field(default=None, description="""Another name used for the feature.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:location_alias'],
         'domain_of': ['PhysicalFeature']} })
    coordinate_measurement_method: Optional[str] = Field(default=None, description="""Instrument or method used to determine the coordinates.""", json_schema_extra = { "linkml_meta": {'aliases': ['measurement_method'],
         'close_mappings': ['essdive_location:measurement_method'],
         'domain_of': ['PhysicalFeature']} })
    location_information_source: Optional[str] = Field(default=None, description="""Source of location information that was not directly measured.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:location_information_source'],
         'domain_of': ['PhysicalFeature']} })
    location_supplemental_file_name: Optional[str] = Field(default=None, description="""Source-provided names of files with additional location context, with multiple names separated by a semicolon and space.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:location_supplemental_file_name'],
         'domain_of': ['PhysicalFeature']} })
    additional_details: Optional[str] = Field(default=None, description="""Additional context about the physical feature.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive_location:notes'], 'domain_of': ['PhysicalFeature']} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['essdive_location:location_id'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })

    @field_validator('location_coordinates')
    def pattern_location_coordinates(cls, v):
        pattern=re.compile(r"^[ \t\r\n]*(?:\[[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*,[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*\]|\[[ \t\r\n]*\[[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*,[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*\](?:[ \t\r\n]*,[ \t\r\n]*\[[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*,[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*\])*[ \t\r\n]*\]|\[[ \t\r\n]*\[[ \t\r\n]*\[[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*,[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*\](?:[ \t\r\n]*,[ \t\r\n]*\[[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*,[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*\])*[ \t\r\n]*\](?:[ \t\r\n]*,[ \t\r\n]*\[[ \t\r\n]*\[[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*,[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*\](?:[ \t\r\n]*,[ \t\r\n]*\[[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*,[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*\])*[ \t\r\n]*\])*[ \t\r\n]*\])[ \t\r\n]*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid location_coordinates format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid location_coordinates format: {v}"
            raise ValueError(err_msg)
        return v


class Attribute(ConfiguredBaseModel):
    """
    One named value attached to a record by a consuming model.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'bridge_central_schema:Attribute',
         'close_mappings': ['schema:PropertyValue'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/attributes',
         'notes': ['GFF column 9 is a minimal use case, alongside tabular annotations '
                   'and metadata. This module has no dependency on GFF, '
                   'SequenceFeature, Contig, or a genomic coordinate system.',
                   'A key is not an identifier; repeated keys can remain separate '
                   'entries in an ordered list. Consuming models choose attachment and '
                   'cardinality. Keys are source names, not a controlled vocabulary.',
                   'Each value of a multivalued source attribute is its own Attribute '
                   'entry, with the same key, in source order; one entry never holds a '
                   'joined list.',
                   'attribute_cv_id and numeric_value follow the NMDC AttributeValue '
                   'pattern that BERtron and the KBase CDM use (an optional attribute '
                   'CURIE plus the raw string, with a typed value), which this pair '
                   "can be projected onto later. key and value keep the source's text.",
                   'feature_of_interest says which record an Attribute describes. It '
                   'is optional, so an Attribute listed inside another record does not '
                   "repeat that record's id. A free-standing Attribute row, such as a "
                   'row of the Attribute table loaded on its own, must fill '
                   'feature_of_interest, or nothing says which record the row '
                   'describes.',
                   'This module imports core only for the feature_of_interest and '
                   'numeric_value slots, so it still has no dependency on the '
                   'Measurement module.',
                   'A key should not be the name of a slot on the class of the record '
                   'that feature_of_interest names. When that class has a slot for the '
                   'fact, the value goes in the slot, not in an Attribute.'],
         'related_mappings': ['nmdc:AttributeValue'],
         'slot_usage': {'key': {'name': 'key', 'required': True},
                        'numeric_value': {'description': 'value read as a number, only '
                                                         'for keys known to be '
                                                         'numeric. value keeps the '
                                                         'source text, so 3.4e-28 and '
                                                         '3.40E-28 stay '
                                                         'distinguishable.',
                                          'exact_mappings': ['kb_cdm:numeric_value'],
                                          'name': 'numeric_value'},
                        'value': {'name': 'value', 'required': True}},
         'title': 'Attribute'})

    feature_of_interest: Optional[str] = Field(default=None, description="""A reference to the thing a record describes. For an Attribute, it is the record that the key and value are about. For a Measurement, it is the target whose property was measured: a sample, an organism, a site or plot, a stream. Only a reference: classes for samples belong to the Samples, Projects, and Processes Modelling Squad, and classes for sites, plots and other landscape features to the Landscape/Physical Features module proposed in the 2026-10-07 BRIDGE DM notes.""", json_schema_extra = { "linkml_meta": {'comments': ['Defined here rather than in measurements.yaml so that Attribute '
                      'and Measurement share one definition, and attributes.yaml needs '
                      'only core, not the Measurement module.',
                      'sosa:hasFeatureOfInterest links an observation, actuation or '
                      'sampling to the thing it is about. That fits Measurement '
                      "exactly, which is the slot's first use. It fits Attribute only "
                      'loosely, because an Attribute is not an observation.',
                      'The range stays uriorcurie until '
                      'https://github.com/doe-bridge/bridge-central-schema/issues/71 '
                      'decides it.'],
         'domain_of': ['Measurement', 'Attribute'],
         'exact_mappings': ['sosa:hasFeatureOfInterest']} })
    key: str = Field(default=..., title="Key", description="""Source-reported attribute name, unnormalized.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Attribute'],
         'examples': [{'description': 'A GFF3 attribute tag, from a Pfam hit in the '
                                      'NMDC annotation file '
                                      'nmdc_wfmgan-11-5xxrm214.2_pfam.gff '
                                      '(tests/data/valid/Attribute-001.yaml).',
                       'value': 'Name'},
                      {'description': 'A metadata key, here a MIxS slot name, from '
                                      'NMDC biosample nmdc:bsm-11-03dy0348 '
                                      '(tests/data/container/valid/Database-attribute-sample-sheet.yaml).',
                       'value': 'samp_store_temp'}],
         'related_mappings': ['schema:name']} })
    value: str = Field(default=..., title="Value", description="""The source's text for one value, as a string: not typed or normalized, with any escaping the source format defines decoded.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['schema:value'],
         'comments': ['GFF3 writes a comma inside an attribute value as %2C. value '
                      'stores the comma.'],
         'domain_of': ['Attribute']} })
    attribute_cv_id: Optional[str] = Field(default=None, title="Attribute CV ID", description="""A CURIE for what the key means, from an ontology or controlled vocabulary.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['schema:propertyID'],
         'comments': ['key keeps the source spelling, so keys spelled differently can '
                      'share one attribute_cv_id.'],
         'domain_of': ['Attribute'],
         'exact_mappings': ['kb_cdm:attribute_cv_id'],
         'examples': [{'description': 'E-value. NMDC annotation '
                                      'nmdc:wfmgan-11-5xxrm214.2 spells this key '
                                      'e-value on Pfam hits '
                                      '(tests/data/valid/Attribute-002.yaml) and '
                                      'evalue on KO and EC hits '
                                      '(tests/data/container/valid/Database-nmdc-three-contigs-15-features.yaml). '
                                      'Both take this CURIE.',
                       'value': 'EDAM:data_1667'}]} })
    numeric_value: Optional[float] = Field(default=None, title="Numeric value", description="""value read as a number, only for keys known to be numeric. value keeps the source text, so 3.4e-28 and 3.40E-28 stay distinguishable.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:has_numeric_value', 'OBI:0001937'],
         'comments': ['Defined here rather than in measurements.yaml or '
                      'attributes.yaml so that Attribute and Measurement share one '
                      'definition. Before this, each module defined its own '
                      'numeric_value with the same URI.'],
         'domain_of': ['Measurement', 'Attribute'],
         'exact_mappings': ['kb_cdm:numeric_value']} })


class PhenotypicMeasurement(Measurement):
    """
    A measurement of an observable characteristic of an organism: a plant's shoot area, an isolate's growth temperature range. The trait is one pre-composed term (trait_term) or an entity plus characteristic pair (trait_entity_term + trait_characteristic_term); at least one of trait_term or trait_entity_term is required. The value, method, time, target and provenance slots are inherited from Measurement.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'any_of': [{'slot_conditions': {'trait_term': {'name': 'trait_term',
                                                        'required': True}}},
                    {'slot_conditions': {'trait_entity_term': {'name': 'trait_entity_term',
                                                               'required': True}}}],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/phenotypic_measurements',
         'related_mappings': ['ppeo:observed_variable'],
         'slot_usage': {'coded_value': {'examples': [{'description': 'increased '
                                                                     'diameter, a PATO '
                                                                     'value term, for '
                                                                     'a phenotype '
                                                                     'scored only as '
                                                                     'wider than the '
                                                                     'reference line, '
                                                                     'with '
                                                                     'PATO:0001334 '
                                                                     '(diameter) in '
                                                                     'trait_characteristic_term',
                                                      'value': 'PATO:0001714'},
                                                     {'description': 'abnormal, a PATO '
                                                                     'value term, for '
                                                                     'a phenotype '
                                                                     'scored only as '
                                                                     'deviating from '
                                                                     'the reference '
                                                                     'line, with no '
                                                                     'direction',
                                                      'value': 'PATO:0000460'}],
                                        'name': 'coded_value'}}})

    trait_term: Optional[str] = Field(default=None, description="""The trait measured, as one pre-composed ontology term: TO or OBA for plants, METPO or OBA for microbes. Prefer this form whenever a single term exists.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['ppeo:trait'],
         'comments': ['MIAPPE: trait accession number.'],
         'domain_of': ['PhenotypicMeasurement'],
         'examples': [{'description': 'plant height; the post-composed equivalent is '
                                      'PO:0000003 (whole plant) + PATO:0000119 '
                                      '(height)',
                       'value': 'TO:0000207'},
                      {'description': 'shoot dry weight', 'value': 'TO:0000552'},
                      {'description': 'leaf length', 'value': 'TO:0000135'},
                      {'description': 'temperature range, for a microbial growth '
                                      'temperature range as GOLD reports it',
                       'value': 'METPO:1000306'}]} })
    trait_entity_term: Optional[str] = Field(default=None, description="""The entity the trait is measured on, when the source reports it separately from the characteristic: a plant part, the whole plant, a group of plants. Plant Ontology for plants.""", json_schema_extra = { "linkml_meta": {'comments': ['MIAPPE: trait entity accession number.'],
         'domain_of': ['PhenotypicMeasurement'],
         'examples': [{'description': 'shoot system; with PATO:0001323 (area) it '
                                      'states shoot area, which has no pre-composed TO '
                                      'term',
                       'value': 'PO:0009006'},
                      {'description': 'leaf; with PATO:0000122 (length) it states leaf '
                                      'length',
                       'value': 'PO:0025034'},
                      {'description': 'cell; with PATO:0000052 (shape) it states cell '
                                      'shape',
                       'value': 'CL:0000000'}]} })
    trait_characteristic_term: Optional[str] = Field(default=None, description="""The characteristic measured, when the source reports it separately: size, area, concentration. A neutral PATO attribute term, naming the quality with no direction or assessment. A PATO value term (PATO marks these with its value_slim subset, such as increased diameter or abnormal) states what was found and goes in coded_value.""", json_schema_extra = { "linkml_meta": {'comments': ['MIAPPE: trait characteristic accession number.'],
         'domain_of': ['PhenotypicMeasurement'],
         'examples': [{'description': 'area', 'value': 'PATO:0001323'},
                      {'description': 'length', 'value': 'PATO:0000122'},
                      {'description': 'shape', 'value': 'PATO:0000052'},
                      {'description': 'diameter, for a phenotype scored only as wider '
                                      'than the reference line, with PATO:0001714 '
                                      '(increased diameter) in coded_value',
                       'value': 'PATO:0001334'}]} })
    measurement_id: Optional[str] = Field(default=None, description="""An identifier for this measurement, when the source has one or BRIDGE mints one on ingest. Optional, because many sources (ESS-DIVE among them) do not identify individual measurements.""", json_schema_extra = { "linkml_meta": {'comments': ["Not named id: the central schema's id slot is an identifier, "
                      'which LinkML makes required, and most measurements have no '
                      'identifier.'],
         'domain_of': ['Measurement']} })
    observed_property: Optional[str] = Field(default=None, description="""The property that was measured, as a BRIDGE property identifier (bridge_property:).""", json_schema_extra = { "linkml_meta": {'aliases': ['measurement_type', 'variable'],
         'comments': ['Each bridge_property: term has an ID, a label and a definition '
                      'in terms/bridge_property.tsv, and mappings to BERVO, MIxS and '
                      'other vocabularies in mappings/observed_property.sssom.tsv. New '
                      "terms are added by pull request. A term's ID does not change "
                      'once merged; its label and definition can be edited.'],
         'domain_of': ['Measurement'],
         'exact_mappings': ['sosa:observedProperty'],
         'recommended': True} })
    property_label: Optional[str] = Field(default=None, description="""The name of the measured property as free text, for values whose property has no BRIDGE identifier yet. Use observed_property instead whenever an identifier exists.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:has_attribute_label', 'MIXS:0000752'],
         'domain_of': ['Measurement']} })
    feature_of_interest: Optional[str] = Field(default=None, description="""A reference to the thing a record describes. For an Attribute, it is the record that the key and value are about. For a Measurement, it is the target whose property was measured: a sample, an organism, a site or plot, a stream. Only a reference: classes for samples belong to the Samples, Projects, and Processes Modelling Squad, and classes for sites, plots and other landscape features to the Landscape/Physical Features module proposed in the 2026-10-07 BRIDGE DM notes.""", json_schema_extra = { "linkml_meta": {'comments': ['Defined here rather than in measurements.yaml so that Attribute '
                      'and Measurement share one definition, and attributes.yaml needs '
                      'only core, not the Measurement module.',
                      'sosa:hasFeatureOfInterest links an observation, actuation or '
                      'sampling to the thing it is about. That fits Measurement '
                      "exactly, which is the slot's first use. It fits Attribute only "
                      'loosely, because an Attribute is not an observation.',
                      'The range stays uriorcurie until '
                      'https://github.com/doe-bridge/bridge-central-schema/issues/71 '
                      'decides it.'],
         'domain_of': ['Measurement', 'Attribute'],
         'exact_mappings': ['sosa:hasFeatureOfInterest']} })
    raw_value: Optional[str] = Field(default=None, description="""The value exactly as it appeared at the source, including its unit text, ranges, qualifiers and any non-ASCII characters. Never edited. The other value slots are parsed from it.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:has_raw_value'],
         'domain_of': ['Measurement'],
         'recommended': True} })
    numeric_value: Optional[float] = Field(default=None, title="Numeric value", description="""A single number parsed from the source's text: raw_value on a Measurement, value on an Attribute.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:has_numeric_value', 'OBI:0001937'],
         'comments': ['Defined here rather than in measurements.yaml or '
                      'attributes.yaml so that Attribute and Measurement share one '
                      'definition. Before this, each module defined its own '
                      'numeric_value with the same URI.'],
         'domain_of': ['Measurement', 'Attribute']} })
    minimum_numeric_value: Optional[float] = Field(default=None, description="""The lower end of a range, or the lower bound of a one-sided value.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:has_minimum_numeric_value'],
         'domain_of': ['Measurement']} })
    maximum_numeric_value: Optional[float] = Field(default=None, description="""The upper end of a range, or the upper bound of a one-sided value.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:has_maximum_numeric_value'],
         'domain_of': ['Measurement']} })
    unit: Optional[str] = Field(default=None, description="""The unit as a UCUM code, written in printable ASCII (for example um, not µm). Leave empty for values without a unit, such as pH. The source's own spelling stays in raw_value. UCUM is a grammar rather than a fixed list, so most units can be written even when no common code exists, and annotations in braces cover counted things ({cells}/g). When a unit cannot be written in UCUM, leave unit empty and keep the source's unit in raw_value. Many units from QUDT (used by ESS-DIVE) carry a UCUM code (qudt:ucumCode) that can go here.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:has_unit'],
         'domain_of': ['Measurement', 'TreatmentGroupFactorValueAssociation']} })
    unit_basis: Optional[str] = Field(default=None, description="""What the unit is expressed relative to, when the unit alone does not say, such as dry weight. Some bases fit UCUM annotations (mg{C}/L); this slot is for those that do not. Free text until examples settle a vocabulary.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    coded_value: Optional[str] = Field(default=None, description="""A categorical value as a code from an ontology or controlled vocabulary, parsed from raw_value the way numeric_value is parsed for a number, such as METPO:1000615 (mesophilic). The source wording stays in raw_value.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement'],
         'examples': [{'description': 'increased diameter, a PATO value term, for a '
                                      'phenotype scored only as wider than the '
                                      'reference line, with PATO:0001334 (diameter) in '
                                      'trait_characteristic_term',
                       'value': 'PATO:0001714'},
                      {'description': 'abnormal, a PATO value term, for a phenotype '
                                      'scored only as deviating from the reference '
                                      'line, with no direction',
                       'value': 'PATO:0000460'}]} })
    comparator: Optional[ComparatorEnum] = Field(default=None, description="""How the true value relates to numeric_value, for values reported as above or below a number, such as below a detection limit. When the source gives the limit as a number, record it in numeric_value with a comparator; when it gives no number, use missing_value_reason below_detection_limit instead.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    statistic: Optional[StatisticEnum] = Field(default=None, description="""The summary statistic that numeric_value reports, when the source value summarizes several readings or individuals.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    standard_deviation: Optional[float] = Field(default=None, description="""The standard deviation reported with a mean, in the same unit.""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    sample_size: Optional[int] = Field(default=None, description="""How many readings, replicates or individuals a statistic summarizes.""", ge=1, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    value_role: Optional[ValueRoleEnum] = Field(default=None, description="""Whether the value was measured, set as an experimental condition, or assigned by a person interpreting other measurements.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    value_qualifier: Optional[ValueQualifierEnum] = Field(default=None, description="""A qualifier the source attaches to the value, such as an optimum (optimal growth at 10 MPa).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    missing_value_reason: Optional[MissingValueReasonEnum] = Field(default=None, description="""Why no usable value is present. Sources often write these as text (not determined) or as sentinel numbers (-9999); record the source text in raw_value.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    measurement_method: Optional[str] = Field(default=None, description="""How the value was obtained: a protocol name, a method reference, or the source's companion method field (for example an NMDC ph_meth value).""", json_schema_extra = { "linkml_meta": {'close_mappings': ['sosa:usedProcedure'], 'domain_of': ['Measurement']} })
    instrument: Optional[str] = Field(default=None, description="""The instrument or sensor that produced the value.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['sosa:madeBySensor'], 'domain_of': ['Measurement']} })
    observed_time: Optional[str] = Field(default=None, description="""When the property was observed, in ISO 8601 at whatever resolution the source gives: a year (2021), a year and month (2021-06), a date (2021-06-15), or a date-time with a UTC offset (2021-06-15T14:30:00-07:00). A time of day must carry an offset; a date or coarser does not.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['sosa:phenomenonTime'], 'domain_of': ['Measurement']} })
    observed_start_time: Optional[str] = Field(default=None, description="""The start of the period a value covers, for sources that report a start and an end instead of one time. Same format as observed_time.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    observed_end_time: Optional[str] = Field(default=None, description="""The end of the period a value covers. Same format as observed_time.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    source_system: Optional[str] = Field(default=None, description="""The system the value came from. Use the BER lakehouse registry entry (https://github.com/doe-bridge/lakehouse-registry) for the source's schema when it has one, such as ber_registry:schema-jgi-gold; otherwise the system's name, such as BASIN-3D (USGS).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    source_record_id: Optional[str] = Field(default=None, description="""The identifier of the source record the value came from, in the source's own format. The schema does not impose a format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    source_field: Optional[str] = Field(default=None, description="""The source field, column or slot the value came from, named as the source names it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    quality_flag: Optional[str] = Field(default=None, description="""A flag from the source or from BRIDGE curation, such as needs_review for a value that could not be parsed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })

    @field_validator('observed_property')
    def pattern_observed_property(cls, v):
        pattern=re.compile(r"^bridge_property:[a-z0-9_]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid observed_property format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid observed_property format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('unit')
    def pattern_unit(cls, v):
        pattern=re.compile(r"^[!-~]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid unit format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid unit format: {v}"
            raise ValueError(err_msg)
        return v


class Actor(Identified, Thing):
    """
    An actor that bears responsibility for an activity, for the existence of an entity, or for another actor's activity.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'close_mappings': ['prov:Agent'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/credit_metadata',
         'mixins': ['Identified']})

    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class Person(Actor):
    """
    An individual, independent of any study or role they hold on one.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['nmdc:Person', 'basalt_schema:PersonValue'],
         'comments': ['ORCIDs are highly encouraged for unique identification of '
                      'people but are not required.'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/credit_metadata',
         'related_mappings': ['dcm:Contributor'],
         'slot_usage': {'name': {'description': 'The full name of the person.',
                                 'name': 'name'},
                        'orcid': {'close_mappings': ['dcm:contributor_id'],
                                  'name': 'orcid'}},
         'todos': ['pros and cons of one slot for full name vs. separate slots for '
                   'given and family names?',
                   'Currently this inherits id from Actor. Are we minting these IDs? '
                   'Could we use ORCID as primary key or would that be too limiting?']})

    email: Optional[str] = Field(default=None, description="""A contactable email address for the person.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:email', 'basalt_schema:email'],
         'domain_of': ['Person']} })
    orcid: Optional[str] = Field(default=None, description="""The person's ORCID identifier.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['dcm:contributor_id'], 'domain_of': ['Person']} })
    affiliations: Optional[list[str]] = Field(default=None, description="""The affiliations of the person.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:affiliations'],
         'domain_of': ['Person'],
         'exact_mappings': ['dcm:affiliations']} })
    name: Optional[str] = Field(default=None, description="""The full name of the person.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class Organization(Actor):
    """
    A social or legal institution, such as a company or consortium.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['nmdc:Organization'],
         'comments': ['If we populate enough Organizations we could use this in place '
                      'of basalt_schema:InstitutionEnum or '
                      'nmdc:ProcessingInstitutionEnum'],
         'exact_mappings': ['dcm:Organization'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/credit_metadata',
         'slot_usage': {'name': {'close_mappings': ['dcm:organization_name'],
                                 'name': 'name'}},
         'todos': ['Currently this inherits id from Actor. Are we minting these IDs? '
                   'Could we use ror as primary key or would that be too limiting?']})

    organization_id: Optional[str] = Field(default=None, description="""The Research Organization Registry identifier of the organization,  or a Digital Object Identifier representing the organization.  Use a ROR over a DOI if available.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:ror', 'dcm:organization_id'],
         'domain_of': ['Organization']} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:description'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'close_mappings': ['dcm:organization_name'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })

    @field_validator('organization_id')
    def pattern_organization_id(cls, v):
        pattern=re.compile(r"^ror:0[a-hj-km-np-tv-z0-9]{6}[0-9]{2}$|^doi:10\.\d{2,9}/.*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid organization_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid organization_id format: {v}"
            raise ValueError(err_msg)
        return v


class SoftwareAgent(Actor):
    """
    A computer program which acts on behalf of a user or another program.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['prov:SoftwareAgent'],
         'comments': ['Definition from Wikipedia which cites Nwana, H.S. (1996). '
                      '"Software Agents: An Overview".'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/credit_metadata'})

    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class CreditMetadata(Identified):
    """
    Credit (citation) metadata for a creditable resource, such as a ResearchProject or Dataset, adapted from kbase/credit_engine's CreditMetadata class.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ["The 'identifier' field from credit_engine is supplied by the "
                      "Identified mixin's 'id' slot instead of a separate slot here.",
                      "credit_engine's 'Metadata' class "
                      '(credit_metadata_schema_version, credit_metadata_sources, '
                      'saved_by, timestamp) has been flattened into this class rather '
                      "than kept as a nested 'meta' object, per request.",
                      "credit_engine's 'contributors' slot is not reused directly "
                      'here: ContributorRoles joins an Actor to a CreditMetadata '
                      'record instead, each with one or more roles from CreditEnum, '
                      "which replaces credit_engine's Contributor class."],
         'exact_mappings': ['dcm:CreditMetadata'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/credit_metadata',
         'mixins': ['Identified'],
         'slot_usage': {'id': {'close_mappings': ['dcm:identifier'], 'name': 'id'}}})

    comments: Optional[list[str]] = Field(default=None, description="""Freeform text providing extra information about this credit metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CreditMetadata'],
         'exact_mappings': ['dcm:comment'],
         'slot_uri': 'schema:comment',
         'todos': ['are we going to have an "other details" or "notes" slot elsewhere '
                   'in the schema that could be reused?',
                   'the plural name (per CONTRIBUTING.md) now matches the "comments" '
                   'metaslot exactly; find a different name if that causes confusion']} })
    content_urls: Optional[list[str]] = Field(default=None, description="""The URLs of the content of the resource.""", json_schema_extra = { "linkml_meta": {'comments': ['One or more URLs pointing to the actual content of the resource '
                      '— e.g., direct download links to the data files themselves, as '
                      'opposed to a page about the resource.'],
         'domain_of': ['CreditMetadata'],
         'exact_mappings': ['dcm:content_url']} })
    event_dates: Optional[list[EventDate]] = Field(default=None, description="""A list of relevant lifecycle events for the resource. Note that these dates apply only to the resource itself, and not to the creation or update of the credit metadata record for the resource.""", json_schema_extra = { "linkml_meta": {'comments': ['Changed the name from "dates" to be more specific'],
         'domain_of': ['CreditMetadata'],
         'exact_mappings': ['dcm:dates']} })
    resource_descriptions: Optional[list[ResourceDescription]] = Field(default=None, description="""A brief description or abstract for the resource being represented.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CreditMetadata'], 'exact_mappings': ['dcm:descriptions']} })
    funding_references: Optional[list[FundingReference]] = Field(default=None, description="""Funding sources for the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CreditMetadata'],
         'exact_mappings': ['dcm:funding'],
         'slot_uri': 'schema:funding'} })
    language: Optional[str] = Field(default=None, description="""The primary language of the resource or title, using the appropriate IETF BCP-47 notation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CreditMetadata', 'ResourceTitle'],
         'exact_mappings': ['dcm:language'],
         'examples': [{'value': 'ru-Cyrl'}, {'value': 'en'}, {'value': 'fr'}],
         'slot_uri': 'schema:inLanguage'} })
    licenses: Optional[list[License]] = Field(default=None, description="""Usage licenses or rights statements for the resource. For each license, use one of the SPDX license identifiers or provide a link to the license text if no SPDX ID is available. Supply more than one license if different licenses apply to different versions or uses of the resource, or if the resource is available under a choice of licenses.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CreditMetadata'],
         'exact_mappings': ['dcm:licenses'],
         'slot_uri': 'schema:license'} })
    publisher: Optional[str] = Field(default=None, description="""The publisher of the resource. For a dataset, this is the repository where it is stored.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CreditMetadata'],
         'exact_mappings': ['dcm:publisher'],
         'slot_uri': 'schema:provider'} })
    related_identifiers: Optional[list[PermanentID]] = Field(default=None, description="""Other resolvable persistent unique IDs related to the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CreditMetadata'], 'exact_mappings': ['dcm:related_identifiers']} })
    resource_type: ResourceType = Field(default=..., description="""The broad type of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CreditMetadata'],
         'exact_mappings': ['dcm:resource_type'],
         'examples': [{'value': 'dataset'},
                      {'value': 'software'},
                      {'value': 'workflow'}],
         'slot_uri': 'schema:@type'} })
    resource_url: Optional[str] = Field(default=None, description="""The URL of the resource.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['dcm:CreditMetadata.url'],
         'comments': ['e.g., a landing page for a dataset, a repository page'],
         'domain_of': ['CreditMetadata']} })
    titles: list[ResourceTitle] = Field(default=..., description="""One or more titles for the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CreditMetadata'], 'exact_mappings': ['dcm:titles']} })
    version: Optional[str] = Field(default=None, description="""The version of the resource. This must be an absolute version, not a relative version like 'latest'.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CreditMetadata'],
         'exact_mappings': ['dcm:version'],
         'examples': [{'value': '5'}, {'value': '1.2.1'}, {'value': '20220405'}],
         'slot_uri': 'schema:version',
         'todos': ['we will need a version slot elsewhere in the schema eg. when we '
                   'start talking about data processing software- try and reuse this']} })
    credit_metadata_schema_version: str = Field(default=..., description="""The version of the credit metadata schema used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CreditMetadata'],
         'exact_mappings': ['dcm:credit_metadata_schema_version'],
         'examples': [{'value': '1.1.0'}],
         'slot_uri': 'schema:schemaVersion',
         'todos': ['more relevant if we are importing the whole dcm schema. otherwise '
                   'it should really be the version of bridge-central-schema']} })
    credit_metadata_sources: Optional[list[DataSource]] = Field(default=None, description="""Information about where the credit metadata was sourced from.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CreditMetadata'],
         'exact_mappings': ['dcm:credit_metadata_source']} })
    saved_by: str = Field(default=..., description="""PID for the user who added this entry.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CreditMetadata'],
         'exact_mappings': ['dcm:saved_by'],
         'slot_uri': 'schema:sdPublisher'} })
    credit_added_timestamp: int = Field(default=..., description="""Unix timestamp for the addition of this set of credit metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CreditMetadata'],
         'exact_mappings': ['dcm:timestamp'],
         'slot_uri': 'schema:sdDatePublished',
         'todos': ['Changed the slot name to be more specific to credit metadata, '
                   'since I imagine there will be other timestamps on other classes in '
                   'the schema. If htat is the case we could make a generic timestamp '
                   'slot and slot_usage the descriptions to more specifically reflect '
                   'what they are timestamping on eache class.']} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcm:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class DataSource(ConfiguredBaseModel):
    """
    Source of any kind of data.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'any_of': [{'slot_conditions': {'source_name': {'name': 'source_name',
                                                         'required': True}}},
                    {'slot_conditions': {'source_url': {'name': 'source_url',
                                                        'required': True}}}],
         'comments': ['Added to support CreditMetadata.credit_metadata_sources now '
                      "that credit_engine's Metadata class has been flattened into "
                      'CreditMetadata; not one of the classes explicitly stubbed '
                      'above.'],
         'exact_mappings': ['dcm:DataSource'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/credit_metadata'})

    access_timestamp: int = Field(default=..., description="""Unix timestamp for when the data was accessed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataSource'], 'exact_mappings': ['dcm:access_timestamp']} })
    source_data_updated: Optional[datetime ] = Field(default=None, description="""The date when the data source was last updated, if available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataSource'], 'exact_mappings': ['dcm:source_data_updated']} })
    source_name: Optional[str] = Field(default=None, description="""Where the data was retrieved from.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataSource'],
         'exact_mappings': ['dcm:source_name'],
         'examples': [{'value': 'DataCite'}, {'value': 'Crossref'}, {'value': 'IMG'}]} })
    source_url: Optional[str] = Field(default=None, description="""URL from whence data was retrieved.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataSource'], 'exact_mappings': ['dcm:source_url']} })


class ResourceDescription(ConfiguredBaseModel):
    """
    Textual information about the resource being represented.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Added to support CreditMetadata.descriptions; not one of the '
                      'classes explicitly stubbed above.',
                      'Changed the class name to avoid confusion with description '
                      'slot.'],
         'exact_mappings': ['dcm:Description'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/credit_metadata'})

    description_text: str = Field(default=..., description="""The text content of the informational element.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResourceDescription'],
         'exact_mappings': ['dcm:description_text'],
         'examples': [{'value': 'This is the most interesting dataset ever to earn a '
                                'DOI.'}]} })
    description_type: Optional[DescriptionType] = Field(default=None, description="""The type of text being represented.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResourceDescription'],
         'exact_mappings': ['dcm:description_type'],
         'examples': [{'value': 'abstract'},
                      {'value': 'description'},
                      {'value': 'summary'}]} })


class EventDate(ConfiguredBaseModel):
    """
    Represents an event in the lifecycle of a resource and the date it occurred on. See DataCite's documentation on date events for more information: https://support.datacite.org/docs/datacite-metadata-schema-v44-recommended-and-optional-properties#8-date
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'exact_mappings': ['dcm:EventDate'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/credit_metadata'})

    date: str = Field(default=..., description="""The date associated with the event. The date may be in the format YYYY, YYYY-MM, YYYY-MM-DD, or an ISO 8601 date-time (YYYY-MM-DDThh:mm:ssTZD). A date range may be given using the RKMS-ISO8601 notation, e.g. 2020-01-01/2020-06-30. The start of the range may be 'unknown'; the end may be 'unknown' or 'open'.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EventDate'],
         'exact_mappings': ['dcm:date'],
         'examples': [{'value': '2001'},
                      {'value': '2021-05'},
                      {'value': '1998-02-15'},
                      {'value': '2022-05-03T14:21:07Z'},
                      {'value': '2019-04-01/2019-09-30'}],
         'todos': ["rather than all this can't we just give it range datetime"]} })
    event: EventType = Field(default=..., description="""The nature of the resource-related event that occurred on that date.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EventDate'],
         'exact_mappings': ['dcm:event'],
         'examples': [{'value': 'available'}, {'value': 'updated'}]} })
    event_information: Optional[str] = Field(default=None, description="""Free text information about the event or date.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EventDate'],
         'exact_mappings': ['dcm:event_information'],
         'examples': [{'value': 'Embargo period ended.'},
                      {'value': 'Samples collected during the 2019 field season.'}]} })

    @field_validator('date')
    def pattern_date(cls, v):
        pattern=re.compile(r"^(\d{4}(-\d{2}){0,2}(T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:?\d{2})?)?|unknown)(/(\d{4}(-\d{2}){0,2}(T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:?\d{2})?)?|unknown|open))?$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid date format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid date format: {v}"
            raise ValueError(err_msg)
        return v


class FundingReference(Identified):
    """
    A funding source for the creditable resource, including the name of the funder and the grant, award, or contract number.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'any_of': [{'slot_conditions': {'grant_id': {'name': 'grant_id',
                                                      'required': True}}},
                    {'slot_conditions': {'grant_url': {'name': 'grant_url',
                                                       'required': True}}},
                    {'slot_conditions': {'funder': {'name': 'funder',
                                                    'required': True}}}],
         'class_uri': 'schema:MonetaryGrant',
         'close_mappings': ['dcm:FundingReference'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/credit_metadata',
         'mixins': ['Identified'],
         'related_mappings': ['OBI:0001942']})

    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:description'} })
    funder: Optional[str] = Field(default=None, description="""The funder for the grant or award.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FundingReference'],
         'exact_mappings': ['dcm:funder'],
         'slot_uri': 'schema:funder'} })
    grant_id: Optional[str] = Field(default=None, description="""Code for the grant, assigned by the funder.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FundingReference'],
         'exact_mappings': ['dcm:grant_id',
                            'DataCite:attributes.funding_references.award_number',
                            'Crossref:message.award'],
         'examples': [{'value': '1296'}, {'value': 'CBET-0756451'}],
         'narrow_mappings': ['OSTI.ARTICLE:award_doi', 'OSTI.ARTICLE:award_number'],
         'slot_uri': 'schema:identifier'} })
    grant_title: Optional[str] = Field(default=None, description="""Title for the grant.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FundingReference'],
         'exact_mappings': ['dcm:grant_title',
                            'DataCite:attributes.funding_references.award_title'],
         'slot_uri': 'schema:name'} })
    grant_url: Optional[str] = Field(default=None, description="""URL for the grant.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['OSTI.ARTICLE:award_doi'],
         'domain_of': ['FundingReference'],
         'exact_mappings': ['dcm:grant_url',
                            'DataCite:attributes.funding_references.award_url'],
         'examples': [{'value': 'https://genome.jgi.doe.gov/portal/Metanaintenssite/Metanaintenssite.info.html'}],
         'slot_uri': 'schema:url'} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })

    @field_validator('grant_url')
    def pattern_grant_url(cls, v):
        pattern=re.compile(r"^[a-zA-Z0-9._-]+:\S")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid grant_url format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid grant_url format: {v}"
            raise ValueError(err_msg)
        return v


class License(ConfiguredBaseModel):
    """
    License or rights information for the resource. One (or more) of 'license_id', 'license_url', or 'name' is required.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'any_of': [{'slot_conditions': {'license_id': {'name': 'license_id',
                                                        'required': True}}},
                    {'slot_conditions': {'license_url': {'name': 'license_url',
                                                         'required': True}}},
                    {'slot_conditions': {'name': {'name': 'name', 'required': True}}}],
         'exact_mappings': ['dcm:License'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/credit_metadata',
         'slot_usage': {'name': {'close_mappings': ['dcm:License.name'],
                                 'name': 'name'}}})

    license_id: Optional[str] = Field(default=None, description="""String representing the license, from the SPDX license identifiers (https://spdx.org/licenses/).""", json_schema_extra = { "linkml_meta": {'domain_of': ['License'],
         'exact_mappings': ['dcm:License.id'],
         'examples': [{'value': 'CC-BY-NC-ND-4.0'}, {'value': 'Apache-2.0'}]} })
    license_url: Optional[str] = Field(default=None, description="""URL for the license.""", json_schema_extra = { "linkml_meta": {'domain_of': ['License'],
         'exact_mappings': ['dcm:License.url'],
         'examples': [{'value': 'https://jgi.doe.gov/user-programs/pmo-overview/policies/'}]} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'close_mappings': ['dcm:License.name'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })


class PermanentID(Identified):
    """
    Represents a persistent unique identifier for an entity and its relationship to some other entity, e.g. a related dataset, publication, or award referenced from a CreditMetadata record.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Kept as its own class, rather than a bare (multivalued) id '
                      'slot, because it pairs each identifier with a typed, '
                      'directional relationship_type (e.g. is_part_of, '
                      'is_derived_from, has_version) and an optional free-text '
                      'description -- information a scalar id list has no way to '
                      'carry.'],
         'exact_mappings': ['dcm:PermanentID'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/credit_metadata',
         'mixins': ['Identified'],
         'slot_usage': {'description': {'close_mappings': ['dcm:PermanentID.description'],
                                        'name': 'description'},
                        'id': {'close_mappings': ['dcm:PermanentID.id'], 'name': 'id'}},
         'todos': ['would like a less overloaded name for this class. '
                   "IdentifierRelationship or something. It's used by the "
                   'related_identifiers slot']})

    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['dcm:PermanentID.description'],
         'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:description'} })
    relationship_type: Optional[ResourceRelationshipType] = Field(default=None, description="""The relationship between the ID and some other entity. For example, when a PermanentID is used to represent one of CreditMetadata's related_identifiers, this field captures the relationship between the resource being registered and this ID.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PermanentID'], 'exact_mappings': ['dcm:relationship_type']} })
    relationship_type_information: Optional[str] = Field(default=None, description="""Free text further describing the relationship, e.g. when the relationship type is 'other'.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PermanentID'],
         'exact_mappings': ['dcm:relationship_type_information'],
         'examples': [{'value': 'Raw reads used to generate the assembly.'}]} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcm:PermanentID.id'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class ResourceTitle(ConfiguredBaseModel):
    """
    Represents the title or name of a resource, the type of that title, and the language used (if appropriate).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'exact_mappings': ['dcm:Title'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/credit_metadata'})

    title: str = Field(default=..., description="""A string used as a title for a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResourceTitle'],
         'exact_mappings': ['dcm:title'],
         'examples': [{'value': 'Amaranthus hypochondriacus genome'},
                      {'value': 'Геном амаранта ипохондрического'}],
         'slot_uri': 'schema:name',
         'todos': ['rename to avoid collision with metamodel slot']} })
    title_type: Optional[TitleType] = Field(default=None, description="""A descriptor for the title for cases where the contents of the 'title' field is not the primary name or title.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResourceTitle'],
         'exact_mappings': ['dcm:title_type'],
         'examples': [{'value': 'subtitle'},
                      {'value': 'alternative_title'},
                      {'value': 'translated_title'},
                      {'value': 'other'}]} })
    language: Optional[str] = Field(default=None, description="""The primary language of the resource or title, using the appropriate IETF BCP-47 notation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CreditMetadata', 'ResourceTitle'],
         'exact_mappings': ['dcm:language'],
         'examples': [{'value': 'ru-Cyrl'}, {'value': 'en'}, {'value': 'fr'}],
         'slot_uri': 'schema:inLanguage'} })


class ContributorRoles(ConfiguredBaseModel):
    """
    This class supports binding an Actor (Person, Organization, SoftwareAgent) to a CreditMetadata instance with a CRediT Contributor Role. An Actor can appear more than once on the same CreditMetadata record with different roles.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'aliases': ['credit table', 'associated researchers'],
         'class_uri': 'prov:Association',
         'close_mappings': ['dcm:Contributor', 'nmdc:CreditAssociation'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/credit_metadata',
         'related_mappings': ['basalt_schema:ProjectParticipant'],
         'see_also': ['https://casrai.org/credit/',
                      'https://kbase.github.io/credit_engine/',
                      'https://info.orcid.org/credit-for-research-contribution',
                      'https://credit.niso.org/']})

    applies_to_actor: str = Field(default=..., description="""The Person, Organization or SoftwareAgent this credit association applies to.""", json_schema_extra = { "linkml_meta": {'any_of': [{'range': 'Person'},
                    {'range': 'Organization'},
                    {'range': 'SoftwareAgent'}],
         'close_mappings': ['nmdc:applies_to_agent'],
         'comments': ['any_of is used instead of range Actor because Actor is '
                      'abstract. gen-sqltables gives a slot whose range is an abstract '
                      'class a foreign key to an empty table, so every '
                      'ContributorRoles row would be refused (see the schema comments '
                      'in core.yaml and https://github.com/linkml/linkml/issues/4166). '
                      'With any_of the column is plain text, so a check at load time '
                      'has to confirm that each value is the id of a Person, '
                      'Organization or SoftwareAgent.'],
         'domain_of': ['ContributorRoles']} })
    applies_to_credit_metadata: str = Field(default=..., description="""The CreditMetadata record (e.g. for a dataset or research project) this credit association applies to.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ContributorRoles']} })
    applied_roles: list[CreditEnum] = Field(default=..., description="""The role the actor played in the research project or dataset.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['dcm:contributor_roles'], 'domain_of': ['ContributorRoles']} })


class Contig(ConfiguredBaseModel):
    """
    A reference sequence, chromosome, scaffold, or contig that features are located on.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'bridge_central_schema:Contig',
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/feature-model',
         'title': 'Contig'})

    contig_id: str = Field(default=..., title="Contig ID", description="""Native NMDC or source-system identifier for the contig or scaffold.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig'], 'slot_uri': 'bridge_central_schema:contig_id'} })
    member_of_contig_collections: Optional[list[str]] = Field(default=None, title="Member of", description="""Contig collections this contig belongs to, for example its isolate genome, or both its assembly and its MAG bin.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig'],
         'notes': ['Multivalued because one metagenome contig belongs to its assembly '
                   'and can also be binned into a MAG. Membership in a bin is a '
                   "statement by the binning workflow, so the bin's own "
                   'was_generated_by names that workflow rather than the assembly.'],
         'slot_uri': 'bridge_central_schema:member_of_contig_collections'} })
    length_bp: Optional[int] = Field(default=None, title="Length (bp)", description="""Contig length in base pairs.""", ge=1, json_schema_extra = { "linkml_meta": {'domain_of': ['Contig'],
         'notes': ["Compute directly from the contig's own FASTA record where there is "
                   'one, not from a summary statistics file, so it is exact rather '
                   'than an average.'],
         'slot_uri': 'bridge_central_schema:length_bp'} })
    topology: Optional[TopologyEnum] = Field(default=None, description="""Declared reference topology; circular locations also require length_bp.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig'], 'slot_uri': 'bridge_central_schema:topology'} })
    translation_table: Optional[int] = Field(default=None, title="Translation table", description="""NCBI genetic code used to translate coding features on this contig, such as 11 for bacteria and archaea or 4 for Mycoplasma.""", ge=1, le=33, json_schema_extra = { "linkml_meta": {'domain_of': ['Contig'],
         'notes': ['The upper bound is the highest NCBI genetic code identifier in '
                   'use, 33 '
                   '(https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi). Codes '
                   '7, 8 and 17 to 20 are unassigned.'],
         'slot_uri': 'bridge_central_schema:translation_table'} })
    taxonomic_lineage_names: Optional[list[str]] = Field(default=None, title="Taxonomic lineage", description="""Ranked lineage path, domain to strain, one string per rank.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig', 'ContigCollection', 'SequenceFeature'],
         'list_elements_ordered': True,
         'notes': ['Used the same way on a ContigCollection, a Contig and a '
                   "SequenceFeature (a gene's lineage from the gene phylogeny file), "
                   'never as a delimited string.',
                   'Taxon names, one per rank, not taxon ids, because that is what the '
                   'sources give. The names follow the same taxonomy authority '
                   'decision as BiologicalContext.taxon '
                   '(https://github.com/doe-bridge/bridge-central-schema/pull/51) and '
                   'BiologicalClassification.taxon_id '
                   '(https://github.com/doe-bridge/bridge-central-schema/pull/52).',
                   'Left as a list rather than named rank slots (domain, phylum, '
                   'class, ...), because forcing a fixed depth breaks on any lineage '
                   'reported at a different resolution. Confirmed 2026-09-18 on one '
                   'real run, per-contig lineage (Scaffold Lineage tsv) and per-gene '
                   'lineage (Gene Phylogeny tsv) for the same organism were reported '
                   'at different depths, 2 ranks versus 8.'],
         'slot_uri': 'bridge_central_schema:taxonomic_lineage_names'} })
    lineage_confidence: Optional[float] = Field(default=None, title="Lineage confidence", description="""Fraction of the contig's genes with a taxonomic hit whose lineage agrees with taxonomic_lineage_names.""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'comments': ['Third column of the scaffold lineage file '
                      '(prefix_scaffold_lineage.tsv) from the NMDC metagenome '
                      'annotation workflow, written by create_scaffold_lineage.py from '
                      'the gene phylogeny file '
                      '(https://github.com/microbiomedata/mg_annotation/blob/1bfcf898975cd2aa90906a54637d1380471c47c1/functional-annotation.wdl#L195).',
                      "The script is part of JGI's IMG Annotation Pipeline "
                      '(https://code.jgi.doe.gov/img/img-pipelines/img-annotation-pipeline/-/blob/5.3.0/bin/functional_annotation/create_scaffold_lineage.py, '
                      "version 5.3.0, the version NMDC's workflow image installs).",
                      'In NMDC files the value is per scaffold. Nearly every scaffold '
                      'in NMDC metagenome assemblies is a single contig.',
                      'taxonomic_lineage_names is the most specific rank at which at '
                      'least 51% of those genes agree, or at least 3 genes when the '
                      'contig has 4 to 9.',
                      'Read it with lineage_gene_count. A short contig often has one '
                      'gene with a hit, and then the value is 1.0.'],
         'domain_of': ['Contig'],
         'slot_uri': 'bridge_central_schema:lineage_confidence'} })
    lineage_gene_count: Optional[int] = Field(default=None, title="Lineage gene count", description="""Number of the contig's genes with a taxonomic hit that lineage_confidence is computed from.""", ge=1, json_schema_extra = { "linkml_meta": {'comments': ["The contig's rows in the gene phylogeny file "
                      '(prefix_gene_phylogeny.tsv). The scaffold lineage file does not '
                      'include it.'],
         'domain_of': ['Contig'],
         'slot_uri': 'bridge_central_schema:lineage_gene_count'} })
    lineage_was_generated_by: Optional[str] = Field(default=None, title="Lineage was generated by", description="""The workflow execution that computed this contig's taxonomic_lineage_names, lineage_confidence and lineage_gene_count.""", json_schema_extra = { "linkml_meta": {'comments': ['Usually an annotation workflow execution, not the assembly that '
                      'was_generated_by names. Its workflow version fixes the '
                      'reference database release, e.g. IMG-NR 20240916 for NMDC '
                      'mg_annotation v1.2.0 '
                      '(https://github.com/microbiomedata/mg_annotation/blob/v1.2.0/functional-annotation.wdl#L9).'],
         'domain_of': ['Contig'],
         'is_a': 'was_generated_by',
         'slot_uri': 'bridge_central_schema:lineage_was_generated_by'} })
    was_generated_by: Optional[str] = Field(default=None, title="Was generated by", description="""The workflow execution (or tool run) that produced this ContigCollection, Contig or SequenceFeature.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig', 'ContigCollection', 'SequenceFeature'],
         'exact_mappings': ['nmdc:was_generated_by'],
         'notes': ["Confirmed 2026-09-18 against a real biosample's full sequencing, a "
                   'Contig and the Features on it typically come from two DIFFERENT '
                   'workflow executions, not one. A metagenome assembly workflow (e.g. '
                   'nmdc:wfmgas-11-19jh9v28.1) produces the Contig; a separate '
                   'annotation workflow run against that assembly (e.g. '
                   'nmdc:wfmgan-11-5xxrm214.2) produces the SequenceFeature rows on '
                   'it. Do not assume one workflow execution id covers both.'],
         'slot_uri': 'prov:wasGeneratedBy'} })
    source_files: Optional[list[str]] = Field(default=None, title="Source files", description="""Files this record's values were read from. Workflow-level files with no per-record values, such as an annotation info file, are not source files.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig', 'ContigCollection', 'SequenceFeature'],
         'notes': ['A source file may come from a different workflow than '
                   'was_generated_by, for example the annotation lineage files on an '
                   'assembled Contig, whose run lineage_was_generated_by names.'],
         'slot_uri': 'bridge_central_schema:source_files'} })


class ContigCollection(ConfiguredBaseModel):
    """
    A set of contigs that belong together, such as one isolate genome, one metagenome-assembled genome (MAG) bin, or one whole assembly.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'bridge_central_schema:ContigCollection',
         'exact_mappings': ['kb_cdm:ContigCollection'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/feature-model',
         'notes': ['Only isolate, mag, sag and virus collections stand for one '
                   'organism. A metagenome or metatranscriptome collection is a whole '
                   'community, so a same-organism query filters on collection_type.',
                   'Assembly and bin statistics (N50, CheckM completeness and '
                   'contamination) are left to CDM and source catalogues; this model '
                   'only records membership.',
                   'Maps to the KBase CDM class of the same name '
                   '(https://github.com/kbase/cdm-schema, '
                   'src/linkml/cdm_bioentity.yaml). CDM records the same membership in '
                   'its Contig_x_ContigCollection table.'],
         'slot_usage': {'collection_id': {'identifier': True, 'name': 'collection_id'}},
         'title': 'Contig collection'})

    collection_id: str = Field(default=..., title="Collection ID", description="""Identifier of the genome, bin or assembly, from the system that defined it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ContigCollection'],
         'notes': ['Examples are an NMDC assembly workflow execution '
                   '(nmdc:wfmgas-...), an NMDC MAG bin name, or a JGI IMG taxon or '
                   'Data Portal record. Use a CURIE when the identifier has one.',
                   'For a JGI IMG metagenome, use the IMG Taxon OID as an img.taxon '
                   'CURIE. It joins to GOLD through the AP IMG TAXON ID column of '
                   "GOLD's Analysis Project table, and GOLD links the analysis project "
                   'to its sequencing project and the sequencing project to its '
                   'biosample. For example, img.taxon:3300041587 is GOLD analysis '
                   'project Ga0400286, sequencing project Gp0452338 and biosample '
                   "Gb0239762 (Club Lake #6), checked 2026-12-02 in GOLD's public "
                   'export (https://gold.jgi.doe.gov/download?mode=site_excel). '
                   'tests/data/container/valid/Database-club-lake-6-img-gene.yaml '
                   'shows this join.'],
         'slot_uri': 'bridge_central_schema:collection_id'} })
    collection_type: Optional[ContigCollectionTypeEnum] = Field(default=None, title="Collection type", description="""What kind of contig collection this is.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ContigCollection'],
         'slot_uri': 'bridge_central_schema:collection_type'} })
    name: Optional[str] = Field(default=None, title="Name", description="""Human-readable name, not an identifier and not unique: for a contig collection an organism and strain or a bin label; for a feature the GFF3 Name, its display name.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ContigCollection', 'SequenceFeature'],
         'slot_uri': 'bridge_central_schema:display_name'} })
    taxonomic_lineage_names: Optional[list[str]] = Field(default=None, title="Taxonomic lineage", description="""Ranked lineage path, domain to strain, one string per rank.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig', 'ContigCollection', 'SequenceFeature'],
         'list_elements_ordered': True,
         'notes': ['Used the same way on a ContigCollection, a Contig and a '
                   "SequenceFeature (a gene's lineage from the gene phylogeny file), "
                   'never as a delimited string.',
                   'Taxon names, one per rank, not taxon ids, because that is what the '
                   'sources give. The names follow the same taxonomy authority '
                   'decision as BiologicalContext.taxon '
                   '(https://github.com/doe-bridge/bridge-central-schema/pull/51) and '
                   'BiologicalClassification.taxon_id '
                   '(https://github.com/doe-bridge/bridge-central-schema/pull/52).',
                   'Left as a list rather than named rank slots (domain, phylum, '
                   'class, ...), because forcing a fixed depth breaks on any lineage '
                   'reported at a different resolution. Confirmed 2026-09-18 on one '
                   'real run, per-contig lineage (Scaffold Lineage tsv) and per-gene '
                   'lineage (Gene Phylogeny tsv) for the same organism were reported '
                   'at different depths, 2 ranks versus 8.'],
         'slot_uri': 'bridge_central_schema:taxonomic_lineage_names'} })
    was_generated_by: Optional[str] = Field(default=None, title="Was generated by", description="""The workflow execution (or tool run) that produced this ContigCollection, Contig or SequenceFeature.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig', 'ContigCollection', 'SequenceFeature'],
         'exact_mappings': ['nmdc:was_generated_by'],
         'notes': ["Confirmed 2026-09-18 against a real biosample's full sequencing, a "
                   'Contig and the Features on it typically come from two DIFFERENT '
                   'workflow executions, not one. A metagenome assembly workflow (e.g. '
                   'nmdc:wfmgas-11-19jh9v28.1) produces the Contig; a separate '
                   'annotation workflow run against that assembly (e.g. '
                   'nmdc:wfmgan-11-5xxrm214.2) produces the SequenceFeature rows on '
                   'it. Do not assume one workflow execution id covers both.'],
         'slot_uri': 'prov:wasGeneratedBy'} })
    source_files: Optional[list[str]] = Field(default=None, title="Source files", description="""Files this record's values were read from. Workflow-level files with no per-record values, such as an annotation info file, are not source files.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig', 'ContigCollection', 'SequenceFeature'],
         'notes': ['A source file may come from a different workflow than '
                   'was_generated_by, for example the annotation lineage files on an '
                   'assembled Contig, whose run lineage_was_generated_by names.'],
         'slot_uri': 'bridge_central_schema:source_files'} })


class SequenceFeature(ConfiguredBaseModel):
    """
    An annotated sequence interval.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'bridge_central_schema:SequenceFeature',
         'close_mappings': ['SO:0000110'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/feature-model',
         'notes': ['Holds gene- and CDS-level calls and the per-database evidence hits '
                   '(Pfam, COG, KO, EC and others) that a functional annotation '
                   'pipeline reports about a gene, linked to the gene through parents '
                   'rather than through a second class.'],
         'rules': [{'description': 'A score_type qualifies a score, so it needs one '
                                   '(issue 46).',
                    'postconditions': {'slot_conditions': {'score': {'name': 'score',
                                                                     'value_presence': 'PRESENT'}}},
                    'preconditions': {'slot_conditions': {'score_type': {'name': 'score_type',
                                                                         'value_presence': 'PRESENT'}}}}],
         'slot_usage': {'display_name': {'exact_mappings': ['gff3:Name',
                                                            'biolink:name'],
                                         'name': 'display_name'},
                        'feature_id': {'identifier': True, 'name': 'feature_id'}},
         'title': 'SequenceFeature'})

    feature_id: str = Field(default=..., title="SequenceFeature ID", description="""Identifier unique within one file of features.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['gff3:ID'],
         'domain_of': ['SequenceFeature'],
         'notes': ['Uniqueness is a rule for one file, such as one Database document, '
                   'not a property of sources; some sources repeat an ID within one '
                   'file.',
                   'feature_id is a file-local key, not a globally unique persistent '
                   'identifier. GFF3 IDs are not stable identifiers; use '
                   'stable_identifiers for those.',
                   'When combining features from more than one file, pair feature_id '
                   'with something that names where the file came from, because two '
                   'files can reuse a feature_id. A file has no identifier slot in '
                   'this draft, so pair it with the collection_id of the assembly that '
                   "the feature's contig belongs to, reached through seqid and "
                   'member_of_contig_collections. That is the IMG Taxon OID for an IMG '
                   'metagenome and the assembly workflow execution for NMDC. '
                   'collection_id and feature_id together are not always enough, '
                   'because separate annotation runs or files for the same assembly '
                   "can reuse a feature_id. In that case also keep the feature's "
                   'was_generated_by (the annotation run) or its source_files.',
                   'When a converter builds a feature_id from parts, it joins them '
                   "with underscores, as NMDC's ids do "
                   '(nmdc:wfmgas-11-19jh9v28.1_scf_1_c1_104_853_ko_ec, '
                   'NC_001422.1_feature-1), and not with colons, which would read as a '
                   'second prefix. An ID the source wrote itself is kept as written.'],
         'slot_uri': 'bridge_central_schema:feature_id'} })
    stable_identifiers: Optional[list[str]] = Field(default=None, title="Stable identifiers", description="""Identifiers an authority assigns to this feature and keeps across releases, as opposed to feature_id, which only needs to be unique within one file.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'notes': ['NMDC annotation files carry no such identifier for their own '
                   'genes. The IMG gene oid in the KO and EC files (column 2 of '
                   'Annotation KEGG Orthology, subject_gene_ids in KO_EC Annotation '
                   'GFF) identifies the reference gene the query was aligned to, not '
                   'the annotated gene, so it does not belong here. Checked 2026-09-25 '
                   'on nmdc:wfmgan-11-grwgtd27.2, where both files give 2776147680 for '
                   'the hit of nmdc:wfmgan-11-grwgtd27.2_0016_3_1208.',
                   'Use stable_identifiers only when the source documents that an '
                   'identifier follows the same feature across releases. IMG gives '
                   'metagenome genes a composite ID such as '
                   'Ga0400286_00001_100502_101215. That ID goes in feature_id, and '
                   'goes in stable_identifiers only if IMG documents that it follows '
                   'the same gene across releases.',
                   'Use a CURIE when a prefix exists, such as an NCBI GeneID. A locus '
                   'tag has no registered prefix and is written as it appears; list '
                   'both current and legacy locus tags.'],
         'slot_uri': 'bridge_central_schema:stable_identifiers'} })
    seqid: str = Field(default=..., title="Sequence ID", description="""The reference sequence that start and end are measured along, such as GFF3 column 1 or BED chrom; interpreted within its assembly context. A contig for contig coordinates; for protein coordinates, the CDS whose translation they count residues of.""", json_schema_extra = { "linkml_meta": {'any_of': [{'range': 'Contig'}, {'range': 'SequenceFeature'}],
         'domain_of': ['SequenceFeature', 'LocationPart'],
         'exact_mappings': ['gff3:seqid'],
         'notes': ["A protein-coordinate feature's parents slot names the same CDS. "
                   'LocationPart.seqid stays a Contig.',
                   'For a hit reported in protein coordinates, seqid names the '
                   'protein, because GFF3 column 1 is the landmark that establishes '
                   'the coordinate system.'],
         'slot_uri': 'bridge_central_schema:seqid'} })
    source: Optional[str] = Field(default=None, title="Source", description="""GFF3 column 2, the producing tool and version, e.g. \"Prodigal v2.6.3_patched\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'exact_mappings': ['gff3:source'],
         'notes': ['Measured 2026-09-11 across 14 real NMDC GFF file types, blank in 3 '
                   'of them (SMART, TIGRFAM, COG). A blank value is expected, not an '
                   'error.',
                   "Confirmed 2026-09-18 on a real run, a workflow's own Annotation "
                   'Info File sidecar names the exact database versions (e.g. "TIGRFAM '
                   'v15.0", "SMART 01_06_2016") even where the individual GFF\'s own '
                   'source column is empty. Those versions belong with the workflow '
                   "execution that was_generated_by names, not in each feature's "
                   'source_files.'],
         'slot_uri': 'bridge_central_schema:source'} })
    feature_type: Optional[str] = Field(default=None, title="Feature type", description="""What kind of feature the row is, GFF3 column 3, as a Sequence Ontology term name such as gene, CDS or protein_hmm_match.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:feature_type'],
         'domain_of': ['SequenceFeature'],
         'exact_mappings': ['gff3:type'],
         'notes': ['Named feature_type, as in nmdc-schema, so that the slot name type '
                   "stays free for the class of a record (nmdc-schema's type has "
                   'slot_uri rdf:type).',
                   'Every row holds a Sequence Ontology term here, never a database '
                   'accession. A hit against an HMM such as Pfam, COG, SUPFAM or CATH '
                   'is protein_hmm_match (SO:0001831). An assignment from a sequence '
                   'search such as a KEGG ortholog from LAST is protein_match '
                   '(SO:0000349). The accession the row matched goes in target_id when '
                   'the row has target positions, and in dbxrefs when it does not. An '
                   'EC number goes in ontology_terms.',
                   'Converters move accessions out of this column because real files '
                   'put them here. Measured 2026-09-11, 7 of 14 real NMDC GFF file '
                   'types put a bare database accession in GFF3 column 3 (Pfam, COG, '
                   "TIGRFAM, SMART, and others), and NMDC's ko_ec GFF packs two "
                   '(KO:K00059__EC:1.1.1.100). The converter writes the KO to dbxrefs '
                   'and the EC number to ontology_terms.',
                   'Range left as a plain string rather than an enum of Sequence '
                   'Ontology terms, because GenBank feature keys arrive here too. '
                   'Where the Sequence Ontology gives a key as an INSDC_feature '
                   'synonym of one term, the converter writes that term (rep_origin is '
                   'origin_of_replication, source is sequence_source, variation is '
                   'sequence_alteration). misc_feature is an INSDC_feature synonym of '
                   'five terms, so it stays misc_feature.',
                   'Confirmed 2026-09-18, a real RFAM/INFERNAL ncRNA hit used the '
                   'generic term misc_feature here and put its Rfam covariance model '
                   'accession in a lowercase model/accession attribute pair. The Rfam '
                   'accession goes in dbxrefs as a CURIE (rfam:RF02005).'],
         'slot_uri': 'bridge_central_schema:feature_type'} })
    method: Optional[MethodEnum] = Field(default=None, title="Method", description="""The annotation method or reference database whose search produced this feature, such as Pfam or KEGG Orthology.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'notes': ['Distinct from feature_type, which says what kind of feature the '
                   'row is (protein_hmm_match for a Pfam hit), from source, which is '
                   'the tool and version (GFF3 column 2), and from generated_by, which '
                   'is the run. Set it on evidence hits; leave it unset on gene and '
                   'RNA calls, where source already names the caller.',
                   'feature_id has no required format, which is why method is a '
                   'separate slot to filter on. The IMG per-method converter in '
                   "feature-table-corpus forms a hit's feature_id as <source "
                   'ID>|<method>|<accession> today, and should join the parts with '
                   'underscores instead, per the feature_id notes. In either form, '
                   'when method is set on such a hit it equals that middle part, '
                   'except for TMHMM and SignalP hits, whose feature_id carries the '
                   'IMG file suffixes tmh and cleavage_sites while method is tmhmm or '
                   'signalp. Other data, such as '
                   'tests/data/container/valid/Database-nmdc-three-contigs-15-features.yaml, '
                   'ends hit IDs in source-specific suffixes such as _pfam and _cath, '
                   'which are not always MethodEnum values (_cath is cath_funfam), so '
                   'a method taken from a feature_id needs mapping.',
                   "Added so one table can hold every method's hits and still be "
                   'filtered or partitioned by method. Before it, the method was only '
                   'inside feature_id, and two converters spelled SUPERFAMILY hits '
                   'differently (supfam and superfamily).'],
         'slot_uri': 'bridge_central_schema:method'} })
    start: int = Field(default=..., title="Start", description="""1-based inclusive start; when location is present this is only the minimum reported part coordinate, not a claim that gaps are occupied.""", ge=1, json_schema_extra = { "linkml_meta": {'close_mappings': ['faldo:begin'],
         'domain_of': ['SequenceFeature', 'LocationPart'],
         'exact_mappings': ['gff3:start', 'biolink:start_coordinate'],
         'slot_uri': 'bridge_central_schema:start'} })
    end: int = Field(default=..., title="End", description="""1-based inclusive end, always >= start; when location is present this is only the maximum reported part coordinate.""", ge=1, json_schema_extra = { "linkml_meta": {'close_mappings': ['faldo:end'],
         'domain_of': ['SequenceFeature', 'LocationPart'],
         'exact_mappings': ['gff3:end', 'biolink:end_coordinate'],
         'slot_uri': 'bridge_central_schema:end'} })
    coordinate_system: CoordinateSystemEnum = Field(default=..., title="Coordinate system", description="""Which coordinate space `start`/`end` are measured in.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'notes': ['Added 2026-09-18 after measuring a real functional-annotation hit '
                   "against its own parent's translated protein length, a Pfam hit on "
                   'a 159-residue protein reported start=61, end=136, '
                   'alignment_length=76 (matching end-start+1 exactly in amino acids, '
                   "not nucleotides), so the hit's coordinates are protein-relative "
                   "while its parent CDS's own start/end are contig-relative. A table "
                   'mixing both kinds of row without this field would silently let one '
                   'be misread as the other.'],
         'slot_uri': 'bridge_central_schema:coordinate_system'} })
    score: Optional[float] = Field(default=None, title="Score", description="""GFF3 column 6.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'exact_mappings': ['gff3:score'],
         'notes': ['The GFF3 specification itself says the semantics of the score are '
                   'ill-defined. Meaning is tool-specific (an HMMER bit score, a '
                   'Prodigal confidence value, and so on); do not compare scores '
                   'across different `source` values.'],
         'slot_uri': 'bridge_central_schema:score'} })
    score_type: Optional[ScoreTypeEnum] = Field(default=None, title="Score type", description="""What kind of number score is.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'notes': ['Leave it unset when no source states what the score means. Unset '
                   'says the meaning is not recorded, not that the score is generic.'],
         'slot_uri': 'bridge_central_schema:score_type'} })
    strand: Optional[StrandEnum] = Field(default=None, title="Strand", description="""GFF3 column 7.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature', 'LocationPart'],
         'exact_mappings': ['gff3:strand', 'biolink:strand'],
         'slot_uri': 'bridge_central_schema:strand'} })
    phase: Optional[int] = Field(default=None, title="Phase", description="""GFF3 column 8. One of 0, 1, 2; only meaningful when feature_type is CDS.""", ge=0, le=2, json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'exact_mappings': ['gff3:phase', 'biolink:phase'],
         'notes': ['Measured 2026-09-11, 366 of 368 real values are 0, so a handler '
                   'that mishandles 1 and 2 will still pass almost all real-data '
                   'testing.'],
         'slot_uri': 'bridge_central_schema:phase'} })
    parents: Optional[list[str]] = Field(default=None, title="Parent", description="""GFF3 column-9 Parent tag(s).""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'exact_mappings': ['gff3:Parent'],
         'notes': ['Multivalued because one feature can belong to several parents, '
                   'such as an exon shared by multiple transcripts. This differs from '
                   'a discontinuous feature, which repeats the same ID across multiple '
                   'GFF3 lines.',
                   'The 2026-09-17 BRIDGE discussion confirmed that this relationship '
                   'does not have to be flattened into a join table.'],
         'slot_uri': 'bridge_central_schema:parents'} })
    was_generated_by: Optional[str] = Field(default=None, title="Was generated by", description="""The workflow execution (or tool run) that produced this ContigCollection, Contig or SequenceFeature.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig', 'ContigCollection', 'SequenceFeature'],
         'exact_mappings': ['nmdc:was_generated_by'],
         'notes': ["Confirmed 2026-09-18 against a real biosample's full sequencing, a "
                   'Contig and the Features on it typically come from two DIFFERENT '
                   'workflow executions, not one. A metagenome assembly workflow (e.g. '
                   'nmdc:wfmgas-11-19jh9v28.1) produces the Contig; a separate '
                   'annotation workflow run against that assembly (e.g. '
                   'nmdc:wfmgan-11-5xxrm214.2) produces the SequenceFeature rows on '
                   'it. Do not assume one workflow execution id covers both.'],
         'slot_uri': 'prov:wasGeneratedBy'} })
    source_files: Optional[list[str]] = Field(default=None, title="Source files", description="""Files this record's values were read from. Workflow-level files with no per-record values, such as an annotation info file, are not source files.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig', 'ContigCollection', 'SequenceFeature'],
         'notes': ['A source file may come from a different workflow than '
                   'was_generated_by, for example the annotation lineage files on an '
                   'assembled Contig, whose run lineage_was_generated_by names.'],
         'slot_uri': 'bridge_central_schema:source_files'} })
    is_selected: Optional[bool] = Field(default=None, title="Is selected", description="""Whether the annotation pipeline chose this call as canonical for its locus.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'notes': ['Open question, found 2026-09-18 in that same worked case: '
                   'is_selected=false does not always mean "a competing caller won". '
                   'One real Prodigal call there '
                   '(nmdc:wfmgas-11-19jh9v28.1_scf_1_c1_3_65) had no GeneMark call at '
                   'all for the same locus, and still did not appear in the roll-up, '
                   'most plausibly filtered for length or confidence. This schema does '
                   'not yet distinguish "lost to a competitor" from "filtered despite '
                   'no competitor"; a future revision may need a second field, or an '
                   'enum instead of a boolean.'],
         'slot_uri': 'bridge_central_schema:is_selected'} })
    is_representative: Optional[bool] = Field(default=None, title="Is representative", description="""Whether the source names this transcript as its gene's representative isoform, the one to use when a query wants a single transcript per gene.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'notes': ['Unset means the source does not say; set false only where the '
                   'source says so. A marked feature needs a parent (its gene), and a '
                   'gene has at most one representative.',
                   'Different from is_selected, which records which competing call an '
                   "annotation pipeline kept for a locus, not which of a gene's "
                   'isoforms stands for it.'],
         'slot_uri': 'bridge_central_schema:is_representative'} })
    product: Optional[str] = Field(default=None, title="Product", description="""Human-readable functional product name for a gene, e.g. \"transposase\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'notes': ['Populated once, on the gene-level feature; not repeated per '
                   'functional-evidence hit.'],
         'slot_uri': 'bridge_central_schema:product'} })
    product_sources: Optional[list[str]] = Field(default=None, title="Product sources", description="""The accessions that justified the product call, as CURIEs, e.g. cog.cluster:COG3415.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'notes': ['Sources pack several accessions into one text value '
                   '(COG3415/COG3335). A converter should split them into one CURIE '
                   'per value. No converter does this yet, see '
                   'https://github.com/turbomam/feature-table-corpus/issues/215',
                   'IMG also writes rule names such as "Hypo-rule applied" in this '
                   'column. Those are not accessions and have no slot yet.',
                   'Measured 2026-09-18, identical byte for byte to the parallel '
                   'Product Names sidecar file for every protein-coding gene checked '
                   'so far. Use this slot or that file, never both, so the same '
                   'product assignment is never recorded twice under two different '
                   'provenance stories.'],
         'slot_uri': 'bridge_central_schema:product_sources'} })
    taxonomic_lineage_names: Optional[list[str]] = Field(default=None, title="Taxonomic lineage", description="""Ranked lineage path, domain to strain, one string per rank.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig', 'ContigCollection', 'SequenceFeature'],
         'list_elements_ordered': True,
         'notes': ['Used the same way on a ContigCollection, a Contig and a '
                   "SequenceFeature (a gene's lineage from the gene phylogeny file), "
                   'never as a delimited string.',
                   'Taxon names, one per rank, not taxon ids, because that is what the '
                   'sources give. The names follow the same taxonomy authority '
                   'decision as BiologicalContext.taxon '
                   '(https://github.com/doe-bridge/bridge-central-schema/pull/51) and '
                   'BiologicalClassification.taxon_id '
                   '(https://github.com/doe-bridge/bridge-central-schema/pull/52).',
                   'Left as a list rather than named rank slots (domain, phylum, '
                   'class, ...), because forcing a fixed depth breaks on any lineage '
                   'reported at a different resolution. Confirmed 2026-09-18 on one '
                   'real run, per-contig lineage (Scaffold Lineage tsv) and per-gene '
                   'lineage (Gene Phylogeny tsv) for the same organism were reported '
                   'at different depths, 2 ranks versus 8.'],
         'slot_uri': 'bridge_central_schema:taxonomic_lineage_names'} })
    name: Optional[str] = Field(default=None, title="Name", description="""Human-readable name, not an identifier and not unique: for a contig collection an organism and strain or a bin label; for a feature the GFF3 Name, its display name.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ContigCollection', 'SequenceFeature'],
         'exact_mappings': ['gff3:Name', 'biolink:name'],
         'slot_uri': 'bridge_central_schema:display_name'} })
    notes: Optional[list[str]] = Field(default=None, title="Note", description="""GFF3 Note values, free-text remarks about the feature, in source order.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'exact_mappings': ['gff3:Note'],
         'list_elements_ordered': True,
         'slot_uri': 'bridge_central_schema:notes'} })
    dbxrefs: Optional[list[str]] = Field(default=None, title="Database cross-reference", description="""GFF3 Dbxref values, db:id references to records in other databases, in source order. Unlike stable_identifiers, a cross-reference can point at a related record rather than at this feature itself, such as a GeneID on a CDS.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['biolink:xref'],
         'domain_of': ['SequenceFeature'],
         'exact_mappings': ['gff3:Dbxref'],
         'list_elements_ordered': True,
         'slot_uri': 'bridge_central_schema:dbxrefs'} })
    ontology_terms: Optional[list[str]] = Field(default=None, title="Ontology term", description="""GFF3 Ontology_term values, ontology term CURIEs such as GO:0003677, in source order.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'exact_mappings': ['gff3:Ontology_term'],
         'list_elements_ordered': True,
         'slot_uri': 'bridge_central_schema:ontology_terms'} })
    translated_sequence: Optional[str] = Field(default=None, title="Translated sequence", description="""Amino-acid translation of a CDS feature, from the workflow's protein FASTA output.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'notes': ['Not available anywhere else in structured form; GFF files '
                   'reference a CDS by coordinate but never carry its sequence.',
                   'Confirmed 2026-09-18, this can legitimately be absent even for a '
                   'real gene call. One short, partial Prodigal call had no entry at '
                   'all in Annotation Amino Acid FASTA, apparently filtered before '
                   'translation; treat a missing value as informative, not as a data '
                   'gap to fill in.'],
         'slot_uri': 'bridge_central_schema:translated_sequence'} })
    location: Optional[FeatureLocation] = Field(default=None, description="""Explicit location parts; parent links and BED drawing blocks are separate concepts.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'], 'slot_uri': 'bridge_central_schema:location'} })
    target: Optional[AlignmentTarget] = Field(default=None, title="Alignment target", description="""Where this hit aligns on the thing it matched; absent for features that are not alignments.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['gff3:Target'],
         'domain_of': ['SequenceFeature'],
         'slot_uri': 'bridge_central_schema:target'} })


class AlignmentTarget(ConfiguredBaseModel):
    """
    Where a hit aligns on the thing it matched, such as a Pfam model or a reference protein, in that thing's own positions. GFF3 writes this as the Target and Gap tags.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'bridge_central_schema:AlignmentTarget',
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/feature-model',
         'notes': ["A hit's own start, end and seqid say where it lies on the query; "
                   'this says where it lies on the target.']})

    target_id: str = Field(default=..., title="Target ID", description="""What the hit aligned to, such as a Pfam accession or a reference gene ID, as a CURIE where the source gives an accession (pfam:PF13358).""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlignmentTarget'],
         'slot_uri': 'bridge_central_schema:target_id'} })
    target_start: int = Field(default=..., title="Target start", description="""First aligned position on the target, one-based and inclusive.""", ge=1, json_schema_extra = { "linkml_meta": {'domain_of': ['AlignmentTarget'],
         'slot_uri': 'bridge_central_schema:target_start'} })
    target_end: int = Field(default=..., title="Target end", description="""Last aligned position on the target, one-based and inclusive.""", ge=1, json_schema_extra = { "linkml_meta": {'domain_of': ['AlignmentTarget'],
         'slot_uri': 'bridge_central_schema:target_end'} })
    target_strand: Optional[StrandEnum] = Field(default=None, title="Target strand", description="""Strand of the alignment on the target, when the target is a nucleotide sequence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlignmentTarget'],
         'slot_uri': 'bridge_central_schema:target_strand'} })
    gap: Optional[str] = Field(default=None, title="Gap", description="""The alignment in GFF3 Gap form, a CIGAR-like string of operations and lengths.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlignmentTarget'],
         'exact_mappings': ['gff3:Gap'],
         'slot_uri': 'bridge_central_schema:gap'} })


class FeatureLocation(ConfiguredBaseModel):
    """
    Ordered component intervals; authoritative when present, with scalar feature bounds serving only as an indexing envelope.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'bridge_central_schema:FeatureLocation',
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/feature-model'})

    location_operator: LocationOperatorEnum = Field(default=..., description="""Whether the parts describe one interval, a joined sequence, or ordered intervals without a join assertion.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FeatureLocation'],
         'slot_uri': 'bridge_central_schema:location_operator'} })
    parts: list[LocationPart] = Field(default=..., description="""Parts in biological traversal order, including strand orientation.""", min_length=1, json_schema_extra = { "linkml_meta": {'domain_of': ['FeatureLocation'],
         'list_elements_ordered': True,
         'slot_uri': 'bridge_central_schema:parts'} })
    crosses_origin: bool = Field(default=..., description="""True only when traversal crosses the origin of a known-length circular reference.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FeatureLocation'],
         'slot_uri': 'bridge_central_schema:crosses_origin'} })


class LocationPart(ConfiguredBaseModel):
    """
    One oriented, reference-qualified interval with explicit endpoint status.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'bridge_central_schema:LocationPart',
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/feature-model',
         'slot_usage': {'seqid': {'description': 'The contig this part lies on; a part '
                                                 'is always in contig coordinates.',
                                  'name': 'seqid',
                                  'range': 'Contig'},
                        'strand': {'name': 'strand', 'required': True}}})

    seqid: str = Field(default=..., title="Sequence ID", description="""The contig this part lies on; a part is always in contig coordinates.""", json_schema_extra = { "linkml_meta": {'any_of': [{'range': 'Contig'}, {'range': 'SequenceFeature'}],
         'domain_of': ['SequenceFeature', 'LocationPart'],
         'exact_mappings': ['gff3:seqid'],
         'notes': ["A protein-coordinate feature's parents slot names the same CDS. "
                   'LocationPart.seqid stays a Contig.',
                   'For a hit reported in protein coordinates, seqid names the '
                   'protein, because GFF3 column 1 is the landmark that establishes '
                   'the coordinate system.'],
         'slot_uri': 'bridge_central_schema:seqid'} })
    start: int = Field(default=..., title="Start", description="""1-based inclusive start; when location is present this is only the minimum reported part coordinate, not a claim that gaps are occupied.""", ge=1, json_schema_extra = { "linkml_meta": {'close_mappings': ['faldo:begin'],
         'domain_of': ['SequenceFeature', 'LocationPart'],
         'exact_mappings': ['gff3:start', 'biolink:start_coordinate'],
         'slot_uri': 'bridge_central_schema:start'} })
    end: int = Field(default=..., title="End", description="""1-based inclusive end, always >= start; when location is present this is only the maximum reported part coordinate.""", ge=1, json_schema_extra = { "linkml_meta": {'close_mappings': ['faldo:end'],
         'domain_of': ['SequenceFeature', 'LocationPart'],
         'exact_mappings': ['gff3:end', 'biolink:end_coordinate'],
         'slot_uri': 'bridge_central_schema:end'} })
    strand: StrandEnum = Field(default=..., title="Strand", description="""GFF3 column 7.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature', 'LocationPart'],
         'exact_mappings': ['gff3:strand', 'biolink:strand'],
         'slot_uri': 'bridge_central_schema:strand'} })
    start_status: EndpointStatusEnum = Field(default=..., description="""Exact lower endpoint or a bound before or after the reported coordinate.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LocationPart'],
         'slot_uri': 'bridge_central_schema:start_status'} })
    end_status: EndpointStatusEnum = Field(default=..., description="""Exact upper endpoint or a bound before or after the reported coordinate.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LocationPart'], 'slot_uri': 'bridge_central_schema:end_status'} })


class ResearchProject(Identified, Thing):
    """
    A research initiative, proposal or project under which samples and/or data may be collected and processed.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'aliases': ['project', 'initiative', 'investigation', 'campaign'],
         'close_mappings': ['nmdc:Study', 'basalt_schema:Study'],
         'comments': ['Previously named "Study". Renamed because this is about a '
                      'funded unit of research rather than capturing study design or '
                      'experimental details.',
                      'Funding information will be captured on CreditMetadata. If that '
                      'changes, then add funding information to the ResearchProject '
                      'class.'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/research_project',
         'mixins': ['Identified'],
         'todos': ['Add a has_credit_metadata slot (range CreditMetadata) once the '
                   'credit metadata modelling on study-umbrella-modelling is merged '
                   'in.']})

    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:description'} })
    websites: Optional[list[str]] = Field(default=None, description="""The websites associated with the research project.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:websites', 'basalt_schema:websites'],
         'domain_of': ['ResearchProject']} })
    part_of_projects: Optional[list[str]] = Field(default=None, description="""The larger initiatives, investigations, or campaigns this research project is part of.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResearchProject'], 'exact_mappings': ['nmdc:part_of']} })
    associated_products: Optional[list[str]] = Field(default=None, description="""External link(s) to products associated with the project, such as publications, datasets, or software.""", json_schema_extra = { "linkml_meta": {'comments': ['Links to Dataset records within BRIDGE are stored separately in '
                      'DatasetResearchProjectAssociation rows. This slot retains '
                      'external product links, including dataset identifiers for which '
                      'no Dataset record is available.'],
         'domain_of': ['ResearchProject'],
         'narrow_mappings': ['nmdc:alternative_identifiers',
                             'nmdc:associated_dois',
                             'basalt_schema:associated_dois']} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class Experiment(Identified, Thing):
    """
    One designed unit of work: a trial, a survey, or one season of a campaign, at one place and time. An Experiment groups the samples studied, the treatment groups that varied its factors, and the datasets produced.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['biolink:Study'],
         'comments': ['MIAPPE and ISA name this grain Study. It is named Experiment '
                      'here because the funded-unit class ResearchProject was '
                      'previously named Study, and nmdc:Study maps there.',
                      'A TreatmentGroup and a Sample both name their experiment in '
                      'part_of_experiment: recommended on a TreatmentGroup, optional '
                      'on a Sample.',
                      'An observational survey is an Experiment whose design varies no '
                      'factor, so no factor or treatment group rows ever point at it. '
                      'Most soil microbiome experiments are observational. '
                      'Experiment-east-river-soil-survey.yaml in tests/data/valid is '
                      'the worked example.',
                      'No public registry mints experiment ids, so sources mint their '
                      'own.'],
         'exact_mappings': ['ppeo:study'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/experimental_design',
         'mixins': ['Identified'],
         'related_mappings': ['OBI:0000066'],
         'structured_aliases': [{'comments': ['The MIAPPE and ISA name for this '
                                              'grain.'],
                                 'literal_form': 'study',
                                 'predicate': 'EXACT_SYNONYM',
                                 'source': 'ppeo:study'},
                                {'literal_form': 'trial',
                                 'predicate': 'NARROW_SYNONYM'},
                                {'literal_form': 'field season',
                                 'predicate': 'NARROW_SYNONYM'},
                                {'literal_form': 'campaign season',
                                 'predicate': 'NARROW_SYNONYM'}]})

    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:description'} })
    part_of_project: Optional[str] = Field(default=None, description="""The id of the research project or initiative this experiment belongs to.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['schema:isPartOf'],
         'comments': ['Kept uriorcurie rather than ResearchProject so an experiment '
                      'can name an external project id, such as an NMDC study, without '
                      'the file holding a ResearchProject row for it.'],
         'domain_of': ['Experiment']} })
    design_description: Optional[str] = Field(default=None, description="""Free-text description of the experimental design: the factors crossed, the number of replicates, the randomization.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['ppeo:experimental_design'],
         'comments': ['MIAPPE: description of the experimental design.'],
         'domain_of': ['Experiment']} })
    growth_facility: Optional[str] = Field(default=None, description="""Where the work was done: a field site, a greenhouse, a growth chamber, or a laboratory, with the facility named when it has a name.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['ppeo:growth_facility'],
         'comments': ['MIAPPE: growth facility.'],
         'domain_of': ['Experiment']} })
    start_date: Optional[str] = Field(default=None, description="""When the experiment started, in ISO 8601 at whatever resolution the source gives: a year (2022), a month (2022-08), or a date (2022-08-09).""", json_schema_extra = { "linkml_meta": {'close_mappings': ['schema:startDate'],
         'comments': ['The PartialDateTime range rejects free text such as "next '
                      'spring"; Experiment-start-date-not-iso.yaml in '
                      'tests/data/invalid is the counter-example.'],
         'domain_of': ['Experiment']} })
    end_date: Optional[str] = Field(default=None, description="""When the experiment ended, in ISO 8601 at whatever resolution the source gives. Leave out while the experiment is running.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['schema:endDate'],
         'comments': ['The PartialDateTime range rejects free text such as "next '
                      'spring"; Experiment-end-date-not-iso.yaml in tests/data/invalid '
                      'is the counter-example.'],
         'domain_of': ['Experiment']} })
    associated_datasets: Optional[list[str]] = Field(default=None, description="""Ids of the datasets this experiment produced, such as DOIs or repository accessions.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['schema:dataset'],
         'comments': ['Becomes a Dataset reference when that class lands (PR'],
         'domain_of': ['Experiment']} })


class ExperimentalFactor(Identified, Thing):
    """
    An independent variable that an experiment deliberately varies across its treatment groups, with the intention of affecting what the experiment measures.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'any_of': [{'slot_conditions': {'factor_property': {'name': 'factor_property',
                                                             'required': True}}},
                    {'slot_conditions': {'factor_term': {'name': 'factor_term',
                                                         'required': True}}}],
         'close_mappings': ['EFO:0000001',
                            'OBI:0000750',
                            'NCIT:C164385',
                            'AGRO:00000341'],
         'comments': ['Fertilizer dose and pesticide application are the factors of '
                      'the greenhouse trial example; temperature differential and '
                      'carbon dioxide regime are the factors of the SPRUCE example.',
                      'The ISA model defines a factor as "an independent variable '
                      'manipulated by the experimentalist with the intention to affect '
                      'biological systems in a way that can be measured by an assay", '
                      'wording NCIT:C164385 also carries. AGRO adds that "a factor is '
                      'a general type or category of treatments", whose levels are the '
                      'treatments.',
                      'A catalog entry. Each kind of varied thing is named once here, '
                      'and TreatmentGroupFactorValueAssociation rows point at it, so '
                      'the term for the factor is recorded once per factor, not once '
                      'per level.',
                      'A factor must carry factor_property or factor_term, or both. A '
                      'name alone anchors the factor to no vocabulary, so nothing can '
                      'be compared across sources. When neither the BRIDGE property '
                      'list nor an external ontology covers a factor, the property '
                      'list grows a term, as carbon dioxide concentration was added '
                      'for the SPRUCE example.',
                      'The ontology term is data (factor_term), not an enum meaning, '
                      'so adding a factor or correcting a term does not need a schema '
                      'release. The review of pull request #90 found retired and '
                      'mismatched EO terms in a factor-type enum; a term recorded as '
                      'data can be fixed in place.',
                      'What was held constant is not a factor. It is recorded on the '
                      'process that applied it, through protocol_link and '
                      'process_details.'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/experimental_design',
         'mixins': ['Identified'],
         'related_mappings': ['MIXS:0000008'],
         'structured_aliases': [{'comments': ['The label of the close mappings '
                                              'EFO:0000001 and AGRO:00000341, of the '
                                              'related mapping MIXS:0000008, and of '
                                              'NCIT:C164385 in title case.'],
                                 'literal_form': 'experimental factor',
                                 'predicate': 'EXACT_SYNONYM',
                                 'source': 'EFO:0000001'},
                                {'comments': ["The ISA model's name for this content."],
                                 'literal_form': 'study factor',
                                 'predicate': 'EXACT_SYNONYM',
                                 'source': 'https://isa-specs.readthedocs.io/en/latest/isamodel.html'},
                                {'literal_form': 'experimental variable',
                                 'predicate': 'EXACT_SYNONYM'},
                                {'comments': ['Broader, because not every independent '
                                              'variable is deliberately varied by an '
                                              "experiment. OBI's close mapping is "
                                              'labelled study design independent '
                                              'variable.'],
                                 'literal_form': 'independent variable',
                                 'predicate': 'BROAD_SYNONYM',
                                 'source': 'OBI:0000750'}]})

    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:description'} })
    factor_property: Optional[str] = Field(default=None, description="""The BRIDGE property this factor varies, as a term from the BRIDGE property list.""", json_schema_extra = { "linkml_meta": {'comments': ['The same controlled vocabulary observed_property draws from, so '
                      'a factor and a measurement of the same quantity share one term. '
                      'terms/bridge_property.tsv holds the ids, labels and '
                      'definitions, and mappings/observed_property.sssom.tsv the '
                      "external mappings. The SPRUCE example's temperature "
                      'differential factor carries bridge_property:temperature.',
                      'Recommended rather than required, following the Measurement '
                      'pattern: the list will not cover every factor, name always '
                      "carries the factor's label, and factor_term carries an external "
                      'term when one can be provided.'],
         'domain_of': ['ExperimentalFactor'],
         'recommended': True} })
    factor_term: Optional[str] = Field(default=None, description="""An external ontology term for the factor, when one can be provided.""", json_schema_extra = { "linkml_meta": {'comments': ['PECO exposure terms fit the factors in the examples; MIxS '
                      'regimen fields and EFO terms fit factors PECO does not cover. '
                      "The SPRUCE example's carbon dioxide factor has none, because no "
                      'current PECO term was found for it.',
                      'Verify the term against its source ontology before a pull '
                      'request, as AGENTS.md asks. This slot is data, so the term '
                      'validator does not check it.'],
         'domain_of': ['ExperimentalFactor'],
         'structured_aliases': [{'comments': ['The column name in the relational '
                                              'sketch this module started from.'],
                                 'literal_form': 'ontology iri',
                                 'predicate': 'EXACT_SYNONYM'}]} })

    @field_validator('factor_property')
    def pattern_factor_property(cls, v):
        pattern=re.compile(r"^bridge_property:[a-z0-9_]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid factor_property format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid factor_property format: {v}"
            raise ValueError(err_msg)
        return v


class TreatmentGroup(Identified, Thing):
    """
    One arm of an experiment's design: the complete combination of factor levels that a set of samples shares.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['NCIT:C174447'],
         'comments': ['A sample points at exactly one treatment group. A group applies '
                      'as many factors as it needs: a group receiving fertilizer and '
                      'pesticide is one group with two '
                      'TreatmentGroupFactorValueAssociation rows, never two groups on '
                      'one sample.',
                      'An observational experiment has no treatment groups, and its '
                      'samples leave treatment_group empty. Sample membership in the '
                      "experiment is the sample's own part_of_experiment, so no "
                      'catch-all group is minted.',
                      'A full crossing of two two-level factors is four groups. A '
                      'design that ran only three of those cells states three groups. '
                      'The table records which cells were run, and does not require '
                      'the crossing to be complete.',
                      'NCIT:C161322 and SIO:000403 define a treatment group as the '
                      'population that receives the intervention. Here the class is '
                      'the planned combination that samples point at, so the nearest '
                      'term is NCIT\'s Study Arm, "a planned pathway assigned to the '
                      'subject, usually referred to by a name that reflects one or '
                      'more treatments". The population readings are related '
                      'mappings.'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/experimental_design',
         'mixins': ['Identified'],
         'related_mappings': ['NCIT:C161322', 'SIO:000403'],
         'slot_usage': {'part_of_experiment': {'comments': ['Recommended rather than '
                                                            'required: an arm is one '
                                                            'cell of a specific '
                                                            "experiment's design, but "
                                                            'some sources, such as '
                                                            'ESS-DIVE, collect nothing '
                                                            'at the experiment grain, '
                                                            'and a group with honest '
                                                            'factor values beats no '
                                                            'group. Issue #156 tracks '
                                                            'what anchors such a '
                                                            'group, such as a dataset '
                                                            'edge.'],
                                               'name': 'part_of_experiment',
                                               'recommended': True}},
         'structured_aliases': [{'comments': ['The label of the close mapping '
                                              'NCIT:C174447, in lower case.'],
                                 'literal_form': 'study arm',
                                 'predicate': 'EXACT_SYNONYM',
                                 'source': 'NCIT:C174447'},
                                {'literal_form': 'arm', 'predicate': 'EXACT_SYNONYM'},
                                {'comments': ['The label of the related mapping '
                                              'SIO:000403, which reads the group as '
                                              'the population of subjects rather than '
                                              'the planned combination. The ISA-API '
                                              'uses the same words for the groups it '
                                              'computes from factor values.'],
                                 'literal_form': 'study group',
                                 'predicate': 'RELATED_SYNONYM',
                                 'source': 'SIO:000403'},
                                {'comments': ['The design-of-experiments name for a '
                                              'cell of the design.'],
                                 'literal_form': 'treatment combination',
                                 'predicate': 'EXACT_SYNONYM'},
                                {'literal_form': 'design cell',
                                 'predicate': 'EXACT_SYNONYM'}]})

    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:description'} })
    part_of_experiment: Optional[str] = Field(default=None, description="""The Experiment this record belongs to.""", json_schema_extra = { "linkml_meta": {'comments': ['Recommended rather than required: an arm is one cell of a '
                      "specific experiment's design, but some sources, such as "
                      'ESS-DIVE, collect nothing at the experiment grain, and a group '
                      'with honest factor values beats no group. Issue #156 tracks '
                      'what anchors such a group, such as a dataset edge.'],
         'domain_of': ['Sample', 'TreatmentGroup'],
         'recommended': True} })


class TreatmentGroupFactorValueAssociation(Thing):
    """
    The level one factor takes in one treatment group.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['STATO:0000265'],
         'comments': ['Fertilizer at 10 grams of NPK and pesticide at 5 millilitres '
                      "per litre are the two rows of the greenhouse example's combined "
                      "group: one ingredient of the group's recipe per row.",
                      'A group states a value for every factor of its experiment, '
                      'including the zeros. Pesticide 0 on the control group is a '
                      'stated fact, not a missing row, so a pivot of this table gives '
                      'the full design matrix with no gaps. The schema cannot enforce '
                      'that completeness; a container query can. The convention holds '
                      'only when the design is fully known: a source that states no '
                      'level for a factor gets no row, because unknown is not zero.',
                      'STATO defines a factor level as a data item "which corresponds '
                      'to one of the values assumed by a factor or independent '
                      'variable manipulated and set by the experimentalist". ISA '
                      'records the same content as Factor Value columns repeated on '
                      'every sample row; here the identical combinations are stated '
                      'once per group.',
                      'A row is identified by its treatment group and factor together, '
                      'so it is a Thing without the Identified mixin, like '
                      'Measurement.'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/experimental_design',
         'slot_usage': {'factor': {'name': 'factor', 'required': True},
                        'treatment_group': {'name': 'treatment_group',
                                            'required': True}},
         'structured_aliases': [{'comments': ['The label of the close mapping '
                                              'STATO:0000265.'],
                                 'literal_form': 'factor level',
                                 'predicate': 'EXACT_SYNONYM',
                                 'source': 'STATO:0000265'},
                                {'comments': ["The ISA model's name for this content."],
                                 'literal_form': 'factor value',
                                 'predicate': 'EXACT_SYNONYM',
                                 'source': 'https://isa-specs.readthedocs.io/en/latest/isamodel.html'}],
         'unique_keys': {'treatment_group_factor': {'unique_key_name': 'treatment_group_factor',
                                                    'unique_key_slots': ['treatment_group',
                                                                         'factor']}}})

    treatment_group: str = Field(default=..., description="""The treatment group a record belongs to. For a TreatmentGroupFactorValueAssociation, the group whose recipe it itemizes. For a Sample, the arm the sample was assigned to.""", json_schema_extra = { "linkml_meta": {'comments': ['Optional on Sample: samples in an observational experiment have '
                      'none. When a sample has one and both the group and the sample '
                      'state an experiment, they must name the same one. A container '
                      'query checks that, because the schema cannot: '
                      'test_sample_and_its_treatment_group_name_the_same_experiment in '
                      'tests/test_database.py.'],
         'domain_of': ['Sample', 'TreatmentGroupFactorValueAssociation'],
         'structured_aliases': [{'literal_form': 'assigned group',
                                 'predicate': 'EXACT_SYNONYM'},
                                {'literal_form': 'arm', 'predicate': 'EXACT_SYNONYM'}]} })
    factor: str = Field(default=..., description="""The factor whose level this record states.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TreatmentGroupFactorValueAssociation']} })
    factor_value: str = Field(default=..., description="""The level of the factor as the source wrote it.""", json_schema_extra = { "linkml_meta": {'comments': ['10, 0, none and Elevated CO2 Exposure are factor values in the '
                      'examples, each as its source wrote it.',
                      'One text slot for the mockup. Splitting a parsed number and '
                      'unit from the source text, as Measurement does with raw_value '
                      'and numeric_value, can follow when real data needs it.'],
         'domain_of': ['TreatmentGroupFactorValueAssociation']} })
    unit: Optional[str] = Field(default=None, description="""The unit as a UCUM code, written in printable ASCII (for example um, not µm). Leave empty for values without a unit, such as pH. The source's own spelling stays in raw_value. UCUM is a grammar rather than a fixed list, so most units can be written even when no common code exists, and annotations in braces cover counted things ({cells}/g). When a unit cannot be written in UCUM, leave unit empty and keep the source's unit in raw_value. Many units from QUDT (used by ESS-DIVE) carry a UCUM code (qudt:ucumCode) that can go here.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:has_unit'],
         'domain_of': ['Measurement', 'TreatmentGroupFactorValueAssociation']} })

    @field_validator('unit')
    def pattern_unit(cls, v):
        pattern=re.compile(r"^[!-~]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid unit format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid unit format: {v}"
            raise ValueError(err_msg)
        return v


class Process(Identified, Thing):
    """
    A process within the BRIDGE framework, representing a sequence of actions or steps taken to achieve a specific outcome.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/process',
         'mixins': ['Identified']})

    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:description'} })
    has_inputs: Optional[list[str]] = Field(default=None, description="""The entities input to the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process'], 'exact_mappings': ['nmdc:has_input']} })
    has_outputs: Optional[list[str]] = Field(default=None, description="""The outputs produced by the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process'], 'exact_mappings': ['nmdc:has_output']} })
    process_categories: Optional[list[str]] = Field(default=None, description="""Labels representing the type of process if it falls into commonly used categories.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process']} })
    process_details: Optional[list[Attribute]] = Field(default=None, description="""Additional details about the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process']} })
    protocol_link: Optional[str] = Field(default=None, description="""A link to a document describing the protocol used in the process.""", json_schema_extra = { "linkml_meta": {'comments': ['A paper, a protocols.io entry, a lab standard operating '
                      'procedure, or, for a workflow execution, the workflow '
                      'definition it ran.',
                      'Defined on Process rather than one subclass, because data '
                      'generation runs and workflow executions follow plans too, not '
                      'only material transformations.',
                      'A fact written in the plan, the same for every execution, lives '
                      'behind this link or as process_details on one process that '
                      'covers them all, such as the growth process of a greenhouse '
                      'trial. A fact true of one execution is process_details on that '
                      'execution. What the experiment varied is never either: it is a '
                      'TreatmentGroupFactorValueAssociation in the experimental design '
                      'module.'],
         'domain_of': ['Process']} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class MaterialTransformationProcess(Process):
    """
    A process that transforms physical entities into other physical entities.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['nmdc:MaterialProcessing',
                            'basalt_schema:SampleProcessing'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/process',
         'slot_usage': {'process_categories': {'name': 'process_categories',
                                               'range': 'MaterialProcessingEnum'}}})

    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:description'} })
    has_inputs: Optional[list[str]] = Field(default=None, description="""The entities input to the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process'], 'exact_mappings': ['nmdc:has_input']} })
    has_outputs: Optional[list[str]] = Field(default=None, description="""The outputs produced by the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process'], 'exact_mappings': ['nmdc:has_output']} })
    process_categories: Optional[list[MaterialProcessingEnum]] = Field(default=None, description="""Labels representing the type of process if it falls into commonly used categories.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process']} })
    process_details: Optional[list[Attribute]] = Field(default=None, description="""Additional details about the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process']} })
    protocol_link: Optional[str] = Field(default=None, description="""A link to a document describing the protocol used in the process.""", json_schema_extra = { "linkml_meta": {'comments': ['A paper, a protocols.io entry, a lab standard operating '
                      'procedure, or, for a workflow execution, the workflow '
                      'definition it ran.',
                      'Defined on Process rather than one subclass, because data '
                      'generation runs and workflow executions follow plans too, not '
                      'only material transformations.',
                      'A fact written in the plan, the same for every execution, lives '
                      'behind this link or as process_details on one process that '
                      'covers them all, such as the growth process of a greenhouse '
                      'trial. A fact true of one execution is process_details on that '
                      'execution. What the experiment varied is never either: it is a '
                      'TreatmentGroupFactorValueAssociation in the experimental design '
                      'module.'],
         'domain_of': ['Process']} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class DataGenerationProcess(Process):
    """
    A process that generates data about physical entities.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['nmdc:DataGeneration',
                            'basalt_schema:DataGenerationActivity'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/process',
         'slot_usage': {'process_categories': {'name': 'process_categories',
                                               'range': 'DataGenerationEnum'}},
         'todos': ['how does the idea of data generation as a process relate to the '
                   'Measurement class?']})

    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:description'} })
    has_inputs: Optional[list[str]] = Field(default=None, description="""The entities input to the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process'], 'exact_mappings': ['nmdc:has_input']} })
    has_outputs: Optional[list[str]] = Field(default=None, description="""The outputs produced by the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process'], 'exact_mappings': ['nmdc:has_output']} })
    process_categories: Optional[list[DataGenerationEnum]] = Field(default=None, description="""Labels representing the type of process if it falls into commonly used categories.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process']} })
    process_details: Optional[list[Attribute]] = Field(default=None, description="""Additional details about the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process']} })
    protocol_link: Optional[str] = Field(default=None, description="""A link to a document describing the protocol used in the process.""", json_schema_extra = { "linkml_meta": {'comments': ['A paper, a protocols.io entry, a lab standard operating '
                      'procedure, or, for a workflow execution, the workflow '
                      'definition it ran.',
                      'Defined on Process rather than one subclass, because data '
                      'generation runs and workflow executions follow plans too, not '
                      'only material transformations.',
                      'A fact written in the plan, the same for every execution, lives '
                      'behind this link or as process_details on one process that '
                      'covers them all, such as the growth process of a greenhouse '
                      'trial. A fact true of one execution is process_details on that '
                      'execution. What the experiment varied is never either: it is a '
                      'TreatmentGroupFactorValueAssociation in the experimental design '
                      'module.'],
         'domain_of': ['Process']} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class DataTransformationProcess(Process):
    """
    A process that transforms data.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['nmdc:WorkflowExecution',
                            'basalt_schema:DataProcessingActivity'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/process',
         'slot_usage': {'process_categories': {'name': 'process_categories',
                                               'range': 'DataTransformationEnum'}}})

    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:description'} })
    has_inputs: Optional[list[str]] = Field(default=None, description="""The entities input to the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process'], 'exact_mappings': ['nmdc:has_input']} })
    has_outputs: Optional[list[str]] = Field(default=None, description="""The outputs produced by the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process'], 'exact_mappings': ['nmdc:has_output']} })
    process_categories: Optional[list[DataTransformationEnum]] = Field(default=None, description="""Labels representing the type of process if it falls into commonly used categories.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process']} })
    process_details: Optional[list[Attribute]] = Field(default=None, description="""Additional details about the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process']} })
    protocol_link: Optional[str] = Field(default=None, description="""A link to a document describing the protocol used in the process.""", json_schema_extra = { "linkml_meta": {'comments': ['A paper, a protocols.io entry, a lab standard operating '
                      'procedure, or, for a workflow execution, the workflow '
                      'definition it ran.',
                      'Defined on Process rather than one subclass, because data '
                      'generation runs and workflow executions follow plans too, not '
                      'only material transformations.',
                      'A fact written in the plan, the same for every execution, lives '
                      'behind this link or as process_details on one process that '
                      'covers them all, such as the growth process of a greenhouse '
                      'trial. A fact true of one execution is process_details on that '
                      'execution. What the experiment varied is never either: it is a '
                      'TreatmentGroupFactorValueAssociation in the experimental design '
                      'module.'],
         'domain_of': ['Process']} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class CrossReferenceAssociation(Thing):
    """
    An assertion that a BRIDGE record and a record in another authority identify the same or a related thing: subject_id is the BRIDGE record's CURIE, object_id is the other authority's CURIE, and predicate_id says how close the match is. One row per asserted pair, so a taxon with three GTDB counterparts has three rows.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['An association row with no id, like Measurement: subject_id, '
                      'predicate_id, object_id and object_source_version together '
                      'identify an assertion.',
                      'Rows are versioned claims, not facts on the referenced record: '
                      'object_source_version pins the release of the other authority '
                      'the row was asserted against, because authorities such as GTDB '
                      're-circumscribe taxa between releases.'],
         'exact_mappings': ['sssom:Mapping'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/cross_references',
         'structured_aliases': [{'description': 'The name SSSOM gives one of these '
                                                'rows; this class is named for its '
                                                'role in BRIDGE, so the SSSOM name '
                                                'rides as an alias.',
                                 'literal_form': 'mapping',
                                 'predicate': 'EXACT_SYNONYM'},
                                {'description': 'The dbxref shorthand (GenBank, OBO, '
                                                'Chado).',
                                 'literal_form': 'xref',
                                 'predicate': 'EXACT_SYNONYM'}]})

    subject_id: str = Field(default=..., description="""The BRIDGE-side record, as the CURIE BRIDGE stores: an NCBITaxon id such as NCBITaxon:22, or any other Identified record's id.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CrossReferenceAssociation'],
         'exact_mappings': ['sssom:subject_id'],
         'examples': [{'value': 'NCBITaxon:22'}]} })
    predicate_id: MappingPredicateEnum = Field(default=..., description="""How the subject and object correspond.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CrossReferenceAssociation'],
         'exact_mappings': ['sssom:predicate_id']} })
    object_id: str = Field(default=..., description="""The record in the other authority, as a CURIE. For GTDB the local id is the rank-prefixed taxon name, Bioregistry's gtdb form.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CrossReferenceAssociation'],
         'exact_mappings': ['sssom:object_id'],
         'examples': [{'value': 'gtdb:g__Shewanella'}]} })
    object_label: Optional[str] = Field(default=None, description="""The other authority's display name for the object, kept so the row reads without resolving the CURIE.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CrossReferenceAssociation'],
         'exact_mappings': ['sssom:object_label']} })
    object_source: Optional[str] = Field(default=None, description="""The authority the object id comes from, such as GTDB or LPSN.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CrossReferenceAssociation'],
         'exact_mappings': ['sssom:object_source']} })
    object_source_version: Optional[str] = Field(default=None, description="""The release of that authority the mapping was asserted against, such as GTDB r226: mappings are release-scoped claims.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CrossReferenceAssociation'],
         'exact_mappings': ['sssom:object_source_version'],
         'examples': [{'value': 'r226'}]} })
    mapping_justification: Optional[str] = Field(default=None, description="""How the mapping was established, as a semapv CURIE: semapv:ManualMappingCuration, semapv:LexicalMatching.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CrossReferenceAssociation'],
         'exact_mappings': ['sssom:mapping_justification'],
         'examples': [{'value': 'semapv:ManualMappingCuration'}]} })


class Dataset(Identified, Thing):
    """
    An identifiable collection of related data and metadata that can be shared or cited, whether or not it has been published.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'schema:Dataset',
         'close_mappings': ['essdive:Dataset'],
         'comments': ['The inherited id identifies the BRIDGE dataset record. A '
                      "published dataset's persistent identifier is separate because "
                      'it need not identify the BRIDGE record.',
                      'The ESS-DIVE mapping denotes a similar dataset metadata '
                      "profile, not identical validation requirements. ESS-DIVE's "
                      'required deposit fields are not enforced here; this class '
                      'requires an id and a dataset name.',
                      'Attribution, funding, licenses, publication dates, related '
                      'works, and landing and access URLs are deferred to shared '
                      'credit metadata. Until that model is integrated, Dataset has no '
                      'slots for those values.',
                      "The dataset's own persistent identifier and formatted citation "
                      'remain here because the credit metadata draft has no dedicated '
                      'equivalents. Temporal coverage remains here independently of '
                      'credit lifecycle dates.',
                      'Associations with ResearchProject records are stored separately '
                      'in DatasetResearchProjectAssociation rows, one per dataset and '
                      'project pair.',
                      'Identified measured variables are stored separately in '
                      'DatasetVariableMeasuredAssociation rows, one per dataset and '
                      'property pair. variable_measured_labels retains unmatched '
                      'free-text names.'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/dataset',
         'mixins': ['Identified'],
         'slot_usage': {'description': {'close_mappings': ['essdive:description'],
                                        'name': 'description',
                                        'recommended': True},
                        'name': {'close_mappings': ['essdive:name'],
                                 'description': 'A human-readable title for the '
                                                'dataset.',
                                 'name': 'name',
                                 'required': True}},
         'todos': ['Add a has_credit_metadata slot (range CreditMetadata) once the '
                   'credit metadata modelling on study-umbrella-modelling is merged '
                   'in.',
                   'Make the spatial_coverage_features slot have a range of '
                   'PhysicalFeature once the physical feature modeling on '
                   'physical-feature-location is merged in.',
                   'Evaluate whether the dataset-level methods summary should remain '
                   'here, be represented by CreditMetadata resource_descriptions with '
                   'type methods, or be complemented by structured process provenance.',
                   'Evaluate whether temporal_coverage_start and temporal_coverage_end '
                   'can be supported by credit_metadata. There is an event type '
                   "'coverage' for event but the Event.date seems to only be able to "
                   'take a single date.']})

    name: str = Field(default=..., description="""A human-readable title for the dataset.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'close_mappings': ['essdive:name'],
         'domain_of': ['Sample',
                       'NCBITaxon',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'TaxonName',
                       'PhysicalFeature',
                       'Actor',
                       'FundingReference',
                       'License',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive:description'],
         'domain_of': ['Sample',
                       'Strain',
                       'Genotype',
                       'Variant',
                       'PhysicalFeature',
                       'Organization',
                       'FundingReference',
                       'PermanentID',
                       'ResearchProject',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup',
                       'Process',
                       'Dataset'],
         'recommended': True,
         'slot_uri': 'schema:description'} })
    persistent_identifier: Optional[str] = Field(default=None, description="""A persistent identifier for the published dataset, such as a DOI URL. Distinct from the BRIDGE record id.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['schema:identifier', 'essdive:id'],
         'domain_of': ['Dataset']} })
    temporal_coverage_start: Optional[str] = Field(default=None, description="""Earliest time represented by the data, at the source's precision.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive:startDate'],
         'domain_of': ['Dataset'],
         'related_mappings': ['schema:startDate']} })
    temporal_coverage_end: Optional[str] = Field(default=None, description="""Latest time represented by the data, at the source's precision.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive:endDate'],
         'domain_of': ['Dataset'],
         'related_mappings': ['schema:endDate']} })
    spatial_coverage_features: Optional[list[str]] = Field(default=None, description="""Physical locations covered by the dataset.""", min_length=1, json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive:spatialCoverage'],
         'domain_of': ['Dataset'],
         'slot_uri': 'schema:spatialCoverage'} })
    keywords: Optional[list[str]] = Field(default=None, description="""Terms that support discovery of the dataset.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive:keywords'],
         'domain_of': ['Dataset'],
         'slot_uri': 'schema:keywords'} })
    variable_measured_labels: Optional[list[str]] = Field(default=None, description="""Names of measured variables as free text, when no BRIDGE property identifier exists. Use DatasetVariableMeasuredAssociation rows whenever an identifier exists.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['essdive:variableMeasured'], 'domain_of': ['Dataset']} })
    methods: Optional[str] = Field(default=None, description="""A high-level summary of methods used to collect, process, or analyze the data included in the dataset.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['schema:measurementTechnique',
                            'essdive:measurementTechnique'],
         'domain_of': ['Dataset']} })
    citation: Optional[str] = Field(default=None, description="""A formatted citation for this dataset itself.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:bibliographicCitation'} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified',
                       'Experiment',
                       'ExperimentalFactor',
                       'TreatmentGroup'],
         'slot_uri': 'schema:identifier'} })


class DatasetResearchProjectAssociation(ConfiguredBaseModel):
    """
    An association between one Dataset and one ResearchProject. A dataset can be associated with multiple projects, and a project can be associated with multiple datasets.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['This is a pure join class, so it does not inherit Thing or '
                      'Identified and has no schema-level id. The endpoint pair '
                      'uniquely identifies the association. SQL generation may add an '
                      "integer storage key in addition to the pair's uniqueness "
                      'constraint.',
                      'The association does not assert that the project produced, '
                      'funded, owns, or published the dataset. No relationship role is '
                      'recorded.',
                      'Standalone record validation checks the shape of the '
                      'references, not whether their targets exist or the pair is '
                      'unique across records. Generated SQL declares foreign keys and '
                      'a uniqueness constraint for relational loaders that enforce '
                      'them.'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/dataset',
         'unique_keys': {'dataset_research_project_pair': {'unique_key_name': 'dataset_research_project_pair',
                                                           'unique_key_slots': ['dataset',
                                                                                'research_project']}}})

    dataset: str = Field(default=..., description="""The Dataset record participating in the association.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DatasetResearchProjectAssociation',
                       'DatasetVariableMeasuredAssociation']} })
    research_project: str = Field(default=..., description="""The ResearchProject record associated with the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DatasetResearchProjectAssociation']} })


class DatasetVariableMeasuredAssociation(ConfiguredBaseModel):
    """
    An association between one Dataset and one measured variable identified by a BRIDGE property term. A dataset can represent multiple variables, and a variable can be represented in multiple datasets.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['This is a pure join class with no Thing or Identified '
                      'inheritance and no schema-level id. The endpoint pair uniquely '
                      'identifies the row. SQL generation may add an integer storage '
                      'key.',
                      'Property identifiers must be defined in '
                      'terms/bridge_property.tsv. Schema validation checks identifier '
                      'syntax; repository tests check vocabulary membership for valid '
                      'examples. Other loaders must check membership separately. There '
                      'is no property table or property foreign key.',
                      'Record validation does not check Dataset existence or pair '
                      'uniqueness across records. Generated SQL declares the Dataset '
                      'foreign key and pair uniqueness constraint for relational '
                      'loaders to enforce.'],
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/dataset',
         'unique_keys': {'dataset_variable_measured_pair': {'unique_key_name': 'dataset_variable_measured_pair',
                                                            'unique_key_slots': ['dataset',
                                                                                 'variable_measured']}}})

    dataset: str = Field(default=..., description="""The Dataset record participating in the association.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DatasetResearchProjectAssociation',
                       'DatasetVariableMeasuredAssociation']} })
    variable_measured: str = Field(default=..., description="""A measured variable represented in the associated dataset, identified by an ID defined in terms/bridge_property.tsv.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['schema:variableMeasured', 'essdive:variableMeasured'],
         'domain_of': ['DatasetVariableMeasuredAssociation']} })

    @field_validator('variable_measured')
    def pattern_variable_measured(cls, v):
        pattern=re.compile(r"^bridge_property:[a-z0-9_]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid variable_measured format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid variable_measured format: {v}"
            raise ValueError(err_msg)
        return v


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Thing.model_rebuild()
Identified.model_rebuild()
Measurable.model_rebuild()
Measurement.model_rebuild()
Sample.model_rebuild()
NCBITaxon.model_rebuild()
Strain.model_rebuild()
Genotype.model_rebuild()
Variant.model_rebuild()
TaxonName.model_rebuild()
GenotypeVariantAssociation.model_rebuild()
PhysicalFeature.model_rebuild()
Attribute.model_rebuild()
PhenotypicMeasurement.model_rebuild()
Actor.model_rebuild()
Person.model_rebuild()
Organization.model_rebuild()
SoftwareAgent.model_rebuild()
CreditMetadata.model_rebuild()
DataSource.model_rebuild()
ResourceDescription.model_rebuild()
EventDate.model_rebuild()
FundingReference.model_rebuild()
License.model_rebuild()
PermanentID.model_rebuild()
ResourceTitle.model_rebuild()
ContributorRoles.model_rebuild()
Contig.model_rebuild()
ContigCollection.model_rebuild()
SequenceFeature.model_rebuild()
AlignmentTarget.model_rebuild()
FeatureLocation.model_rebuild()
LocationPart.model_rebuild()
ResearchProject.model_rebuild()
Experiment.model_rebuild()
ExperimentalFactor.model_rebuild()
TreatmentGroup.model_rebuild()
TreatmentGroupFactorValueAssociation.model_rebuild()
Process.model_rebuild()
MaterialTransformationProcess.model_rebuild()
DataGenerationProcess.model_rebuild()
DataTransformationProcess.model_rebuild()
CrossReferenceAssociation.model_rebuild()
Dataset.model_rebuild()
DatasetResearchProjectAssociation.model_rebuild()
DatasetVariableMeasuredAssociation.model_rebuild()
