# Auto generated from bridge_central_schema.yaml by pythongen.py version: 0.0.1
# Schema: bridge-central-schema
#
# id: https://w3id.org/ber-data/bridge-central-schema
# description: The central BRIDGE schema for harmonized cross-BER data access. Defines shared base elements and composes domain modules.
# license: Apache-2.0

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)

from linkml_runtime.linkml_model.types import Boolean, Datetime, Double, Float, Integer, String, Uri, Uriorcurie
from linkml_runtime.utils.metamodelcore import Bool, URI, URIorCURIE, XSDDateTime

metamodel_version = "1.12.0"
version = None

# Namespaces
AGRO = CurieNamespace('AGRO', 'http://purl.obolibrary.org/obo/AGRO_')
BFO = CurieNamespace('BFO', 'http://purl.obolibrary.org/obo/')
COB = CurieNamespace('COB', 'http://purl.obolibrary.org/obo/COB_')
CRO = CurieNamespace('CRO', 'http://purl.obolibrary.org/obo/CRO_')
CROSSREF = CurieNamespace('Crossref', 'https://crossref.org/')
DATACITE = CurieNamespace('DataCite', 'http://purl.org/spar/datacite/')
EDAM = CurieNamespace('EDAM', 'http://edamontology.org/')
EFO = CurieNamespace('EFO', 'http://www.ebi.ac.uk/efo/EFO_')
GENO = CurieNamespace('GENO', 'http://purl.obolibrary.org/obo/GENO_')
MIXS = CurieNamespace('MIXS', 'https://w3id.org/mixs/')
NCIT = CurieNamespace('NCIT', 'http://purl.obolibrary.org/obo/NCIT_')
OBI = CurieNamespace('OBI', 'http://purl.obolibrary.org/obo/OBI_')
OSTI_ARTICLE = CurieNamespace('OSTI_ARTICLE', 'https://www.osti.gov/biblio/')
RO = CurieNamespace('RO', 'http://purl.obolibrary.org/obo/RO_')
SIO = CurieNamespace('SIO', 'http://semanticscience.org/resource/SIO_')
SO = CurieNamespace('SO', 'http://purl.obolibrary.org/obo/SO_')
STATO = CurieNamespace('STATO', 'http://purl.obolibrary.org/obo/STATO_')
TAXRANK = CurieNamespace('TAXRANK', 'http://purl.obolibrary.org/obo/TAXRANK_')
BASALT_SCHEMA = CurieNamespace('basalt_schema', 'https://emsl-computing.github.io/BASALT-Schema/elements/')
BFO = CurieNamespace('bfo', 'http://purl.obolibrary.org/obo/')
BIOLINK = CurieNamespace('biolink', 'https://w3id.org/biolink/vocab/')
BIOPORTAL = CurieNamespace('bioportal', 'https://bioportal.bioontology.org/ontologies/')
BRIDGE_CENTRAL_SCHEMA = CurieNamespace('bridge_central_schema', 'https://w3id.org/ber-data/bridge-central-schema/')
COMMONMETA = CurieNamespace('commonmeta', 'https://commonmeta.org/')
DCM = CurieNamespace('dcm', 'https://kbase.github.io/credit_engine/')
DCTERMS = CurieNamespace('dcterms', 'http://purl.org/dc/terms/')
DWC = CurieNamespace('dwc', 'http://rs.tdwg.org/dwc/terms/')
EDAM = CurieNamespace('edam', 'http://edamontology.org/')
ESSDIVE = CurieNamespace('essdive', 'https://ess-dive.github.io/essdive-linkml-schemas/elements/')
ESSDIVE_LOCATION = CurieNamespace('essdive_location', 'https://github.com/ess-dive-workspace/essdive-location-metadata/blob/main/')
FALDO = CurieNamespace('faldo', 'http://biohackathon.org/resource/faldo#')
GFF3 = CurieNamespace('gff3', 'https://github.com/The-Sequence-Ontology/Specifications/blob/master/gff3.md#')
KB_CDM = CurieNamespace('kb_cdm', 'http://kbase.github.io/cdm-schema/linkml/')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
NMDC = CurieNamespace('nmdc', 'https://w3id.org/nmdc/')
ODM2REL = CurieNamespace('odm2rel', 'http://vocabulary.odm2.org/relationshiptype/')
ODM2SFT = CurieNamespace('odm2sft', 'http://vocabulary.odm2.org/samplingfeaturetype/')
ORCID = CurieNamespace('orcid', 'https://orcid.org/')
PPEO = CurieNamespace('ppeo', 'http://purl.org/ppeo/PPEO.owl#')
PROV = CurieNamespace('prov', 'http://www.w3.org/ns/prov#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
ROR = CurieNamespace('ror', 'https://bioregistry.io/ror:')
SCHEMA = CurieNamespace('schema', 'http://schema.org/')
SIO = CurieNamespace('sio', 'http://semanticscience.org/resource/SIO_')
SKOS = CurieNamespace('skos', 'http://www.w3.org/2004/02/skos/core#')
SOSA = CurieNamespace('sosa', 'http://www.w3.org/ns/sosa/')
SSSOM = CurieNamespace('sssom', 'https://w3id.org/sssom/')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = BRIDGE_CENTRAL_SCHEMA


# Types
class PartialDateTime(String):
    """ An ISO 8601 year, year-month, date, or date-time. A date-time must carry a UTC offset or Z; a date or coarser carries none. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "PartialDateTime"
    type_model_uri = BRIDGE_CENTRAL_SCHEMA.PartialDateTime


# Class references
class IdentifiedId(URIorCURIE):
    pass


class SampleId(URIorCURIE):
    pass


class NCBITaxonId(URIorCURIE):
    pass


class StrainId(URIorCURIE):
    pass


class GenotypeId(URIorCURIE):
    pass


class VariantId(URIorCURIE):
    pass


class PhysicalFeatureId(URIorCURIE):
    pass


class ActorId(URIorCURIE):
    pass


class PersonId(ActorId):
    pass


class OrganizationId(ActorId):
    pass


class SoftwareAgentId(ActorId):
    pass


class CreditMetadataId(URIorCURIE):
    pass


class FundingReferenceId(URIorCURIE):
    pass


class PermanentIDId(URIorCURIE):
    pass


class ContigContigId(extended_str):
    pass


class ContigCollectionCollectionId(extended_str):
    pass


class SequenceFeatureFeatureId(extended_str):
    pass


class ResearchProjectId(URIorCURIE):
    pass


class ProcessId(URIorCURIE):
    pass


class MaterialTransformationProcessId(ProcessId):
    pass


class DataGenerationProcessId(ProcessId):
    pass


class DataTransformationProcessId(ProcessId):
    pass


class DatasetId(URIorCURIE):
    pass


class ExperimentId(URIorCURIE):
    pass


class ExperimentalFactorId(URIorCURIE):
    pass


class TreatmentGroupId(URIorCURIE):
    pass


class Thing(YAMLRoot):
    """
    Anything about which the schema records facts in one whole row of its own table, in a schema normalized to third
    normal form, other than a table that only joins rows of other tables.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["Thing"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:Thing"
    class_name: ClassVar[str] = "Thing"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.Thing


@dataclass(repr=False)
class Identified(YAMLRoot):
    """
    A mixin for classes whose instances each have a required, unique identifier.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["Identified"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:Identified"
    class_name: ClassVar[str] = "Identified"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.Identified

    id: Union[str, IdentifiedId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, IdentifiedId):
            self.id = IdentifiedId(self.id)

        super().__post_init__(**kwargs)


class Measurable(YAMLRoot):
    """
    A mixin for classes whose instances can be the Thing whose property a measurement reports.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["Measurable"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:Measurable"
    class_name: ClassVar[str] = "Measurable"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.Measurable


@dataclass(repr=False)
class Measurement(Thing):
    """
    A Thing that states one value of one property of one target, as reported by a source.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["Measurement"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:Measurement"
    class_name: ClassVar[str] = "Measurement"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.Measurement

    measurement_id: Optional[Union[str, URIorCURIE]] = None
    observed_property: Optional[Union[str, URIorCURIE]] = None
    property_label: Optional[str] = None
    feature_of_interest: Optional[Union[str, URIorCURIE]] = None
    raw_value: Optional[str] = None
    numeric_value: Optional[float] = None
    minimum_numeric_value: Optional[float] = None
    maximum_numeric_value: Optional[float] = None
    unit: Optional[str] = None
    unit_basis: Optional[str] = None
    coded_value: Optional[Union[str, URIorCURIE]] = None
    comparator: Optional[Union[str, "ComparatorEnum"]] = None
    statistic: Optional[Union[str, "StatisticEnum"]] = None
    standard_deviation: Optional[float] = None
    sample_size: Optional[int] = None
    value_role: Optional[Union[str, "ValueRoleEnum"]] = None
    value_qualifier: Optional[Union[str, "ValueQualifierEnum"]] = None
    missing_value_reason: Optional[Union[str, "MissingValueReasonEnum"]] = None
    measurement_method: Optional[str] = None
    instrument: Optional[str] = None
    observed_time: Optional[Union[str, PartialDateTime]] = None
    observed_start_time: Optional[Union[str, PartialDateTime]] = None
    observed_end_time: Optional[Union[str, PartialDateTime]] = None
    source_system: Optional[str] = None
    source_record_id: Optional[str] = None
    source_field: Optional[str] = None
    quality_flag: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.measurement_id is not None and not isinstance(self.measurement_id, URIorCURIE):
            self.measurement_id = URIorCURIE(self.measurement_id)

        if self.observed_property is not None and not isinstance(self.observed_property, URIorCURIE):
            self.observed_property = URIorCURIE(self.observed_property)

        if self.property_label is not None and not isinstance(self.property_label, str):
            self.property_label = str(self.property_label)

        if self.feature_of_interest is not None and not isinstance(self.feature_of_interest, URIorCURIE):
            self.feature_of_interest = URIorCURIE(self.feature_of_interest)

        if self.raw_value is not None and not isinstance(self.raw_value, str):
            self.raw_value = str(self.raw_value)

        if self.numeric_value is not None and not isinstance(self.numeric_value, float):
            self.numeric_value = float(self.numeric_value)

        if self.minimum_numeric_value is not None and not isinstance(self.minimum_numeric_value, float):
            self.minimum_numeric_value = float(self.minimum_numeric_value)

        if self.maximum_numeric_value is not None and not isinstance(self.maximum_numeric_value, float):
            self.maximum_numeric_value = float(self.maximum_numeric_value)

        if self.unit is not None and not isinstance(self.unit, str):
            self.unit = str(self.unit)

        if self.unit_basis is not None and not isinstance(self.unit_basis, str):
            self.unit_basis = str(self.unit_basis)

        if self.coded_value is not None and not isinstance(self.coded_value, URIorCURIE):
            self.coded_value = URIorCURIE(self.coded_value)

        if self.comparator is not None and not isinstance(self.comparator, ComparatorEnum):
            self.comparator = ComparatorEnum(self.comparator)

        if self.statistic is not None and not isinstance(self.statistic, StatisticEnum):
            self.statistic = StatisticEnum(self.statistic)

        if self.standard_deviation is not None and not isinstance(self.standard_deviation, float):
            self.standard_deviation = float(self.standard_deviation)

        if self.sample_size is not None and not isinstance(self.sample_size, int):
            self.sample_size = int(self.sample_size)

        if self.value_role is not None and not isinstance(self.value_role, ValueRoleEnum):
            self.value_role = ValueRoleEnum(self.value_role)

        if self.value_qualifier is not None and not isinstance(self.value_qualifier, ValueQualifierEnum):
            self.value_qualifier = ValueQualifierEnum(self.value_qualifier)

        if self.missing_value_reason is not None and not isinstance(self.missing_value_reason, MissingValueReasonEnum):
            self.missing_value_reason = MissingValueReasonEnum(self.missing_value_reason)

        if self.measurement_method is not None and not isinstance(self.measurement_method, str):
            self.measurement_method = str(self.measurement_method)

        if self.instrument is not None and not isinstance(self.instrument, str):
            self.instrument = str(self.instrument)

        if self.observed_time is not None and not isinstance(self.observed_time, PartialDateTime):
            self.observed_time = PartialDateTime(self.observed_time)

        if self.observed_start_time is not None and not isinstance(self.observed_start_time, PartialDateTime):
            self.observed_start_time = PartialDateTime(self.observed_start_time)

        if self.observed_end_time is not None and not isinstance(self.observed_end_time, PartialDateTime):
            self.observed_end_time = PartialDateTime(self.observed_end_time)

        if self.source_system is not None and not isinstance(self.source_system, str):
            self.source_system = str(self.source_system)

        if self.source_record_id is not None and not isinstance(self.source_record_id, str):
            self.source_record_id = str(self.source_record_id)

        if self.source_field is not None and not isinstance(self.source_field, str):
            self.source_field = str(self.source_field)

        if self.quality_flag is not None and not isinstance(self.quality_flag, str):
            self.quality_flag = str(self.quality_flag)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Sample(Thing):
    """
    A material entity that is part of a target or a member of a population, and that was selected or collected so that
    what is learned from it can be generalized to that target or population.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["Sample"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:Sample"
    class_name: ClassVar[str] = "Sample"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.Sample

    id: Union[str, SampleId] = None
    name: Optional[str] = None
    description: Optional[str] = None
    derived_from_samples: Optional[Union[Union[str, SampleId], list[Union[str, SampleId]]]] = empty_list()
    sample_of: Optional[Union[str, URIorCURIE]] = None
    part_of_experiment: Optional[Union[str, ExperimentId]] = None
    treatment_group: Optional[Union[str, TreatmentGroupId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SampleId):
            self.id = SampleId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if not isinstance(self.derived_from_samples, list):
            self.derived_from_samples = [self.derived_from_samples] if self.derived_from_samples is not None else []
        self.derived_from_samples = [v if isinstance(v, SampleId) else SampleId(v) for v in self.derived_from_samples]

        if self.sample_of is not None and not isinstance(self.sample_of, URIorCURIE):
            self.sample_of = URIorCURIE(self.sample_of)

        if self.part_of_experiment is not None and not isinstance(self.part_of_experiment, ExperimentId):
            self.part_of_experiment = ExperimentId(self.part_of_experiment)

        if self.treatment_group is not None and not isinstance(self.treatment_group, TreatmentGroupId):
            self.treatment_group = TreatmentGroupId(self.treatment_group)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class NCBITaxon(Thing):
    """
    An entry in the NCBI Taxonomy: the reference identity shared by everything classified under it, such as its
    scientific name, rank and common names. It records what does not change when an individual is mutated, bred or
    modified. Line-level identity is a Strain, and the material individual is a Sample.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["NCBITaxon"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:NCBITaxon"
    class_name: ClassVar[str] = "NCBITaxon"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.NCBITaxon

    id: Union[str, NCBITaxonId] = None
    name: Optional[str] = None
    taxon_rank: Optional[Union[str, "TaxonRankEnum"]] = None
    common_names: Optional[Union[str, list[str]]] = empty_list()
    parent_taxon: Optional[Union[str, NCBITaxonId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, NCBITaxonId):
            self.id = NCBITaxonId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.taxon_rank is not None and not isinstance(self.taxon_rank, TaxonRankEnum):
            self.taxon_rank = TaxonRankEnum(self.taxon_rank)

        if not isinstance(self.common_names, list):
            self.common_names = [self.common_names] if self.common_names is not None else []
        self.common_names = [v if isinstance(v, str) else str(v) for v in self.common_names]

        if self.parent_taxon is not None and not isinstance(self.parent_taxon, NCBITaxonId):
            self.parent_taxon = NCBITaxonId(self.parent_taxon)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Strain(Thing):
    """
    A named genetic line of organisms within one taxon, maintained and propagated as a unit of genetic identity: a
    microbial strain or isolate, a plant germplasm accession or cultivar, or an animal breed or stock. Deriving a line
    by breeding, mutagenesis, engineering or isolation creates a new Strain; the taxon it is classified_as stays the
    same.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["Strain"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:Strain"
    class_name: ClassVar[str] = "Strain"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.Strain

    id: Union[str, StrainId] = None
    classified_as: Union[str, NCBITaxonId] = None
    name: Optional[str] = None
    description: Optional[str] = None
    derived_from_strains: Optional[Union[Union[str, StrainId], list[Union[str, StrainId]]]] = empty_list()
    alternative_names: Optional[Union[str, list[str]]] = empty_list()
    source_accessions: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    reference_publications: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, StrainId):
            self.id = StrainId(self.id)

        if self._is_empty(self.classified_as):
            self.MissingRequiredField("classified_as")
        if not isinstance(self.classified_as, NCBITaxonId):
            self.classified_as = NCBITaxonId(self.classified_as)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if not isinstance(self.derived_from_strains, list):
            self.derived_from_strains = [self.derived_from_strains] if self.derived_from_strains is not None else []
        self.derived_from_strains = [v if isinstance(v, StrainId) else StrainId(v) for v in self.derived_from_strains]

        if not isinstance(self.alternative_names, list):
            self.alternative_names = [self.alternative_names] if self.alternative_names is not None else []
        self.alternative_names = [v if isinstance(v, str) else str(v) for v in self.alternative_names]

        if not isinstance(self.source_accessions, list):
            self.source_accessions = [self.source_accessions] if self.source_accessions is not None else []
        self.source_accessions = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.source_accessions]

        if not isinstance(self.reference_publications, list):
            self.reference_publications = [self.reference_publications] if self.reference_publications is not None else []
        self.reference_publications = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.reference_publications]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Genotype(Thing):
    """
    Information about the genetic makeup of a line: a genomic background plus the variations known relative to it. A
    Genotype is a description, not material. The line it describes is a Strain, named by genotype_of_strains; the
    material individuals are Samples, which point sample_of at the Strain or taxon, never at a Genotype.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["Genotype"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:Genotype"
    class_name: ClassVar[str] = "Genotype"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.Genotype

    id: Union[str, GenotypeId] = None
    name: Optional[str] = None
    description: Optional[str] = None
    genotype_of_strains: Optional[Union[Union[str, StrainId], list[Union[str, StrainId]]]] = empty_list()
    genomic_background: Optional[Union[str, StrainId]] = None
    reference_publications: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, GenotypeId):
            self.id = GenotypeId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if not isinstance(self.genotype_of_strains, list):
            self.genotype_of_strains = [self.genotype_of_strains] if self.genotype_of_strains is not None else []
        self.genotype_of_strains = [v if isinstance(v, StrainId) else StrainId(v) for v in self.genotype_of_strains]

        if self.genomic_background is not None and not isinstance(self.genomic_background, StrainId):
            self.genomic_background = StrainId(self.genomic_background)

        if not isinstance(self.reference_publications, list):
            self.reference_publications = [self.reference_publications] if self.reference_publications is not None else []
        self.reference_publications = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.reference_publications]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Variant(Thing):
    """
    One sequence variant as a VCF data line describes it: a chromosome, a 1-based position, a reference allele and one
    alternate allele, relative to a named reference assembly. A multi-allelic VCF line decomposes into one Variant
    record per alternate allele.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["Variant"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:Variant"
    class_name: ClassVar[str] = "Variant"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.Variant

    id: Union[str, VariantId] = None
    name: Optional[str] = None
    description: Optional[str] = None
    chromosome: Optional[str] = None
    position: Optional[int] = None
    reference_allele: Optional[str] = None
    alternate_allele: Optional[str] = None
    reference_assembly: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, VariantId):
            self.id = VariantId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.chromosome is not None and not isinstance(self.chromosome, str):
            self.chromosome = str(self.chromosome)

        if self.position is not None and not isinstance(self.position, int):
            self.position = int(self.position)

        if self.reference_allele is not None and not isinstance(self.reference_allele, str):
            self.reference_allele = str(self.reference_allele)

        if self.alternate_allele is not None and not isinstance(self.alternate_allele, str):
            self.alternate_allele = str(self.alternate_allele)

        if self.reference_assembly is not None and not isinstance(self.reference_assembly, str):
            self.reference_assembly = str(self.reference_assembly)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TaxonName(Thing):
    """
    One name of an NCBITaxon record with its name class, as one row of NCBI's names.dmp: Populus trichocarpa has a
    scientific name, a synonym, a common name, a genbank common name and two authority names.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["TaxonName"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:TaxonName"
    class_name: ClassVar[str] = "TaxonName"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.TaxonName

    taxon: Union[str, NCBITaxonId] = None
    name: str = None
    name_class: Union[str, "TaxonNameClassEnum"] = None
    unique_name: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.taxon):
            self.MissingRequiredField("taxon")
        if not isinstance(self.taxon, NCBITaxonId):
            self.taxon = NCBITaxonId(self.taxon)

        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, str):
            self.name = str(self.name)

        if self._is_empty(self.name_class):
            self.MissingRequiredField("name_class")
        if not isinstance(self.name_class, TaxonNameClassEnum):
            self.name_class = TaxonNameClassEnum(self.name_class)

        if self.unique_name is not None and not isinstance(self.unique_name, str):
            self.unique_name = str(self.unique_name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GenotypeVariantAssociation(Thing):
    """
    The association between a Genotype and one Variant: the genotype carries the variant's alternate allele with the
    stated zygosity, which is what one VCF GT call records. A genotype's set of GenotypeVariantAssociation rows is its
    variation complement.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["GenotypeVariantAssociation"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:GenotypeVariantAssociation"
    class_name: ClassVar[str] = "GenotypeVariantAssociation"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.GenotypeVariantAssociation

    genotype: Union[str, GenotypeId] = None
    variant: Union[str, VariantId] = None
    zygosity: Optional[Union[str, "ZygosityEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.genotype):
            self.MissingRequiredField("genotype")
        if not isinstance(self.genotype, GenotypeId):
            self.genotype = GenotypeId(self.genotype)

        if self._is_empty(self.variant):
            self.MissingRequiredField("variant")
        if not isinstance(self.variant, VariantId):
            self.variant = VariantId(self.variant)

        if self.zygosity is not None and not isinstance(self.zygosity, ZygosityEnum):
            self.zygosity = ZygosityEnum(self.zygosity)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PhysicalFeature(Thing):
    """
    An identifiable place or environmental feature where a property may be observed or measured, or which organizes
    smaller physical features. A plot, point, stream reach, tower, or modeled location can be a physical feature. A
    sample, sensor, or organism at a place has its own identity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["PhysicalFeature"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:PhysicalFeature"
    class_name: ClassVar[str] = "PhysicalFeature"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.PhysicalFeature

    id: Union[str, PhysicalFeatureId] = None
    name: str = None
    description: str = None
    source_location_id: Optional[str] = None
    physical_feature_type: Optional[str] = None
    physical_feature_shape: Optional[Union[str, "FeatureShapeEnum"]] = None
    parent_physical_feature: Optional[Union[str, PhysicalFeatureId]] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    alt_coordinate_x: Optional[float] = None
    alt_coordinate_y: Optional[float] = None
    alt_coordinate_reference_system: Optional[str] = None
    alt_coordinate_unit: Optional[Union[str, "AltCoordinateUnitEnum"]] = None
    location_confidence: Optional[Union[str, "LocationConfidenceEnum"]] = None
    location_coordinates: Optional[str] = None
    location_accuracy: Optional[str] = None
    elevation: Optional[float] = None
    elevation_datum: Optional[Union[str, "ElevationDatumEnum"]] = None
    vertical_position: Optional[float] = None
    vertical_position_bottom: Optional[float] = None
    vertical_position_top: Optional[float] = None
    vertical_position_reference: Optional[Union[str, "VerticalPositionReferenceEnum"]] = None
    location_alias: Optional[str] = None
    coordinate_measurement_method: Optional[str] = None
    location_information_source: Optional[str] = None
    location_supplemental_file_name: Optional[str] = None
    additional_details: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PhysicalFeatureId):
            self.id = PhysicalFeatureId(self.id)

        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, str):
            self.name = str(self.name)

        if self._is_empty(self.description):
            self.MissingRequiredField("description")
        if not isinstance(self.description, str):
            self.description = str(self.description)

        if self.source_location_id is not None and not isinstance(self.source_location_id, str):
            self.source_location_id = str(self.source_location_id)

        if self.physical_feature_type is not None and not isinstance(self.physical_feature_type, str):
            self.physical_feature_type = str(self.physical_feature_type)

        if self.physical_feature_shape is not None and not isinstance(self.physical_feature_shape, FeatureShapeEnum):
            self.physical_feature_shape = FeatureShapeEnum(self.physical_feature_shape)

        if self.parent_physical_feature is not None and not isinstance(self.parent_physical_feature, PhysicalFeatureId):
            self.parent_physical_feature = PhysicalFeatureId(self.parent_physical_feature)

        if self.latitude is not None and not isinstance(self.latitude, float):
            self.latitude = float(self.latitude)

        if self.longitude is not None and not isinstance(self.longitude, float):
            self.longitude = float(self.longitude)

        if self.alt_coordinate_x is not None and not isinstance(self.alt_coordinate_x, float):
            self.alt_coordinate_x = float(self.alt_coordinate_x)

        if self.alt_coordinate_y is not None and not isinstance(self.alt_coordinate_y, float):
            self.alt_coordinate_y = float(self.alt_coordinate_y)

        if self.alt_coordinate_reference_system is not None and not isinstance(self.alt_coordinate_reference_system, str):
            self.alt_coordinate_reference_system = str(self.alt_coordinate_reference_system)

        if self.alt_coordinate_unit is not None and not isinstance(self.alt_coordinate_unit, AltCoordinateUnitEnum):
            self.alt_coordinate_unit = AltCoordinateUnitEnum(self.alt_coordinate_unit)

        if self.location_confidence is not None and not isinstance(self.location_confidence, LocationConfidenceEnum):
            self.location_confidence = LocationConfidenceEnum(self.location_confidence)

        if self.location_coordinates is not None and not isinstance(self.location_coordinates, str):
            self.location_coordinates = str(self.location_coordinates)

        if self.location_accuracy is not None and not isinstance(self.location_accuracy, str):
            self.location_accuracy = str(self.location_accuracy)

        if self.elevation is not None and not isinstance(self.elevation, float):
            self.elevation = float(self.elevation)

        if self.elevation_datum is not None and not isinstance(self.elevation_datum, ElevationDatumEnum):
            self.elevation_datum = ElevationDatumEnum(self.elevation_datum)

        if self.vertical_position is not None and not isinstance(self.vertical_position, float):
            self.vertical_position = float(self.vertical_position)

        if self.vertical_position_bottom is not None and not isinstance(self.vertical_position_bottom, float):
            self.vertical_position_bottom = float(self.vertical_position_bottom)

        if self.vertical_position_top is not None and not isinstance(self.vertical_position_top, float):
            self.vertical_position_top = float(self.vertical_position_top)

        if self.vertical_position_reference is not None and not isinstance(self.vertical_position_reference, VerticalPositionReferenceEnum):
            self.vertical_position_reference = VerticalPositionReferenceEnum(self.vertical_position_reference)

        if self.location_alias is not None and not isinstance(self.location_alias, str):
            self.location_alias = str(self.location_alias)

        if self.coordinate_measurement_method is not None and not isinstance(self.coordinate_measurement_method, str):
            self.coordinate_measurement_method = str(self.coordinate_measurement_method)

        if self.location_information_source is not None and not isinstance(self.location_information_source, str):
            self.location_information_source = str(self.location_information_source)

        if self.location_supplemental_file_name is not None and not isinstance(self.location_supplemental_file_name, str):
            self.location_supplemental_file_name = str(self.location_supplemental_file_name)

        if self.additional_details is not None and not isinstance(self.additional_details, str):
            self.additional_details = str(self.additional_details)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Attribute(YAMLRoot):
    """
    One named value attached to a record by a consuming model.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["Attribute"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:Attribute"
    class_name: ClassVar[str] = "Attribute"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.Attribute

    key: str = None
    value: str = None
    feature_of_interest: Optional[Union[str, URIorCURIE]] = None
    attribute_cv_id: Optional[Union[str, URIorCURIE]] = None
    numeric_value: Optional[float] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.key):
            self.MissingRequiredField("key")
        if not isinstance(self.key, str):
            self.key = str(self.key)

        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, str):
            self.value = str(self.value)

        if self.feature_of_interest is not None and not isinstance(self.feature_of_interest, URIorCURIE):
            self.feature_of_interest = URIorCURIE(self.feature_of_interest)

        if self.attribute_cv_id is not None and not isinstance(self.attribute_cv_id, URIorCURIE):
            self.attribute_cv_id = URIorCURIE(self.attribute_cv_id)

        if self.numeric_value is not None and not isinstance(self.numeric_value, float):
            self.numeric_value = float(self.numeric_value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PhenotypicMeasurement(Measurement):
    """
    A measurement of an observable characteristic of an organism: a plant's shoot area, an isolate's growth
    temperature range. The trait is one pre-composed term (trait_term) or an entity plus characteristic pair
    (trait_entity_term + trait_characteristic_term); at least one of trait_term or trait_entity_term is required. The
    value, method, time, target and provenance slots are inherited from Measurement.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["PhenotypicMeasurement"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:PhenotypicMeasurement"
    class_name: ClassVar[str] = "PhenotypicMeasurement"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.PhenotypicMeasurement

    trait_term: Optional[Union[str, URIorCURIE]] = None
    trait_entity_term: Optional[Union[str, URIorCURIE]] = None
    trait_characteristic_term: Optional[Union[str, URIorCURIE]] = None
    coded_value: Optional[Union[str, URIorCURIE]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.trait_term is not None and not isinstance(self.trait_term, URIorCURIE):
            self.trait_term = URIorCURIE(self.trait_term)

        if self.trait_entity_term is not None and not isinstance(self.trait_entity_term, URIorCURIE):
            self.trait_entity_term = URIorCURIE(self.trait_entity_term)

        if self.trait_characteristic_term is not None and not isinstance(self.trait_characteristic_term, URIorCURIE):
            self.trait_characteristic_term = URIorCURIE(self.trait_characteristic_term)

        if self.coded_value is not None and not isinstance(self.coded_value, URIorCURIE):
            self.coded_value = URIorCURIE(self.coded_value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Actor(Thing):
    """
    An actor that bears responsibility for an activity, for the existence of an entity, or for another actor's
    activity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["Actor"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:Actor"
    class_name: ClassVar[str] = "Actor"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.Actor

    id: Union[str, ActorId] = None
    name: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ActorId):
            self.id = ActorId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Person(Actor):
    """
    An individual, independent of any study or role they hold on one.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["Person"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:Person"
    class_name: ClassVar[str] = "Person"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.Person

    id: Union[str, PersonId] = None
    email: Optional[str] = None
    orcid: Optional[Union[str, URIorCURIE]] = None
    affiliations: Optional[Union[Union[str, OrganizationId], list[Union[str, OrganizationId]]]] = empty_list()
    name: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PersonId):
            self.id = PersonId(self.id)

        if self.email is not None and not isinstance(self.email, str):
            self.email = str(self.email)

        if self.orcid is not None and not isinstance(self.orcid, URIorCURIE):
            self.orcid = URIorCURIE(self.orcid)

        if not isinstance(self.affiliations, list):
            self.affiliations = [self.affiliations] if self.affiliations is not None else []
        self.affiliations = [v if isinstance(v, OrganizationId) else OrganizationId(v) for v in self.affiliations]

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Organization(Actor):
    """
    A social or legal institution, such as a company or consortium.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["Organization"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:Organization"
    class_name: ClassVar[str] = "Organization"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.Organization

    id: Union[str, OrganizationId] = None
    organization_id: Optional[Union[str, URIorCURIE]] = None
    description: Optional[str] = None
    name: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, OrganizationId):
            self.id = OrganizationId(self.id)

        if self.organization_id is not None and not isinstance(self.organization_id, URIorCURIE):
            self.organization_id = URIorCURIE(self.organization_id)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SoftwareAgent(Actor):
    """
    A computer program which acts on behalf of a user or another program.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["SoftwareAgent"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:SoftwareAgent"
    class_name: ClassVar[str] = "SoftwareAgent"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.SoftwareAgent

    id: Union[str, SoftwareAgentId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SoftwareAgentId):
            self.id = SoftwareAgentId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CreditMetadata(YAMLRoot):
    """
    Credit (citation) metadata for a creditable resource, such as a ResearchProject or Dataset, adapted from
    kbase/credit_engine's CreditMetadata class.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["CreditMetadata"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:CreditMetadata"
    class_name: ClassVar[str] = "CreditMetadata"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.CreditMetadata

    id: Union[str, CreditMetadataId] = None
    resource_type: Union[str, "ResourceType"] = None
    titles: Union[Union[dict, "ResourceTitle"], list[Union[dict, "ResourceTitle"]]] = None
    credit_metadata_schema_version: str = None
    saved_by: str = None
    credit_added_timestamp: int = None
    comments: Optional[Union[str, list[str]]] = empty_list()
    content_urls: Optional[Union[Union[str, URI], list[Union[str, URI]]]] = empty_list()
    event_dates: Optional[Union[Union[dict, "EventDate"], list[Union[dict, "EventDate"]]]] = empty_list()
    resource_descriptions: Optional[Union[Union[dict, "ResourceDescription"], list[Union[dict, "ResourceDescription"]]]] = empty_list()
    funding_references: Optional[Union[dict[Union[str, FundingReferenceId], Union[dict, "FundingReference"]], list[Union[dict, "FundingReference"]]]] = empty_dict()
    language: Optional[str] = None
    licenses: Optional[Union[Union[dict, "License"], list[Union[dict, "License"]]]] = empty_list()
    publisher: Optional[Union[str, OrganizationId]] = None
    related_identifiers: Optional[Union[dict[Union[str, PermanentIDId], Union[dict, "PermanentID"]], list[Union[dict, "PermanentID"]]]] = empty_dict()
    resource_url: Optional[Union[str, URI]] = None
    version: Optional[str] = None
    credit_metadata_sources: Optional[Union[Union[dict, "DataSource"], list[Union[dict, "DataSource"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CreditMetadataId):
            self.id = CreditMetadataId(self.id)

        if self._is_empty(self.resource_type):
            self.MissingRequiredField("resource_type")
        if not isinstance(self.resource_type, ResourceType):
            self.resource_type = ResourceType(self.resource_type)

        if self._is_empty(self.titles):
            self.MissingRequiredField("titles")
        self._normalize_inlined_as_list(slot_name="titles", slot_type=ResourceTitle, key_name="title", keyed=False)

        if self._is_empty(self.credit_metadata_schema_version):
            self.MissingRequiredField("credit_metadata_schema_version")
        if not isinstance(self.credit_metadata_schema_version, str):
            self.credit_metadata_schema_version = str(self.credit_metadata_schema_version)

        if self._is_empty(self.saved_by):
            self.MissingRequiredField("saved_by")
        if not isinstance(self.saved_by, str):
            self.saved_by = str(self.saved_by)

        if self._is_empty(self.credit_added_timestamp):
            self.MissingRequiredField("credit_added_timestamp")
        if not isinstance(self.credit_added_timestamp, int):
            self.credit_added_timestamp = int(self.credit_added_timestamp)

        if not isinstance(self.comments, list):
            self.comments = [self.comments] if self.comments is not None else []
        self.comments = [v if isinstance(v, str) else str(v) for v in self.comments]

        if not isinstance(self.content_urls, list):
            self.content_urls = [self.content_urls] if self.content_urls is not None else []
        self.content_urls = [v if isinstance(v, URI) else URI(v) for v in self.content_urls]

        self._normalize_inlined_as_list(slot_name="event_dates", slot_type=EventDate, key_name="date", keyed=False)

        self._normalize_inlined_as_list(slot_name="resource_descriptions", slot_type=ResourceDescription, key_name="description_text", keyed=False)

        self._normalize_inlined_as_list(slot_name="funding_references", slot_type=FundingReference, key_name="id", keyed=True)

        if self.language is not None and not isinstance(self.language, str):
            self.language = str(self.language)

        if not isinstance(self.licenses, list):
            self.licenses = [self.licenses] if self.licenses is not None else []
        self.licenses = [v if isinstance(v, License) else License(**as_dict(v)) for v in self.licenses]

        if self.publisher is not None and not isinstance(self.publisher, OrganizationId):
            self.publisher = OrganizationId(self.publisher)

        self._normalize_inlined_as_list(slot_name="related_identifiers", slot_type=PermanentID, key_name="id", keyed=True)

        if self.resource_url is not None and not isinstance(self.resource_url, URI):
            self.resource_url = URI(self.resource_url)

        if self.version is not None and not isinstance(self.version, str):
            self.version = str(self.version)

        self._normalize_inlined_as_list(slot_name="credit_metadata_sources", slot_type=DataSource, key_name="access_timestamp", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DataSource(YAMLRoot):
    """
    Source of any kind of data.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["DataSource"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:DataSource"
    class_name: ClassVar[str] = "DataSource"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.DataSource

    access_timestamp: int = None
    source_data_updated: Optional[Union[str, XSDDateTime]] = None
    source_name: Optional[str] = None
    source_url: Optional[Union[str, URIorCURIE]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.access_timestamp):
            self.MissingRequiredField("access_timestamp")
        if not isinstance(self.access_timestamp, int):
            self.access_timestamp = int(self.access_timestamp)

        if self.source_data_updated is not None and not isinstance(self.source_data_updated, XSDDateTime):
            self.source_data_updated = XSDDateTime(self.source_data_updated)

        if self.source_name is not None and not isinstance(self.source_name, str):
            self.source_name = str(self.source_name)

        if self.source_url is not None and not isinstance(self.source_url, URIorCURIE):
            self.source_url = URIorCURIE(self.source_url)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ResourceDescription(YAMLRoot):
    """
    Textual information about the resource being represented.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["ResourceDescription"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:ResourceDescription"
    class_name: ClassVar[str] = "ResourceDescription"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.ResourceDescription

    description_text: str = None
    description_type: Optional[Union[str, "DescriptionType"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.description_text):
            self.MissingRequiredField("description_text")
        if not isinstance(self.description_text, str):
            self.description_text = str(self.description_text)

        if self.description_type is not None and not isinstance(self.description_type, DescriptionType):
            self.description_type = DescriptionType(self.description_type)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class EventDate(YAMLRoot):
    """
    Represents an event in the lifecycle of a resource and the date it occurred on. See DataCite's documentation on
    date events for more information:
    https://support.datacite.org/docs/datacite-metadata-schema-v44-recommended-and-optional-properties#8-date
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["EventDate"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:EventDate"
    class_name: ClassVar[str] = "EventDate"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.EventDate

    date: str = None
    event: Union[str, "EventType"] = None
    event_information: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.date):
            self.MissingRequiredField("date")
        if not isinstance(self.date, str):
            self.date = str(self.date)

        if self._is_empty(self.event):
            self.MissingRequiredField("event")
        if not isinstance(self.event, EventType):
            self.event = EventType(self.event)

        if self.event_information is not None and not isinstance(self.event_information, str):
            self.event_information = str(self.event_information)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FundingReference(YAMLRoot):
    """
    A funding source for the creditable resource, including the name of the funder and the grant, award, or contract
    number.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = SCHEMA["MonetaryGrant"]
    class_class_curie: ClassVar[str] = "schema:MonetaryGrant"
    class_name: ClassVar[str] = "FundingReference"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.FundingReference

    id: Union[str, FundingReferenceId] = None
    name: Optional[str] = None
    description: Optional[str] = None
    funder: Optional[Union[str, OrganizationId]] = None
    grant_id: Optional[str] = None
    grant_title: Optional[str] = None
    grant_url: Optional[Union[str, URIorCURIE]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FundingReferenceId):
            self.id = FundingReferenceId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.funder is not None and not isinstance(self.funder, OrganizationId):
            self.funder = OrganizationId(self.funder)

        if self.grant_id is not None and not isinstance(self.grant_id, str):
            self.grant_id = str(self.grant_id)

        if self.grant_title is not None and not isinstance(self.grant_title, str):
            self.grant_title = str(self.grant_title)

        if self.grant_url is not None and not isinstance(self.grant_url, URIorCURIE):
            self.grant_url = URIorCURIE(self.grant_url)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class License(YAMLRoot):
    """
    License or rights information for the resource. One (or more) of 'license_id', 'license_url', or 'name' is
    required.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["License"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:License"
    class_name: ClassVar[str] = "License"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.License

    license_id: Optional[str] = None
    license_url: Optional[Union[str, URI]] = None
    name: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.license_id is not None and not isinstance(self.license_id, str):
            self.license_id = str(self.license_id)

        if self.license_url is not None and not isinstance(self.license_url, URI):
            self.license_url = URI(self.license_url)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PermanentID(YAMLRoot):
    """
    Represents a persistent unique identifier for an entity and its relationship to some other entity, e.g. a related
    dataset, publication, or award referenced from a CreditMetadata record.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["PermanentID"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:PermanentID"
    class_name: ClassVar[str] = "PermanentID"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.PermanentID

    id: Union[str, PermanentIDId] = None
    description: Optional[str] = None
    relationship_type: Optional[Union[str, "ResourceRelationshipType"]] = None
    relationship_type_information: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PermanentIDId):
            self.id = PermanentIDId(self.id)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.relationship_type is not None and not isinstance(self.relationship_type, ResourceRelationshipType):
            self.relationship_type = ResourceRelationshipType(self.relationship_type)

        if self.relationship_type_information is not None and not isinstance(self.relationship_type_information, str):
            self.relationship_type_information = str(self.relationship_type_information)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ResourceTitle(YAMLRoot):
    """
    Represents the title or name of a resource, the type of that title, and the language used (if appropriate).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["ResourceTitle"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:ResourceTitle"
    class_name: ClassVar[str] = "ResourceTitle"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.ResourceTitle

    title: str = None
    title_type: Optional[Union[str, "TitleType"]] = None
    language: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.title):
            self.MissingRequiredField("title")
        if not isinstance(self.title, str):
            self.title = str(self.title)

        if self.title_type is not None and not isinstance(self.title_type, TitleType):
            self.title_type = TitleType(self.title_type)

        if self.language is not None and not isinstance(self.language, str):
            self.language = str(self.language)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ContributorRoles(YAMLRoot):
    """
    This class supports binding an Actor (Person, Organization, SoftwareAgent) to a CreditMetadata instance with a
    CRediT Contributor Role. An Actor can appear more than once on the same CreditMetadata record with different
    roles.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Association"]
    class_class_curie: ClassVar[str] = "prov:Association"
    class_name: ClassVar[str] = "ContributorRoles"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.ContributorRoles

    applies_to_actor: Union[str, PersonId, OrganizationId, SoftwareAgentId] = None
    applies_to_credit_metadata: Union[str, CreditMetadataId] = None
    applied_roles: Union[Union[str, "CreditEnum"], list[Union[str, "CreditEnum"]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.applies_to_actor):
            self.MissingRequiredField("applies_to_actor")
        if not isinstance(self.applies_to_actor, (PersonId, OrganizationId, SoftwareAgentId)):
            value = self.applies_to_actor
            for _coerce in (lambda: PersonId(value), lambda: OrganizationId(value), lambda: SoftwareAgentId(value)):
                try:
                    self.applies_to_actor = _coerce()
                    break
                except (ValueError, TypeError):
                    continue
            else:
                raise ValueError(f"None of the candidate types Union[PersonId, OrganizationId, SoftwareAgentId] could be constructed from {value!r} for slot applies_to_actor")

        if self._is_empty(self.applies_to_credit_metadata):
            self.MissingRequiredField("applies_to_credit_metadata")
        if not isinstance(self.applies_to_credit_metadata, CreditMetadataId):
            self.applies_to_credit_metadata = CreditMetadataId(self.applies_to_credit_metadata)

        if self._is_empty(self.applied_roles):
            self.MissingRequiredField("applied_roles")
        if not isinstance(self.applied_roles, list):
            self.applied_roles = [self.applied_roles] if self.applied_roles is not None else []
        self.applied_roles = [v if isinstance(v, CreditEnum) else CreditEnum(v) for v in self.applied_roles]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Contig(YAMLRoot):
    """
    A reference sequence, chromosome, scaffold, or contig that features are located on.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["Contig"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:Contig"
    class_name: ClassVar[str] = "Contig"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.Contig

    contig_id: Union[str, ContigContigId] = None
    member_of_contig_collections: Optional[Union[Union[str, ContigCollectionCollectionId], list[Union[str, ContigCollectionCollectionId]]]] = empty_list()
    length_bp: Optional[int] = None
    topology: Optional[Union[str, "TopologyEnum"]] = None
    translation_table: Optional[int] = None
    taxonomic_lineage_names: Optional[Union[str, list[str]]] = empty_list()
    lineage_confidence: Optional[float] = None
    lineage_gene_count: Optional[int] = None
    lineage_was_generated_by: Optional[Union[str, URIorCURIE]] = None
    was_generated_by: Optional[Union[str, URIorCURIE]] = None
    source_files: Optional[Union[Union[str, URI], list[Union[str, URI]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.contig_id):
            self.MissingRequiredField("contig_id")
        if not isinstance(self.contig_id, ContigContigId):
            self.contig_id = ContigContigId(self.contig_id)

        if not isinstance(self.member_of_contig_collections, list):
            self.member_of_contig_collections = [self.member_of_contig_collections] if self.member_of_contig_collections is not None else []
        self.member_of_contig_collections = [v if isinstance(v, ContigCollectionCollectionId) else ContigCollectionCollectionId(v) for v in self.member_of_contig_collections]

        if self.length_bp is not None and not isinstance(self.length_bp, int):
            self.length_bp = int(self.length_bp)

        if self.topology is not None and not isinstance(self.topology, TopologyEnum):
            self.topology = TopologyEnum(self.topology)

        if self.translation_table is not None and not isinstance(self.translation_table, int):
            self.translation_table = int(self.translation_table)

        if not isinstance(self.taxonomic_lineage_names, list):
            self.taxonomic_lineage_names = [self.taxonomic_lineage_names] if self.taxonomic_lineage_names is not None else []
        self.taxonomic_lineage_names = [v if isinstance(v, str) else str(v) for v in self.taxonomic_lineage_names]

        if self.lineage_confidence is not None and not isinstance(self.lineage_confidence, float):
            self.lineage_confidence = float(self.lineage_confidence)

        if self.lineage_gene_count is not None and not isinstance(self.lineage_gene_count, int):
            self.lineage_gene_count = int(self.lineage_gene_count)

        if self.lineage_was_generated_by is not None and not isinstance(self.lineage_was_generated_by, URIorCURIE):
            self.lineage_was_generated_by = URIorCURIE(self.lineage_was_generated_by)

        if self.was_generated_by is not None and not isinstance(self.was_generated_by, URIorCURIE):
            self.was_generated_by = URIorCURIE(self.was_generated_by)

        if not isinstance(self.source_files, list):
            self.source_files = [self.source_files] if self.source_files is not None else []
        self.source_files = [v if isinstance(v, URI) else URI(v) for v in self.source_files]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ContigCollection(YAMLRoot):
    """
    A set of contigs that belong together, such as one isolate genome, one metagenome-assembled genome (MAG) bin, or
    one whole assembly.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["ContigCollection"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:ContigCollection"
    class_name: ClassVar[str] = "ContigCollection"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.ContigCollection

    collection_id: Union[str, ContigCollectionCollectionId] = None
    collection_type: Optional[Union[str, "ContigCollectionTypeEnum"]] = None
    name: Optional[str] = None
    taxonomic_lineage_names: Optional[Union[str, list[str]]] = empty_list()
    was_generated_by: Optional[Union[str, URIorCURIE]] = None
    source_files: Optional[Union[Union[str, URI], list[Union[str, URI]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.collection_id):
            self.MissingRequiredField("collection_id")
        if not isinstance(self.collection_id, ContigCollectionCollectionId):
            self.collection_id = ContigCollectionCollectionId(self.collection_id)

        if self.collection_type is not None and not isinstance(self.collection_type, ContigCollectionTypeEnum):
            self.collection_type = ContigCollectionTypeEnum(self.collection_type)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if not isinstance(self.taxonomic_lineage_names, list):
            self.taxonomic_lineage_names = [self.taxonomic_lineage_names] if self.taxonomic_lineage_names is not None else []
        self.taxonomic_lineage_names = [v if isinstance(v, str) else str(v) for v in self.taxonomic_lineage_names]

        if self.was_generated_by is not None and not isinstance(self.was_generated_by, URIorCURIE):
            self.was_generated_by = URIorCURIE(self.was_generated_by)

        if not isinstance(self.source_files, list):
            self.source_files = [self.source_files] if self.source_files is not None else []
        self.source_files = [v if isinstance(v, URI) else URI(v) for v in self.source_files]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SequenceFeature(YAMLRoot):
    """
    An annotated sequence interval.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["SequenceFeature"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:SequenceFeature"
    class_name: ClassVar[str] = "SequenceFeature"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.SequenceFeature

    feature_id: Union[str, SequenceFeatureFeatureId] = None
    seqid: Union[str, ContigContigId, SequenceFeatureFeatureId] = None
    start: int = None
    end: int = None
    coordinate_system: Union[str, "CoordinateSystemEnum"] = None
    stable_identifiers: Optional[Union[str, list[str]]] = empty_list()
    source: Optional[str] = None
    feature_type: Optional[str] = None
    method: Optional[Union[str, "MethodEnum"]] = None
    score: Optional[float] = None
    score_type: Optional[Union[str, "ScoreTypeEnum"]] = None
    strand: Optional[Union[str, "StrandEnum"]] = None
    phase: Optional[int] = None
    parents: Optional[Union[Union[str, SequenceFeatureFeatureId], list[Union[str, SequenceFeatureFeatureId]]]] = empty_list()
    was_generated_by: Optional[Union[str, URIorCURIE]] = None
    source_files: Optional[Union[Union[str, URI], list[Union[str, URI]]]] = empty_list()
    is_selected: Optional[Union[bool, Bool]] = None
    is_representative: Optional[Union[bool, Bool]] = None
    product: Optional[str] = None
    product_sources: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    taxonomic_lineage_names: Optional[Union[str, list[str]]] = empty_list()
    name: Optional[str] = None
    notes: Optional[Union[str, list[str]]] = empty_list()
    dbxrefs: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    ontology_terms: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    translated_sequence: Optional[str] = None
    location: Optional[Union[dict, "FeatureLocation"]] = None
    target: Optional[Union[dict, "AlignmentTarget"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.feature_id):
            self.MissingRequiredField("feature_id")
        if not isinstance(self.feature_id, SequenceFeatureFeatureId):
            self.feature_id = SequenceFeatureFeatureId(self.feature_id)

        if self._is_empty(self.seqid):
            self.MissingRequiredField("seqid")
        if not isinstance(self.seqid, (ContigContigId, SequenceFeatureFeatureId)):
            value = self.seqid
            for _coerce in (lambda: ContigContigId(value), lambda: SequenceFeatureFeatureId(value)):
                try:
                    self.seqid = _coerce()
                    break
                except (ValueError, TypeError):
                    continue
            else:
                raise ValueError(f"None of the candidate types Union[ContigContigId, SequenceFeatureFeatureId] could be constructed from {value!r} for slot seqid")

        if self._is_empty(self.start):
            self.MissingRequiredField("start")
        if not isinstance(self.start, int):
            self.start = int(self.start)

        if self._is_empty(self.end):
            self.MissingRequiredField("end")
        if not isinstance(self.end, int):
            self.end = int(self.end)

        if self._is_empty(self.coordinate_system):
            self.MissingRequiredField("coordinate_system")
        if not isinstance(self.coordinate_system, CoordinateSystemEnum):
            self.coordinate_system = CoordinateSystemEnum(self.coordinate_system)

        if not isinstance(self.stable_identifiers, list):
            self.stable_identifiers = [self.stable_identifiers] if self.stable_identifiers is not None else []
        self.stable_identifiers = [v if isinstance(v, str) else str(v) for v in self.stable_identifiers]

        if self.source is not None and not isinstance(self.source, str):
            self.source = str(self.source)

        if self.feature_type is not None and not isinstance(self.feature_type, str):
            self.feature_type = str(self.feature_type)

        if self.method is not None and not isinstance(self.method, MethodEnum):
            self.method = MethodEnum(self.method)

        if self.score is not None and not isinstance(self.score, float):
            self.score = float(self.score)

        if self.score_type is not None and not isinstance(self.score_type, ScoreTypeEnum):
            self.score_type = ScoreTypeEnum(self.score_type)

        if self.strand is not None and not isinstance(self.strand, StrandEnum):
            self.strand = StrandEnum(self.strand)

        if self.phase is not None and not isinstance(self.phase, int):
            self.phase = int(self.phase)

        if not isinstance(self.parents, list):
            self.parents = [self.parents] if self.parents is not None else []
        self.parents = [v if isinstance(v, SequenceFeatureFeatureId) else SequenceFeatureFeatureId(v) for v in self.parents]

        if self.was_generated_by is not None and not isinstance(self.was_generated_by, URIorCURIE):
            self.was_generated_by = URIorCURIE(self.was_generated_by)

        if not isinstance(self.source_files, list):
            self.source_files = [self.source_files] if self.source_files is not None else []
        self.source_files = [v if isinstance(v, URI) else URI(v) for v in self.source_files]

        if self.is_selected is not None and not isinstance(self.is_selected, Bool):
            self.is_selected = Bool(self.is_selected)

        if self.is_representative is not None and not isinstance(self.is_representative, Bool):
            self.is_representative = Bool(self.is_representative)

        if self.product is not None and not isinstance(self.product, str):
            self.product = str(self.product)

        if not isinstance(self.product_sources, list):
            self.product_sources = [self.product_sources] if self.product_sources is not None else []
        self.product_sources = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.product_sources]

        if not isinstance(self.taxonomic_lineage_names, list):
            self.taxonomic_lineage_names = [self.taxonomic_lineage_names] if self.taxonomic_lineage_names is not None else []
        self.taxonomic_lineage_names = [v if isinstance(v, str) else str(v) for v in self.taxonomic_lineage_names]

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if not isinstance(self.notes, list):
            self.notes = [self.notes] if self.notes is not None else []
        self.notes = [v if isinstance(v, str) else str(v) for v in self.notes]

        if not isinstance(self.dbxrefs, list):
            self.dbxrefs = [self.dbxrefs] if self.dbxrefs is not None else []
        self.dbxrefs = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.dbxrefs]

        if not isinstance(self.ontology_terms, list):
            self.ontology_terms = [self.ontology_terms] if self.ontology_terms is not None else []
        self.ontology_terms = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.ontology_terms]

        if self.translated_sequence is not None and not isinstance(self.translated_sequence, str):
            self.translated_sequence = str(self.translated_sequence)

        if self.location is not None and not isinstance(self.location, FeatureLocation):
            self.location = FeatureLocation(**as_dict(self.location))

        if self.target is not None and not isinstance(self.target, AlignmentTarget):
            self.target = AlignmentTarget(**as_dict(self.target))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AlignmentTarget(YAMLRoot):
    """
    Where a hit aligns on the thing it matched, such as a Pfam model or a reference protein, in that thing's own
    positions. GFF3 writes this as the Target and Gap tags.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["AlignmentTarget"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:AlignmentTarget"
    class_name: ClassVar[str] = "AlignmentTarget"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.AlignmentTarget

    target_id: str = None
    target_start: int = None
    target_end: int = None
    target_strand: Optional[Union[str, "StrandEnum"]] = None
    gap: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.target_id):
            self.MissingRequiredField("target_id")
        if not isinstance(self.target_id, str):
            self.target_id = str(self.target_id)

        if self._is_empty(self.target_start):
            self.MissingRequiredField("target_start")
        if not isinstance(self.target_start, int):
            self.target_start = int(self.target_start)

        if self._is_empty(self.target_end):
            self.MissingRequiredField("target_end")
        if not isinstance(self.target_end, int):
            self.target_end = int(self.target_end)

        if self.target_strand is not None and not isinstance(self.target_strand, StrandEnum):
            self.target_strand = StrandEnum(self.target_strand)

        if self.gap is not None and not isinstance(self.gap, str):
            self.gap = str(self.gap)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FeatureLocation(YAMLRoot):
    """
    Ordered component intervals; authoritative when present, with scalar feature bounds serving only as an indexing
    envelope.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["FeatureLocation"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:FeatureLocation"
    class_name: ClassVar[str] = "FeatureLocation"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.FeatureLocation

    location_operator: Union[str, "LocationOperatorEnum"] = None
    parts: Union[Union[dict, "LocationPart"], list[Union[dict, "LocationPart"]]] = None
    crosses_origin: Union[bool, Bool] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.location_operator):
            self.MissingRequiredField("location_operator")
        if not isinstance(self.location_operator, LocationOperatorEnum):
            self.location_operator = LocationOperatorEnum(self.location_operator)

        if self._is_empty(self.parts):
            self.MissingRequiredField("parts")
        self._normalize_inlined_as_list(slot_name="parts", slot_type=LocationPart, key_name="start", keyed=False)

        if self._is_empty(self.crosses_origin):
            self.MissingRequiredField("crosses_origin")
        if not isinstance(self.crosses_origin, Bool):
            self.crosses_origin = Bool(self.crosses_origin)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LocationPart(YAMLRoot):
    """
    One oriented, reference-qualified interval with explicit endpoint status.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["LocationPart"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:LocationPart"
    class_name: ClassVar[str] = "LocationPart"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.LocationPart

    seqid: Union[str, ContigContigId, SequenceFeatureFeatureId] = None
    start: int = None
    end: int = None
    strand: Union[str, "StrandEnum"] = None
    start_status: Union[str, "EndpointStatusEnum"] = None
    end_status: Union[str, "EndpointStatusEnum"] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.seqid):
            self.MissingRequiredField("seqid")
        if not isinstance(self.seqid, (ContigContigId, SequenceFeatureFeatureId)):
            value = self.seqid
            for _coerce in (lambda: ContigContigId(value), lambda: SequenceFeatureFeatureId(value)):
                try:
                    self.seqid = _coerce()
                    break
                except (ValueError, TypeError):
                    continue
            else:
                raise ValueError(f"None of the candidate types Union[ContigContigId, SequenceFeatureFeatureId] could be constructed from {value!r} for slot seqid")

        if self._is_empty(self.start):
            self.MissingRequiredField("start")
        if not isinstance(self.start, int):
            self.start = int(self.start)

        if self._is_empty(self.end):
            self.MissingRequiredField("end")
        if not isinstance(self.end, int):
            self.end = int(self.end)

        if self._is_empty(self.strand):
            self.MissingRequiredField("strand")
        if not isinstance(self.strand, StrandEnum):
            self.strand = StrandEnum(self.strand)

        if self._is_empty(self.start_status):
            self.MissingRequiredField("start_status")
        if not isinstance(self.start_status, EndpointStatusEnum):
            self.start_status = EndpointStatusEnum(self.start_status)

        if self._is_empty(self.end_status):
            self.MissingRequiredField("end_status")
        if not isinstance(self.end_status, EndpointStatusEnum):
            self.end_status = EndpointStatusEnum(self.end_status)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ResearchProject(Thing):
    """
    A research initiative, proposal or project under which samples and/or data may be collected and processed.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["ResearchProject"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:ResearchProject"
    class_name: ClassVar[str] = "ResearchProject"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.ResearchProject

    id: Union[str, ResearchProjectId] = None
    name: Optional[str] = None
    description: Optional[str] = None
    websites: Optional[Union[Union[str, URI], list[Union[str, URI]]]] = empty_list()
    part_of_projects: Optional[Union[Union[str, ResearchProjectId], list[Union[str, ResearchProjectId]]]] = empty_list()
    associated_products: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResearchProjectId):
            self.id = ResearchProjectId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if not isinstance(self.websites, list):
            self.websites = [self.websites] if self.websites is not None else []
        self.websites = [v if isinstance(v, URI) else URI(v) for v in self.websites]

        if not isinstance(self.part_of_projects, list):
            self.part_of_projects = [self.part_of_projects] if self.part_of_projects is not None else []
        self.part_of_projects = [v if isinstance(v, ResearchProjectId) else ResearchProjectId(v) for v in self.part_of_projects]

        if not isinstance(self.associated_products, list):
            self.associated_products = [self.associated_products] if self.associated_products is not None else []
        self.associated_products = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.associated_products]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Process(Thing):
    """
    A process within the BRIDGE framework, representing a sequence of actions or steps taken to achieve a specific
    outcome.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["Process"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:Process"
    class_name: ClassVar[str] = "Process"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.Process

    id: Union[str, ProcessId] = None
    name: Optional[str] = None
    description: Optional[str] = None
    has_inputs: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    has_outputs: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    process_categories: Optional[Union[str, list[str]]] = empty_list()
    process_details: Optional[Union[Union[dict, Attribute], list[Union[dict, Attribute]]]] = empty_list()
    protocol_link: Optional[Union[str, URIorCURIE]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ProcessId):
            self.id = ProcessId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if not isinstance(self.has_inputs, list):
            self.has_inputs = [self.has_inputs] if self.has_inputs is not None else []
        self.has_inputs = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.has_inputs]

        if not isinstance(self.has_outputs, list):
            self.has_outputs = [self.has_outputs] if self.has_outputs is not None else []
        self.has_outputs = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.has_outputs]

        if not isinstance(self.process_categories, list):
            self.process_categories = [self.process_categories] if self.process_categories is not None else []
        self.process_categories = [v if isinstance(v, str) else str(v) for v in self.process_categories]

        self._normalize_inlined_as_list(slot_name="process_details", slot_type=Attribute, key_name="key", keyed=False)

        if self.protocol_link is not None and not isinstance(self.protocol_link, URIorCURIE):
            self.protocol_link = URIorCURIE(self.protocol_link)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MaterialTransformationProcess(Process):
    """
    A process that transforms physical entities into other physical entities.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["MaterialTransformationProcess"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:MaterialTransformationProcess"
    class_name: ClassVar[str] = "MaterialTransformationProcess"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.MaterialTransformationProcess

    id: Union[str, MaterialTransformationProcessId] = None
    process_categories: Optional[Union[Union[str, "MaterialProcessingEnum"], list[Union[str, "MaterialProcessingEnum"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MaterialTransformationProcessId):
            self.id = MaterialTransformationProcessId(self.id)

        if not isinstance(self.process_categories, list):
            self.process_categories = [self.process_categories] if self.process_categories is not None else []
        self.process_categories = [v if isinstance(v, MaterialProcessingEnum) else MaterialProcessingEnum(v) for v in self.process_categories]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DataGenerationProcess(Process):
    """
    A process that generates data about physical entities.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["DataGenerationProcess"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:DataGenerationProcess"
    class_name: ClassVar[str] = "DataGenerationProcess"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.DataGenerationProcess

    id: Union[str, DataGenerationProcessId] = None
    process_categories: Optional[Union[Union[str, "DataGenerationEnum"], list[Union[str, "DataGenerationEnum"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DataGenerationProcessId):
            self.id = DataGenerationProcessId(self.id)

        if not isinstance(self.process_categories, list):
            self.process_categories = [self.process_categories] if self.process_categories is not None else []
        self.process_categories = [v if isinstance(v, DataGenerationEnum) else DataGenerationEnum(v) for v in self.process_categories]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DataTransformationProcess(Process):
    """
    A process that transforms data.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["DataTransformationProcess"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:DataTransformationProcess"
    class_name: ClassVar[str] = "DataTransformationProcess"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.DataTransformationProcess

    id: Union[str, DataTransformationProcessId] = None
    process_categories: Optional[Union[Union[str, "DataTransformationEnum"], list[Union[str, "DataTransformationEnum"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DataTransformationProcessId):
            self.id = DataTransformationProcessId(self.id)

        if not isinstance(self.process_categories, list):
            self.process_categories = [self.process_categories] if self.process_categories is not None else []
        self.process_categories = [v if isinstance(v, DataTransformationEnum) else DataTransformationEnum(v) for v in self.process_categories]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CrossReferenceAssociation(Thing):
    """
    An assertion that a BRIDGE record and a record in another authority identify the same or a related thing:
    subject_id is the BRIDGE record's CURIE, object_id is the other authority's CURIE, and predicate_id says how close
    the match is. One row per asserted pair, so a taxon with three GTDB counterparts has three rows.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["CrossReferenceAssociation"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:CrossReferenceAssociation"
    class_name: ClassVar[str] = "CrossReferenceAssociation"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.CrossReferenceAssociation

    subject_id: Union[str, URIorCURIE] = None
    predicate_id: Union[str, "MappingPredicateEnum"] = None
    object_id: Union[str, URIorCURIE] = None
    object_label: Optional[str] = None
    object_source: Optional[str] = None
    object_source_version: Optional[str] = None
    mapping_justification: Optional[Union[str, URIorCURIE]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.subject_id):
            self.MissingRequiredField("subject_id")
        if not isinstance(self.subject_id, URIorCURIE):
            self.subject_id = URIorCURIE(self.subject_id)

        if self._is_empty(self.predicate_id):
            self.MissingRequiredField("predicate_id")
        if not isinstance(self.predicate_id, MappingPredicateEnum):
            self.predicate_id = MappingPredicateEnum(self.predicate_id)

        if self._is_empty(self.object_id):
            self.MissingRequiredField("object_id")
        if not isinstance(self.object_id, URIorCURIE):
            self.object_id = URIorCURIE(self.object_id)

        if self.object_label is not None and not isinstance(self.object_label, str):
            self.object_label = str(self.object_label)

        if self.object_source is not None and not isinstance(self.object_source, str):
            self.object_source = str(self.object_source)

        if self.object_source_version is not None and not isinstance(self.object_source_version, str):
            self.object_source_version = str(self.object_source_version)

        if self.mapping_justification is not None and not isinstance(self.mapping_justification, URIorCURIE):
            self.mapping_justification = URIorCURIE(self.mapping_justification)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Dataset(Thing):
    """
    An identifiable collection of related data and metadata that can be shared or cited, whether or not it has been
    published.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = SCHEMA["Dataset"]
    class_class_curie: ClassVar[str] = "schema:Dataset"
    class_name: ClassVar[str] = "Dataset"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.Dataset

    id: Union[str, DatasetId] = None
    name: str = None
    description: Optional[str] = None
    persistent_identifier: Optional[Union[str, URIorCURIE]] = None
    temporal_coverage_start: Optional[Union[str, PartialDateTime]] = None
    temporal_coverage_end: Optional[Union[str, PartialDateTime]] = None
    spatial_coverage_features: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    keywords: Optional[Union[str, list[str]]] = empty_list()
    variable_measured_labels: Optional[Union[str, list[str]]] = empty_list()
    methods: Optional[str] = None
    citation: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DatasetId):
            self.id = DatasetId(self.id)

        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.persistent_identifier is not None and not isinstance(self.persistent_identifier, URIorCURIE):
            self.persistent_identifier = URIorCURIE(self.persistent_identifier)

        if self.temporal_coverage_start is not None and not isinstance(self.temporal_coverage_start, PartialDateTime):
            self.temporal_coverage_start = PartialDateTime(self.temporal_coverage_start)

        if self.temporal_coverage_end is not None and not isinstance(self.temporal_coverage_end, PartialDateTime):
            self.temporal_coverage_end = PartialDateTime(self.temporal_coverage_end)

        if not isinstance(self.spatial_coverage_features, list):
            self.spatial_coverage_features = [self.spatial_coverage_features] if self.spatial_coverage_features is not None else []
        self.spatial_coverage_features = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.spatial_coverage_features]

        if not isinstance(self.keywords, list):
            self.keywords = [self.keywords] if self.keywords is not None else []
        self.keywords = [v if isinstance(v, str) else str(v) for v in self.keywords]

        if not isinstance(self.variable_measured_labels, list):
            self.variable_measured_labels = [self.variable_measured_labels] if self.variable_measured_labels is not None else []
        self.variable_measured_labels = [v if isinstance(v, str) else str(v) for v in self.variable_measured_labels]

        if self.methods is not None and not isinstance(self.methods, str):
            self.methods = str(self.methods)

        if self.citation is not None and not isinstance(self.citation, str):
            self.citation = str(self.citation)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DatasetResearchProjectAssociation(YAMLRoot):
    """
    An association between one Dataset and one ResearchProject. A dataset can be associated with multiple projects,
    and a project can be associated with multiple datasets.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["DatasetResearchProjectAssociation"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:DatasetResearchProjectAssociation"
    class_name: ClassVar[str] = "DatasetResearchProjectAssociation"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.DatasetResearchProjectAssociation

    dataset: Union[str, DatasetId] = None
    research_project: Union[str, ResearchProjectId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.dataset):
            self.MissingRequiredField("dataset")
        if not isinstance(self.dataset, DatasetId):
            self.dataset = DatasetId(self.dataset)

        if self._is_empty(self.research_project):
            self.MissingRequiredField("research_project")
        if not isinstance(self.research_project, ResearchProjectId):
            self.research_project = ResearchProjectId(self.research_project)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DatasetVariableMeasuredAssociation(YAMLRoot):
    """
    An association between one Dataset and one measured variable identified by a BRIDGE property term. A dataset can
    represent multiple variables, and a variable can be represented in multiple datasets.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["DatasetVariableMeasuredAssociation"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:DatasetVariableMeasuredAssociation"
    class_name: ClassVar[str] = "DatasetVariableMeasuredAssociation"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.DatasetVariableMeasuredAssociation

    dataset: Union[str, DatasetId] = None
    variable_measured: Union[str, URIorCURIE] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.dataset):
            self.MissingRequiredField("dataset")
        if not isinstance(self.dataset, DatasetId):
            self.dataset = DatasetId(self.dataset)

        if self._is_empty(self.variable_measured):
            self.MissingRequiredField("variable_measured")
        if not isinstance(self.variable_measured, URIorCURIE):
            self.variable_measured = URIorCURIE(self.variable_measured)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Experiment(Thing):
    """
    One designed unit of work: a trial, a survey, or one season of a campaign, at one place and time. An Experiment
    groups the samples studied, the treatment groups that varied its factors, and the datasets produced.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["Experiment"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:Experiment"
    class_name: ClassVar[str] = "Experiment"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.Experiment

    id: Union[str, ExperimentId] = None
    name: Optional[str] = None
    description: Optional[str] = None
    part_of_project: Optional[Union[str, URIorCURIE]] = None
    design_description: Optional[str] = None
    growth_facility: Optional[str] = None
    start_date: Optional[Union[str, PartialDateTime]] = None
    end_date: Optional[Union[str, PartialDateTime]] = None
    associated_datasets: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ExperimentId):
            self.id = ExperimentId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.part_of_project is not None and not isinstance(self.part_of_project, URIorCURIE):
            self.part_of_project = URIorCURIE(self.part_of_project)

        if self.design_description is not None and not isinstance(self.design_description, str):
            self.design_description = str(self.design_description)

        if self.growth_facility is not None and not isinstance(self.growth_facility, str):
            self.growth_facility = str(self.growth_facility)

        if self.start_date is not None and not isinstance(self.start_date, PartialDateTime):
            self.start_date = PartialDateTime(self.start_date)

        if self.end_date is not None and not isinstance(self.end_date, PartialDateTime):
            self.end_date = PartialDateTime(self.end_date)

        if not isinstance(self.associated_datasets, list):
            self.associated_datasets = [self.associated_datasets] if self.associated_datasets is not None else []
        self.associated_datasets = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.associated_datasets]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ExperimentalFactor(Thing):
    """
    An independent variable that an experiment deliberately varies across its treatment groups, with the intention of
    affecting what the experiment measures.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["ExperimentalFactor"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:ExperimentalFactor"
    class_name: ClassVar[str] = "ExperimentalFactor"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.ExperimentalFactor

    id: Union[str, ExperimentalFactorId] = None
    name: Optional[str] = None
    description: Optional[str] = None
    factor_property: Optional[Union[str, URIorCURIE]] = None
    factor_term: Optional[Union[str, URIorCURIE]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ExperimentalFactorId):
            self.id = ExperimentalFactorId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.factor_property is not None and not isinstance(self.factor_property, URIorCURIE):
            self.factor_property = URIorCURIE(self.factor_property)

        if self.factor_term is not None and not isinstance(self.factor_term, URIorCURIE):
            self.factor_term = URIorCURIE(self.factor_term)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TreatmentGroup(Thing):
    """
    One arm of an experiment's design: the complete combination of factor levels that a set of samples shares.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["TreatmentGroup"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:TreatmentGroup"
    class_name: ClassVar[str] = "TreatmentGroup"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.TreatmentGroup

    id: Union[str, TreatmentGroupId] = None
    name: Optional[str] = None
    description: Optional[str] = None
    part_of_experiment: Optional[Union[str, ExperimentId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TreatmentGroupId):
            self.id = TreatmentGroupId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.part_of_experiment is not None and not isinstance(self.part_of_experiment, ExperimentId):
            self.part_of_experiment = ExperimentId(self.part_of_experiment)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TreatmentGroupFactorValueAssociation(Thing):
    """
    The level one factor takes in one treatment group.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA["TreatmentGroupFactorValueAssociation"]
    class_class_curie: ClassVar[str] = "bridge_central_schema:TreatmentGroupFactorValueAssociation"
    class_name: ClassVar[str] = "TreatmentGroupFactorValueAssociation"
    class_model_uri: ClassVar[URIRef] = BRIDGE_CENTRAL_SCHEMA.TreatmentGroupFactorValueAssociation

    treatment_group: Union[str, TreatmentGroupId] = None
    factor: Union[str, ExperimentalFactorId] = None
    factor_value: str = None
    unit: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.treatment_group):
            self.MissingRequiredField("treatment_group")
        if not isinstance(self.treatment_group, TreatmentGroupId):
            self.treatment_group = TreatmentGroupId(self.treatment_group)

        if self._is_empty(self.factor):
            self.MissingRequiredField("factor")
        if not isinstance(self.factor, ExperimentalFactorId):
            self.factor = ExperimentalFactorId(self.factor)

        if self._is_empty(self.factor_value):
            self.MissingRequiredField("factor_value")
        if not isinstance(self.factor_value, str):
            self.factor_value = str(self.factor_value)

        if self.unit is not None and not isinstance(self.unit, str):
            self.unit = str(self.unit)

        super().__post_init__(**kwargs)


# Enumerations
class ComparatorEnum(EnumDefinitionImpl):
    """
    How a reported number relates to the true value.
    """
    less_than = PermissibleValue(
        text="less_than",
        description="The true value is below numeric_value.")
    less_than_or_equal = PermissibleValue(
        text="less_than_or_equal",
        description="The true value is at or below numeric_value.")
    greater_than = PermissibleValue(
        text="greater_than",
        description="The true value is above numeric_value.")
    greater_than_or_equal = PermissibleValue(
        text="greater_than_or_equal",
        description="The true value is at or above numeric_value.")
    approximately = PermissibleValue(
        text="approximately",
        description="The source gave numeric_value as an approximation.")

    _defn = EnumDefinition(
        name="ComparatorEnum",
        description="How a reported number relates to the true value.",
    )

class StatisticEnum(EnumDefinitionImpl):
    """
    Summary statistics a measurement value can report.
    """
    mean = PermissibleValue(
        text="mean",
        description="The arithmetic mean of the readings or individuals.")
    median = PermissibleValue(
        text="median",
        description="The median of the readings or individuals.")
    minimum = PermissibleValue(
        text="minimum",
        description="The smallest of the readings or individuals.")
    maximum = PermissibleValue(
        text="maximum",
        description="The largest of the readings or individuals.")
    standard_deviation = PermissibleValue(
        text="standard_deviation",
        description="numeric_value is itself a standard deviation, for sources that report it as its own value.")
    sum = PermissibleValue(
        text="sum",
        description="The total of the readings, such as a daily precipitation total.")

    _defn = EnumDefinition(
        name="StatisticEnum",
        description="Summary statistics a measurement value can report.",
    )

class ValueRoleEnum(EnumDefinitionImpl):
    """
    How a value came to be recorded.
    """
    measured = PermissibleValue(
        text="measured",
        description="""The value was measured, including a summary of several measurements, such as a spatial or daily mean (give the summary in statistic).""")
    setting = PermissibleValue(
        text="setting",
        description="""The value was set as an experimental condition, for example growth at 5 degrees Celsius for 2 hours.""")
    interpreted = PermissibleValue(
        text="interpreted",
        description="""A person assigned the value after interpreting other measurements, for example a strain labelled mesophilic.""")
    derived = PermissibleValue(
        text="derived",
        description="""The value of one property was computed from values of other properties, for example a projected shoot area calculated from a pixel count and an image scale. A mean of readings of the same property is measured, not derived.""")

    _defn = EnumDefinition(
        name="ValueRoleEnum",
        description="How a value came to be recorded.",
    )

class ValueQualifierEnum(EnumDefinitionImpl):
    """
    Qualifiers a source attaches to a value.
    """
    optimum = PermissibleValue(
        text="optimum",
        description="The value at which a process (usually growth) is best.")
    tolerated = PermissibleValue(
        text="tolerated",
        description="A value or range within which a process can occur.")

    _defn = EnumDefinition(
        name="ValueQualifierEnum",
        description="Qualifiers a source attaches to a value.",
    )

class MissingValueReasonEnum(EnumDefinitionImpl):
    """
    Reasons a measurement has no usable value.
    """
    not_determined = PermissibleValue(
        text="not_determined",
        description="The source says the value was not determined.")
    not_applicable = PermissibleValue(
        text="not_applicable",
        description="The property does not apply to this target.")
    not_reported = PermissibleValue(
        text="not_reported",
        description="The source leaves the value empty and gives no reason.")
    below_detection_limit = PermissibleValue(
        text="below_detection_limit",
        description="The value was below the method's detection limit.")
    above_detection_limit = PermissibleValue(
        text="above_detection_limit",
        description="The value was above the method's upper detection limit.")
    unknown = PermissibleValue(
        text="unknown",
        description="The source says the value is unknown, for example by writing unknown where the value would be.")
    out_of_range = PermissibleValue(
        text="out_of_range",
        description="The source used a sentinel value meaning the reading was outside the instrument's range.")

    _defn = EnumDefinition(
        name="MissingValueReasonEnum",
        description="Reasons a measurement has no usable value.",
    )

class TaxonRankEnum(EnumDefinitionImpl):
    """
    The rank vocabulary NCBI uses in the rank field of nodes.dmp.
    """
    biotype = PermissibleValue(
        text="biotype",
        meaning=TAXRANK["0001008"])
    clade = PermissibleValue(
        text="clade",
        meaning=TAXRANK["0001004"])
    cohort = PermissibleValue(
        text="cohort",
        meaning=TAXRANK["0001010"])
    domain = PermissibleValue(
        text="domain",
        meaning=TAXRANK["0000037"])
    family = PermissibleValue(
        text="family",
        meaning=TAXRANK["0000004"])
    forma = PermissibleValue(
        text="forma",
        meaning=TAXRANK["0000026"])
    genotype = PermissibleValue(
        text="genotype",
        meaning=TAXRANK["0001007"])
    genus = PermissibleValue(
        text="genus",
        meaning=TAXRANK["0000005"])
    infraclass = PermissibleValue(
        text="infraclass",
        meaning=TAXRANK["0000019"])
    infraorder = PermissibleValue(
        text="infraorder",
        meaning=TAXRANK["0000013"])
    isolate = PermissibleValue(
        text="isolate",
        meaning=TAXRANK["0001002"])
    kingdom = PermissibleValue(
        text="kingdom",
        meaning=TAXRANK["0000017"])
    morph = PermissibleValue(
        text="morph",
        meaning=TAXRANK["0001009"])
    order = PermissibleValue(
        text="order",
        meaning=TAXRANK["0000003"])
    parvorder = PermissibleValue(
        text="parvorder",
        meaning=TAXRANK["0000021"])
    pathogroup = PermissibleValue(
        text="pathogroup",
        meaning=TAXRANK["0001011"])
    phylum = PermissibleValue(
        text="phylum",
        meaning=TAXRANK["0000001"])
    realm = PermissibleValue(
        text="realm",
        meaning=TAXRANK["0001013"])
    section = PermissibleValue(
        text="section",
        meaning=TAXRANK["0000030"])
    series = PermissibleValue(
        text="series",
        meaning=TAXRANK["0000031"])
    serogroup = PermissibleValue(
        text="serogroup",
        meaning=TAXRANK["0001006"])
    serotype = PermissibleValue(
        text="serotype",
        meaning=TAXRANK["0001003"])
    species = PermissibleValue(
        text="species",
        meaning=TAXRANK["0000006"])
    strain = PermissibleValue(
        text="strain",
        meaning=TAXRANK["0001001"])
    subclass = PermissibleValue(
        text="subclass",
        meaning=TAXRANK["0000007"])
    subcohort = PermissibleValue(
        text="subcohort",
        meaning=TAXRANK["0001012"])
    subfamily = PermissibleValue(
        text="subfamily",
        meaning=TAXRANK["0000024"])
    subgenus = PermissibleValue(
        text="subgenus",
        meaning=TAXRANK["0000009"])
    subkingdom = PermissibleValue(
        text="subkingdom",
        meaning=TAXRANK["0000029"])
    suborder = PermissibleValue(
        text="suborder",
        meaning=TAXRANK["0000014"])
    subphylum = PermissibleValue(
        text="subphylum",
        meaning=TAXRANK["0000008"])
    subsection = PermissibleValue(
        text="subsection",
        meaning=TAXRANK["0000053"])
    subspecies = PermissibleValue(
        text="subspecies",
        meaning=TAXRANK["0000023"])
    subtribe = PermissibleValue(
        text="subtribe",
        meaning=TAXRANK["0000028"])
    subvariety = PermissibleValue(
        text="subvariety",
        meaning=TAXRANK["0000051"])
    superclass = PermissibleValue(
        text="superclass",
        meaning=TAXRANK["0000015"])
    superfamily = PermissibleValue(
        text="superfamily",
        meaning=TAXRANK["0000018"])
    superorder = PermissibleValue(
        text="superorder",
        meaning=TAXRANK["0000020"])
    superphylum = PermissibleValue(
        text="superphylum",
        meaning=TAXRANK["0000027"])
    tribe = PermissibleValue(
        text="tribe",
        meaning=TAXRANK["0000025"])
    varietas = PermissibleValue(
        text="varietas",
        meaning=TAXRANK["0000016"])

    _defn = EnumDefinition(
        name="TaxonRankEnum",
        description="The rank vocabulary NCBI uses in the rank field of nodes.dmp.",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "acellular root",
            PermissibleValue(
                text="acellular root",
                meaning=TAXRANK["9000001"]))
        setattr(cls, "cellular root",
            PermissibleValue(
                text="cellular root",
                meaning=TAXRANK["9000002"]))
        setattr(cls, "class",
            PermissibleValue(
                text="class",
                meaning=TAXRANK["0000002"]))
        setattr(cls, "forma specialis",
            PermissibleValue(
                text="forma specialis",
                meaning=TAXRANK["0001005"]))
        setattr(cls, "no rank",
            PermissibleValue(
                text="no rank",
                meaning=TAXRANK["0000060"]))
        setattr(cls, "species group",
            PermissibleValue(
                text="species group",
                meaning=TAXRANK["0000010"]))
        setattr(cls, "species subgroup",
            PermissibleValue(
                text="species subgroup",
                meaning=TAXRANK["0000011"]))

class TaxonNameClassEnum(EnumDefinitionImpl):
    """
    The name classes NCBI uses in the name class field of names.dmp. The values are the eleven classes present in the
    names.dmp downloaded 2026-12-21.
    """
    acronym = PermissibleValue(text="acronym")
    authority = PermissibleValue(text="authority")
    includes = PermissibleValue(text="includes")
    synonym = PermissibleValue(text="synonym")

    _defn = EnumDefinition(
        name="TaxonNameClassEnum",
        description="""The name classes NCBI uses in the name class field of names.dmp. The values are the eleven classes present in the names.dmp downloaded 2026-12-21.""",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "blast name",
            PermissibleValue(text="blast name"))
        setattr(cls, "common name",
            PermissibleValue(text="common name"))
        setattr(cls, "equivalent name",
            PermissibleValue(text="equivalent name"))
        setattr(cls, "genbank common name",
            PermissibleValue(text="genbank common name"))
        setattr(cls, "in-part",
            PermissibleValue(text="in-part"))
        setattr(cls, "scientific name",
            PermissibleValue(text="scientific name"))
        setattr(cls, "type material",
            PermissibleValue(text="type material"))

class ZygosityEnum(EnumDefinitionImpl):
    """
    The zygosity of one variant call: VCF's GT field reduced to a term, reading 0 as the reference allele and 1 as the
    record's alternate allele.
    """
    heterozygous = PermissibleValue(
        text="heterozygous",
        description="One copy of the alternate allele (GT 0/1).",
        meaning=GENO["0000135"])
    homozygous = PermissibleValue(
        text="homozygous",
        description="Two copies of the alternate allele (GT 1/1).",
        meaning=GENO["0000136"])
    hemizygous = PermissibleValue(
        text="hemizygous",
        description="""One allele present where only one can be (GT 1), as at a haploid or sex-chromosome locus; the usual case for bacteria and archaea.""",
        meaning=GENO["0000134"])
    unspecified = PermissibleValue(
        text="unspecified",
        description="The variant is carried but the copy number is not stated (GT ./1 or unknown).",
        meaning=GENO["0000137"])

    _defn = EnumDefinition(
        name="ZygosityEnum",
        description="""The zygosity of one variant call: VCF's GT field reduced to a term, reading 0 as the reference allele and 1 as the record's alternate allele.""",
    )

class FeatureShapeEnum(EnumDefinitionImpl):
    """
    Geometric shapes adopted from the point, curve, and surface entries in the Open Geospatial Consortium
    Observations, measurements and samples specification (OGC 20-082r4, version 3.0), The OGC codelist also has solid,
    which could be added if needed;
    """
    point = PermissibleValue(
        text="point",
        description="A zero-dimensional point geometry.")
    curve = PermissibleValue(
        text="curve",
        description="A one-dimensional line or curve geometry.")
    surface = PermissibleValue(
        text="surface",
        description="A two-dimensional area or surface geometry.")

    _defn = EnumDefinition(
        name="FeatureShapeEnum",
        description="""Geometric shapes adopted from the point, curve, and surface entries in the Open Geospatial Consortium Observations, measurements and samples specification (OGC 20-082r4, version 3.0), The OGC codelist also has solid, which could be added if needed;""",
    )

class LocationConfidenceEnum(EnumDefinitionImpl):

    high = PermissibleValue(
        text="high",
        description="There is high confidence in the location coordinate information provided.")
    low = PermissibleValue(
        text="low",
        description="There is low confidence in the location coordinate information provided.")
    unknown = PermissibleValue(
        text="unknown",
        description="There is unknown confidence in the location coordinate information provided.")

    _defn = EnumDefinition(
        name="LocationConfidenceEnum",
    )

class AltCoordinateUnitEnum(EnumDefinitionImpl):

    meter = PermissibleValue(
        text="meter",
        description="meter")
    feet = PermissibleValue(
        text="feet",
        description="feet")
    degree = PermissibleValue(
        text="degree",
        description="degree")
    other = PermissibleValue(
        text="other",
        description="Specialized, uncommon, or local unit.")

    _defn = EnumDefinition(
        name="AltCoordinateUnitEnum",
    )

class ElevationDatumEnum(EnumDefinitionImpl):

    EGM96 = PermissibleValue(
        text="EGM96",
        description="""Earth Gravitational Model 1996, a global geopotential model with spherical harmonic coefficients through degree and order 360.""")
    MSL = PermissibleValue(
        text="MSL",
        description="Mean sea level.")
    NAVD88 = PermissibleValue(
        text="NAVD88",
        description="North American Vertical Datum of 1988.")
    NGVD29 = PermissibleValue(
        text="NGVD29",
        description="National Geodetic Vertical Datum of 1929.")
    WGS84 = PermissibleValue(
        text="WGS84",
        description="Vertical component of the World Geodetic System 1984")
    unknown = PermissibleValue(
        text="unknown",
        description="The datum used for elevation is not known.")
    other = PermissibleValue(
        text="other",
        description="A specialized or uncommon elevation datum.")

    _defn = EnumDefinition(
        name="ElevationDatumEnum",
    )

class VerticalPositionReferenceEnum(EnumDefinitionImpl):

    ground_surface = PermissibleValue(
        text="ground_surface",
        description="The local ground surface.")
    well_casing_top = PermissibleValue(
        text="well_casing_top",
        description="The top of the well casing.")
    water_bed = PermissibleValue(
        text="water_bed",
        description="The bottom of a water body, such as a lake, river, or stream.")
    water_surface = PermissibleValue(
        text="water_surface",
        description="The surface of a water body, such as a lake, river, or stream.")
    mean_sea_level = PermissibleValue(
        text="mean_sea_level",
        description="Mean sea level.")
    unknown = PermissibleValue(
        text="unknown",
        description="The reference used for vertical position is not known.")
    other = PermissibleValue(
        text="other",
        description="A specialized or uncommon vertical position reference.")

    _defn = EnumDefinition(
        name="VerticalPositionReferenceEnum",
    )

class CreditEnum(EnumDefinitionImpl):

    Conceptualization = PermissibleValue(
        text="Conceptualization",
        title="Conceptualization")
    Investigation = PermissibleValue(
        text="Investigation",
        title="Investigation")
    Methodology = PermissibleValue(
        text="Methodology",
        title="Methodology")
    Resources = PermissibleValue(
        text="Resources",
        title="Resources")
    Software = PermissibleValue(
        text="Software",
        title="Software")
    Supervision = PermissibleValue(
        text="Supervision",
        title="Supervision")
    Validation = PermissibleValue(
        text="Validation",
        title="Validation")
    Visualization = PermissibleValue(
        text="Visualization",
        title="Visualization")
    Submitter = PermissibleValue(
        text="Submitter",
        title="Submitter",
        description="the person(s) who enter study and biosample metadata into the BRIDGE submission portal",
        meaning=EFO["0001741"])
    Contributor = PermissibleValue(
        text="Contributor",
        title="Contributor",
        description="""The person or organization is named as a contributor to the resource, but the source does not say what their role was. Use this value only when the source gives no role. If the source gives a role that matches another value in this enum, use that value instead.""",
        meaning=CRO["0000000"])

    _defn = EnumDefinition(
        name="CreditEnum",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "Data curation",
            PermissibleValue(
                text="Data curation",
                title="Data curation"))
        setattr(cls, "Formal analysis",
            PermissibleValue(
                text="Formal analysis",
                title="Formal analysis"))
        setattr(cls, "Funding acquisition",
            PermissibleValue(
                text="Funding acquisition",
                title="Funding acquisition"))
        setattr(cls, "Project administration",
            PermissibleValue(
                text="Project administration",
                title="Project administration"))
        setattr(cls, "Writing original draft",
            PermissibleValue(
                text="Writing original draft",
                title="Writing - original draft"))
        setattr(cls, "Writing review and editing",
            PermissibleValue(
                text="Writing review and editing",
                title="Writing - review & editing"))
        setattr(cls, "Principal Investigator",
            PermissibleValue(
                text="Principal Investigator",
                title="Principal Investigator",
                description="principal investigator role",
                meaning=OBI["0000103"]))
        setattr(cls, "Contact Person",
            PermissibleValue(
                text="Contact Person",
                title="Contact Person",
                description="The person to contact regarding the study or dataset."))

class DescriptionType(EnumDefinitionImpl):
    """
    The type of text being represented.
    """
    abstract = PermissibleValue(
        text="abstract",
        description="A brief description of the resource and the context in which the resource was created.",
        meaning=DATACITE["abstract"])
    description = PermissibleValue(
        text="description",
        meaning=DATACITE["descriptions.description.descriptionType"])
    summary = PermissibleValue(
        text="summary",
        meaning=DATACITE["summary"])
    methods = PermissibleValue(
        text="methods",
        description="The methodology employed for the study or research.",
        meaning=DATACITE["Methods"])
    series_information = PermissibleValue(
        text="series_information",
        description="Information about a repeating series, such as volume, issue, or number.",
        meaning=DATACITE["SeriesInformation"])
    table_of_contents = PermissibleValue(
        text="table_of_contents",
        description="A listing of the table of contents.",
        meaning=DATACITE["TableOfContents"])
    technical_info = PermissibleValue(
        text="technical_info",
        description="""Detailed information that may be associated with design, implementation, operation, use, and/or maintenance of a process, system, or instrument. For software, this may include the contents of a README file.""",
        meaning=DATACITE["TechnicalInfo"])
    acknowledgement = PermissibleValue(
        text="acknowledgement",
        description="Acknowledgement of contributions to the resource that are not otherwise credited.",
        meaning=CROSSREF["acknowledgement"])
    accessibility_statement = PermissibleValue(
        text="accessibility_statement",
        description="Statement about the accessibility of the resource.",
        meaning=CROSSREF["accessibility"])
    ai_use_statement = PermissibleValue(
        text="ai_use_statement",
        description="Statement about the use of artificial intelligence tools in the creation of the resource.",
        meaning=CROSSREF["ai_use"])
    conflict_of_interest_statement = PermissibleValue(
        text="conflict_of_interest_statement",
        description="Statement disclosing any competing interests of the creators.",
        meaning=CROSSREF["conflict_of_interest"])
    copyright_statement = PermissibleValue(
        text="copyright_statement",
        description="Statement of copyright for the resource.",
        meaning=CROSSREF["copyright"])
    data_availability_statement = PermissibleValue(
        text="data_availability_statement",
        description="""Statement about where the data underlying the resource can be accessed, and any conditions of access.""",
        meaning=CROSSREF["data_availability"])
    ethics_statement = PermissibleValue(
        text="ethics_statement",
        description="Statement about ethical approval or ethical considerations for the work.",
        meaning=CROSSREF["ethics"])
    funding_statement = PermissibleValue(
        text="funding_statement",
        description="""Free text statement of the funding received for the work. Use 'funding_references' for structured funding information.""",
        meaning=CROSSREF["funding"])
    versioning_statement = PermissibleValue(
        text="versioning_statement",
        description="Statement describing the version of the resource and how it differs from other versions.",
        meaning=CROSSREF["versioning"])
    other = PermissibleValue(
        text="other",
        description="Other description information that does not fit into an existing category.",
        meaning=DATACITE["Other"])

    _defn = EnumDefinition(
        name="DescriptionType",
        description="The type of text being represented.",
    )

class EventType(EnumDefinitionImpl):
    """
    The type of date being represented.
    """
    accepted = PermissibleValue(
        text="accepted",
        description="""The date that the publisher accepted the resource into their system. To indicate the start of an embargo period, use Submitted or Accepted, as appropriate.""",
        meaning=DATACITE["accepted"])
    accessed = PermissibleValue(
        text="accessed",
        description="""The date the resource was accessed, e.g. when the resource content was retrieved for use in another resource.""",
        meaning=COMMONMETA["date.accessed"])
    approved = PermissibleValue(
        text="approved",
        description="""The date on which a dissertation was accepted by the institution awarding the degree, a report was approved, or a standard was accepted.""",
        meaning=CROSSREF["approval_date"])
    available = PermissibleValue(
        text="available",
        description="""The date the resource is made publicly available. To indicate the end of an embargo period, use Available.""",
        meaning=DATACITE["available"])
    copyrighted = PermissibleValue(
        text="copyrighted",
        description="""The specific, documented date at which the resource receives a copyrighted status, if applicable.""",
        meaning=DATACITE["copyrighted"])
    collected = PermissibleValue(
        text="collected",
        description="""The date or date range in which the resource content was collected. To indicate precise or particular timeframes in which research was conducted.""",
        meaning=DATACITE["collected"])
    coverage = PermissibleValue(
        text="coverage",
        description="""The date or date range that the content of the resource is about, e.g. the time period covered by a set of observations or a report.""",
        meaning=DATACITE["Coverage"])
    created = PermissibleValue(
        text="created",
        description="""The date the resource itself was put together; this could refer to a timeframe in ancient history, be a date range or a single date for a final component, e.g., the finalized file with all of the data.""",
        meaning=DATACITE["created"])
    issued = PermissibleValue(
        text="issued",
        description="""The date that the resource is published or distributed e.g. to a data centre""",
        meaning=DATACITE["issued"])
    submitted = PermissibleValue(
        text="submitted",
        description="""The date the creator submits the resource to the publisher. This could be different from Accepted if the publisher then applies a selection process. To indicate the start of an embargo period, use Submitted or Accepted, as appropriate.""",
        meaning=DATACITE["submitted"])
    updated = PermissibleValue(
        text="updated",
        description="""The date of the last update to the resource, when the resource is being added to.""",
        meaning=DATACITE["updated"])
    valid = PermissibleValue(
        text="valid",
        description="""The date (or date range) during which the dataset or resource is accurate.""",
        meaning=DATACITE["valid"])
    withdrawn = PermissibleValue(
        text="withdrawn",
        description="""The date the resource is removed.""",
        meaning=DATACITE["withdrawn"])
    other = PermissibleValue(
        text="other",
        meaning=DATACITE["other"])

    _defn = EnumDefinition(
        name="EventType",
        description="The type of date being represented.",
    )

class ResourceRelationshipType(EnumDefinitionImpl):
    """
    The relationship between two entities. For example, when a PermanentID is used to represent one of
    CreditMetadata's related_identifiers, the 'relationship_type' field captures the relationship between the resource
    being registered (A) and this ID (B).
    """
    based_on_data = PermissibleValue(
        text="based_on_data",
        title="based on data",
        meaning=CROSSREF["BasedOnData"])
    cites = PermissibleValue(
        text="cites",
        description="Indicates that A includes B in a citation.",
        meaning=DATACITE["Cites"])
    collects = PermissibleValue(
        text="collects",
        description="Indicates that A is used to collect B, e.g. an instrument (A) used to collect a dataset (B).",
        meaning=DATACITE["Collects"])
    compiles = PermissibleValue(
        text="compiles",
        description="""Indicates B is the result of a compile or creation event using A. May be used for software and text, as a compiler can be a computer program or a person.""",
        meaning=DATACITE["Compiles"])
    continues = PermissibleValue(
        text="continues",
        description="Indicates A is a continuation of the work B.",
        meaning=DATACITE["Continues"])
    describes = PermissibleValue(
        text="describes",
        description="Indicates A describes B.",
        meaning=DATACITE["Describes"])
    documents = PermissibleValue(
        text="documents",
        description="Indicates A is documentation about B; e.g. points to software documentation.",
        meaning=DATACITE["Documents"])
    finances = PermissibleValue(
        text="finances",
        meaning=CROSSREF["Finances"])
    has_comment = PermissibleValue(
        text="has_comment",
        title="has comment",
        meaning=CROSSREF["HasComment"])
    has_derivation = PermissibleValue(
        text="has_derivation",
        title="has derivation",
        meaning=CROSSREF["HasDerivation"])
    has_expression = PermissibleValue(
        text="has_expression",
        title="has expression",
        meaning=CROSSREF["HasExpression"])
    has_format = PermissibleValue(
        text="has_format",
        title="has format",
        meaning=CROSSREF["HasFormat"])
    has_manifestation = PermissibleValue(
        text="has_manifestation",
        title="has manifestation",
        meaning=CROSSREF["HasManifestation"])
    has_manuscript = PermissibleValue(
        text="has_manuscript",
        title="has manuscript",
        meaning=CROSSREF["HasManuscript"])
    has_metadata = PermissibleValue(
        text="has_metadata",
        title="has metadata",
        description="Indicates resource A has additional metadata B.",
        meaning=DATACITE["HasMetadata"])
    has_part = PermissibleValue(
        text="has_part",
        title="has part",
        description="""Indicates A includes the part B. Primarily this relation is applied to container-contained type relationships. May be used for individual software modules; note that code repository-to-version relationships should be modeled using IsVersionOf and HasVersion.""",
        meaning=DATACITE["HasPart"])
    has_preprint = PermissibleValue(
        text="has_preprint",
        title="has preprint",
        meaning=CROSSREF["HasPreprint"])
    has_related_material = PermissibleValue(
        text="has_related_material",
        title="has related material",
        meaning=CROSSREF["HasRelatedMaterial"])
    has_reply = PermissibleValue(
        text="has_reply",
        title="has reply",
        meaning=CROSSREF["HasReply"])
    has_review = PermissibleValue(
        text="has_review",
        title="has review",
        meaning=CROSSREF["HasReview"])
    has_translation = PermissibleValue(
        text="has_translation",
        title="has translation",
        description="Indicates B is a translation of A.",
        meaning=CROSSREF["HasTranslation"])
    has_version = PermissibleValue(
        text="has_version",
        title="has version",
        description="""Indicates A has a version (B). The registered resource such as a software package or code repository has a versioned instance (indicates A has the instance B) e.g. it may be used to relate an un-versioned code repository to one of its specific software versions.""",
        meaning=DATACITE["HasVersion"])
    is_based_on = PermissibleValue(
        text="is_based_on",
        title="is based on",
        meaning=CROSSREF["IsBasedOn"])
    is_basis_for = PermissibleValue(
        text="is_basis_for",
        title="is basis for",
        meaning=CROSSREF["IsBasisFor"])
    is_cited_by = PermissibleValue(
        text="is_cited_by",
        title="is cited by",
        description="Indicates that B includes A in a citation.",
        meaning=DATACITE["IsCitedBy"])
    is_collected_by = PermissibleValue(
        text="is_collected_by",
        title="is collected by",
        description="Indicates that A is collected by B, e.g. a dataset (A) collected using an instrument (B).",
        meaning=DATACITE["IsCollectedBy"])
    is_comment_on = PermissibleValue(
        text="is_comment_on",
        title="is comment on",
        meaning=CROSSREF["IsCommentOn"])
    is_compiled_by = PermissibleValue(
        text="is_compiled_by",
        title="is compiled by",
        description="""Indicates B is used to compile or create A. May be used for software and text, as a compiler can be a computer program or a person.""",
        meaning=DATACITE["IsCompiledBy"])
    is_continued_by = PermissibleValue(
        text="is_continued_by",
        title="is continued by",
        description="Indicates A is continued by the work B.",
        meaning=DATACITE["IsContinuedBy"])
    is_data_basis_for = PermissibleValue(
        text="is_data_basis_for",
        title="is data basis for",
        meaning=CROSSREF["IsDataBasisFor"])
    is_derived_from = PermissibleValue(
        text="is_derived_from",
        title="is derived from",
        description="""Indicates B is a source upon which A is based. IsDerivedFrom should be used for a resource that is a derivative of an original resource. For example, 'A isDerivedFrom B' could describe a dataset (A) derived from a larger dataset (B) where data values have been manipulated from their original state.""",
        meaning=DATACITE["IsDerivedFrom"])
    is_described_by = PermissibleValue(
        text="is_described_by",
        title="is described by",
        description="Indicates A is described by B.",
        meaning=DATACITE["IsDescribedBy"])
    is_documented_by = PermissibleValue(
        text="is_documented_by",
        title="is documented by",
        description="Indicates B is documentation about/explaining A; e.g. points to software documentation.",
        meaning=DATACITE["IsDocumentedBy"])
    is_expression_of = PermissibleValue(
        text="is_expression_of",
        title="is expression of",
        meaning=CROSSREF["IsExpressionOf"])
    is_financed_by = PermissibleValue(
        text="is_financed_by",
        title="is financed by",
        meaning=CROSSREF["IsFinancedBy"])
    is_format_of = PermissibleValue(
        text="is_format_of",
        title="is format of",
        meaning=CROSSREF["IsFormatOf"])
    is_identical_to = PermissibleValue(
        text="is_identical_to",
        title="is identical to",
        description="""Indicates that A is identical to B, for use when there is a need to register two separate instances of the same resource. Should be used for a resource that is the same as the registered resource but is saved in another location, e.g. another institution.""",
        meaning=DATACITE["IsIdenticalTo"])
    is_manifestation_of = PermissibleValue(
        text="is_manifestation_of",
        title="is manifestation of",
        meaning=CROSSREF["IsManifestationOf"])
    is_manuscript_of = PermissibleValue(
        text="is_manuscript_of",
        title="is manuscript of",
        meaning=CROSSREF["IsManuscriptOf"])
    is_metadata_for = PermissibleValue(
        text="is_metadata_for",
        title="is metadata for",
        description="Indicates additional metadata A for a resource B.",
        meaning=DATACITE["IsMetadataFor"])
    is_new_version_of = PermissibleValue(
        text="is_new_version_of",
        title="is new version of",
        description="Indicates A is a new edition of B, where the new edition has been modified or updated.",
        meaning=DATACITE["IsNewVersionOf"])
    is_obsoleted_by = PermissibleValue(
        text="is_obsoleted_by",
        title="is obsoleted by",
        description="Indicates A is replaced by B.",
        meaning=DATACITE["IsObsoletedBy"])
    is_original_form_of = PermissibleValue(
        text="is_original_form_of",
        title="is original form of",
        description="""Indicates A is the original form of B. May be used for different software operating systems or compiler formats, for example.""",
        meaning=DATACITE["IsOriginalFormOf"])
    is_part_of = PermissibleValue(
        text="is_part_of",
        title="is part of",
        description="""Indicates A is a portion of B; may be used for elements of a series. Primarily this relation is applied to container-contained type relationships. May be used for individual software modules; note that code repository-to-version relationships should be modeled using IsVersionOf and HasVersion.""",
        meaning=DATACITE["IsPartOf"])
    is_preprint_of = PermissibleValue(
        text="is_preprint_of",
        title="is preprint of",
        meaning=CROSSREF["IsPreprintOf"])
    is_previous_version_of = PermissibleValue(
        text="is_previous_version_of",
        title="is previous version of",
        description="Indicates A is a previous edition of B.",
        meaning=DATACITE["IsPreviousVersionOf"])
    is_published_in = PermissibleValue(
        text="is_published_in",
        title="is published in",
        description="Indicates A is published inside B, but is independent of other things published inside of B.",
        meaning=DATACITE["IsPublishedIn"])
    is_referenced_by = PermissibleValue(
        text="is_referenced_by",
        title="is referenced by",
        description="Indicates A is used as a source of information by B.",
        meaning=DATACITE["IsReferencedBy"])
    is_related_material = PermissibleValue(
        text="is_related_material",
        title="is related material",
        meaning=CROSSREF["IsRelatedMaterial"])
    is_replaced_by = PermissibleValue(
        text="is_replaced_by",
        title="is replaced by",
        meaning=CROSSREF["IsReplacedBy"])
    is_reply_to = PermissibleValue(
        text="is_reply_to",
        title="is reply to",
        meaning=CROSSREF["IsReplyTo"])
    is_required_by = PermissibleValue(
        text="is_required_by",
        title="is required by",
        description="Indicates A is required by B. May be used to indicate software dependencies.",
        meaning=DATACITE["IsRequiredBy"])
    is_review_of = PermissibleValue(
        text="is_review_of",
        title="is review of",
        meaning=CROSSREF["IsReviewOf"])
    is_reviewed_by = PermissibleValue(
        text="is_reviewed_by",
        title="is reviewed by",
        description="Indicates that A is reviewed by B.",
        meaning=DATACITE["IsReviewedBy"])
    is_same_as = PermissibleValue(
        text="is_same_as",
        title="is same as",
        meaning=CROSSREF["IsSameAs"])
    is_source_of = PermissibleValue(
        text="is_source_of",
        title="is source of",
        description="""Indicates A is a source upon which B is based. IsSourceOf is the original resource from which a derivative resource was created. For example, 'A isSourceOf B' could describe a dataset (A) which acts as the source of a derived dataset (B) where the values have been manipulated.""",
        meaning=DATACITE["IsSourceOf"])
    is_supplement_to = PermissibleValue(
        text="is_supplement_to",
        title="is supplement to",
        description="Indicates that A is a supplement to B.",
        meaning=DATACITE["IsSupplementTo"])
    is_supplemented_by = PermissibleValue(
        text="is_supplemented_by",
        title="is supplemented by",
        description="Indicates that B is a supplement to A.",
        meaning=DATACITE["IsSupplementedBy"])
    is_translation_of = PermissibleValue(
        text="is_translation_of",
        title="is translation of",
        description="Indicates A is a translation of B.",
        meaning=CROSSREF["IsTranslationOf"])
    is_variant_form_of = PermissibleValue(
        text="is_variant_form_of",
        title="is variant form of",
        description="""Indicates A is a variant or different form of B. Use for a different form of one thing. May be used for different software operating systems or compiler formats, for example.""",
        meaning=DATACITE["IsVariantFormOf"])
    is_version_of = PermissibleValue(
        text="is_version_of",
        title="is version of",
        description="""Indicates A is a version of B. The registered resource is an instance of a target resource (indicates that A is an instance of B) e.g. it may be used to relate a specific version of a software package to its software code repository.""",
        meaning=DATACITE["IsVersionOf"])
    obsoletes = PermissibleValue(
        text="obsoletes",
        description="Indicates A replaces B.",
        meaning=DATACITE["Obsoletes"])
    other = PermissibleValue(
        text="other",
        description="""Indicates A is related to B in a way not covered by the other relationship types. Describe the relationship in the 'relationship_type_information' field.""",
        meaning=DATACITE["Other"])
    references = PermissibleValue(
        text="references",
        description="Indicates B is used as a source of information for A.",
        meaning=DATACITE["References"])
    replaces = PermissibleValue(
        text="replaces",
        meaning=CROSSREF["Replaces"])
    requires = PermissibleValue(
        text="requires",
        description="Indicates A requires B. May be used to indicate software dependencies.",
        meaning=DATACITE["Requires"])
    reviews = PermissibleValue(
        text="reviews",
        description="Indicates that A is a review of B.",
        meaning=DATACITE["Reviews"])
    unknown = PermissibleValue(
        text="unknown",
        title="unknown",
        description="The relationship between subject and object is unknown.")

    _defn = EnumDefinition(
        name="ResourceRelationshipType",
        description="""The relationship between two entities. For example, when a PermanentID is used to represent one of CreditMetadata's related_identifiers, the 'relationship_type' field captures the relationship between the resource being registered (A) and this ID (B).""",
    )

class ResourceType(EnumDefinitionImpl):
    """
    The type of resource being represented. Values combine the DataCite resourceTypeGeneral vocabulary (v4.7) with the
    resource types used by Commonmeta, Crossref, and OSTI. Where a resource type exists in DataCite, the DataCite term
    is used.
    """
    article = PermissibleValue(
        text="article",
        description="An article not published in a journal or proceedings, e.g. a magazine or newspaper article.",
        meaning=COMMONMETA["Article"])
    audiovisual = PermissibleValue(
        text="audiovisual",
        description="""A series of visual representations imparting an impression of motion when shown in succession. May or may not include sound.""",
        meaning=DATACITE["Audiovisual"])
    award = PermissibleValue(
        text="award",
        description="""Funding or support provided to an individual or organization to conduct research or academic work, e.g. a grant.""",
        meaning=DATACITE["Award"])
    blog = PermissibleValue(
        text="blog",
        description="A blog; a collection of blog posts.",
        meaning=CROSSREF["blog"])
    blog_post = PermissibleValue(
        text="blog_post",
        description="A single post in a blog.",
        meaning=COMMONMETA["BlogPost"])
    book = PermissibleValue(
        text="book",
        description="""A medium for recording information in the form of writing or images, typically composed of many pages bound together and protected by a cover.""",
        meaning=DATACITE["Book"])
    book_chapter = PermissibleValue(
        text="book_chapter",
        description="One of the main divisions of a book.",
        meaning=DATACITE["BookChapter"])
    book_part = PermissibleValue(
        text="book_part",
        description="A part of a book that is larger than a chapter.",
        meaning=COMMONMETA["BookPart"])
    book_section = PermissibleValue(
        text="book_section",
        description="A section of a book that is smaller than a chapter.",
        meaning=COMMONMETA["BookSection"])
    book_series = PermissibleValue(
        text="book_series",
        description="A series of books.",
        meaning=COMMONMETA["BookSeries"])
    book_set = PermissibleValue(
        text="book_set",
        description="A set of books published together, e.g. a multi-volume work.",
        meaning=COMMONMETA["BookSet"])
    collection = PermissibleValue(
        text="collection",
        description="""An aggregation of resources, which may encompass collections of one resource type as well as those of mixed types.""",
        meaning=DATACITE["Collection"])
    component = PermissibleValue(
        text="component",
        description="A component of another resource, e.g. a figure, table, or supplementary file.",
        meaning=COMMONMETA["Component"])
    computational_notebook = PermissibleValue(
        text="computational_notebook",
        description="A virtual notebook environment used for literate programming.",
        meaning=DATACITE["ComputationalNotebook"])
    conference_paper = PermissibleValue(
        text="conference_paper",
        description="Article that is written with the goal of being accepted to a conference.",
        meaning=DATACITE["ConferencePaper"])
    conference_proceeding = PermissibleValue(
        text="conference_proceeding",
        description="Collection of academic papers published in the context of an academic conference.",
        meaning=DATACITE["ConferenceProceeding"])
    data_paper = PermissibleValue(
        text="data_paper",
        description="""A factual and objective publication with a focused intent to identify and describe specific data, sets of data, or data collections to facilitate discoverability.""",
        meaning=DATACITE["DataPaper"])
    database = PermissibleValue(
        text="database",
        description="A database, i.e. an organized collection of datasets or records.",
        meaning=COMMONMETA["Database"])
    dataset = PermissibleValue(
        text="dataset",
        description="Data encoded in a defined structure.",
        meaning=SCHEMA["Dataset"])
    dissertation = PermissibleValue(
        text="dissertation",
        description="""A written essay, treatise, or thesis, especially one written by a candidate for the degree of Doctor of Philosophy.""",
        meaning=DATACITE["Dissertation"])
    document = PermissibleValue(
        text="document",
        description="A document that does not fit into the other text-based categories.",
        meaning=COMMONMETA["Document"])
    entry = PermissibleValue(
        text="entry",
        description="An entry in a reference work, e.g. an encyclopedia or dictionary.",
        meaning=COMMONMETA["Entry"])
    event = PermissibleValue(
        text="event",
        description="A non-persistent, time-based occurrence.",
        meaning=DATACITE["Event"])
    image = PermissibleValue(
        text="image",
        description="A visual representation other than text.",
        meaning=DATACITE["Image"])
    instrument = PermissibleValue(
        text="instrument",
        description="A device, tool or apparatus used to obtain, measure and/or analyze data.",
        meaning=DATACITE["Instrument"])
    interactive_resource = PermissibleValue(
        text="interactive_resource",
        description="A resource requiring interaction from the user to be understood, executed, or experienced.",
        meaning=DATACITE["InteractiveResource"])
    journal = PermissibleValue(
        text="journal",
        description="""A scholarly publication consisting of articles that is published regularly throughout the year.""",
        meaning=DATACITE["Journal"])
    journal_article = PermissibleValue(
        text="journal_article",
        description="A written composition on a topic of interest, which forms a separate part of a journal.",
        meaning=DATACITE["JournalArticle"])
    journal_issue = PermissibleValue(
        text="journal_issue",
        description="An issue of a journal.",
        meaning=COMMONMETA["JournalIssue"])
    journal_volume = PermissibleValue(
        text="journal_volume",
        description="A volume of a journal.",
        meaning=COMMONMETA["JournalVolume"])
    letter = PermissibleValue(
        text="letter",
        description="A short communication, e.g. a letter to the editor.",
        meaning=CROSSREF["letter"])
    model = PermissibleValue(
        text="model",
        description="""An abstract, conceptual, graphical, mathematical or visualization model that represents empirical objects, phenomena, or physical processes.""",
        meaning=DATACITE["Model"])
    output_management_plan = PermissibleValue(
        text="output_management_plan",
        description="""A formal document that outlines how research outputs are to be handled both during a research project and after the project is completed, e.g. a data management plan.""",
        meaning=DATACITE["OutputManagementPlan"])
    patent = PermissibleValue(
        text="patent",
        description="A patent or patent application.",
        meaning=CROSSREF["patent"])
    peer_review = PermissibleValue(
        text="peer_review",
        description="Evaluation of scientific, academic, or professional work by others working in the same field.",
        meaning=DATACITE["PeerReview"])
    physical_object = PermissibleValue(
        text="physical_object",
        description="An inanimate, three-dimensional object or substance, e.g. a physical sample.",
        meaning=DATACITE["PhysicalObject"])
    poster = PermissibleValue(
        text="poster",
        description="A visual presentation of research, typically displayed at a conference.",
        meaning=DATACITE["Poster"])
    preprint = PermissibleValue(
        text="preprint",
        description="""A version of a scholarly or scientific paper that precedes formal peer review and publication in a peer-reviewed scholarly or scientific journal.""",
        meaning=DATACITE["Preprint"])
    presentation = PermissibleValue(
        text="presentation",
        description="A set of slides or other material used to deliver a talk.",
        meaning=DATACITE["Presentation"])
    proceedings_series = PermissibleValue(
        text="proceedings_series",
        description="A series of conference proceedings.",
        meaning=COMMONMETA["ProceedingsSeries"])
    project = PermissibleValue(
        text="project",
        description="""A planned endeavor or activity, frequently collaborative, intended to achieve a particular aim using allocated resources such as budget, time, and expertise.""",
        meaning=DATACITE["Project"])
    protocol = PermissibleValue(
        text="protocol",
        description="A detailed description of the procedures used in an experiment or study.",
        meaning=CROSSREF["protocol"])
    registered_report = PermissibleValue(
        text="registered_report",
        description="A study design and analysis plan that is peer reviewed before the research is conducted.",
        meaning=CROSSREF["registered_report"])
    report = PermissibleValue(
        text="report",
        description="""A document that presents information in an organized format for a specific audience and purpose, e.g. a technical report.""",
        meaning=DATACITE["Report"])
    report_component = PermissibleValue(
        text="report_component",
        description="A component of a report, e.g. a chapter.",
        meaning=COMMONMETA["ReportComponent"])
    report_series = PermissibleValue(
        text="report_series",
        description="A series of reports.",
        meaning=COMMONMETA["ReportSeries"])
    service = PermissibleValue(
        text="service",
        description="""An organized system of apparatus, appliances, staff, etc., for supplying some function(s) required by end users.""",
        meaning=DATACITE["Service"])
    software = PermissibleValue(
        text="software",
        description="""A computer program other than a computational notebook, in either source code (text) or compiled form.""",
        meaning=DATACITE["Software"])
    sound = PermissibleValue(
        text="sound",
        description="A resource primarily intended to be heard.",
        meaning=DATACITE["Sound"])
    standard = PermissibleValue(
        text="standard",
        description="""Something established by authority, custom, or general consent as a model, example, or point of reference.""",
        meaning=DATACITE["Standard"])
    study_registration = PermissibleValue(
        text="study_registration",
        description="""A detailed, time-stamped description of a research plan, often openly shared in a registry or published in a journal before the study is conducted.""",
        meaning=DATACITE["StudyRegistration"])
    text = PermissibleValue(
        text="text",
        description="""A resource consisting primarily of words for reading that is not covered by any other textual resource type.""",
        meaning=DATACITE["Text"])
    web_page = PermissibleValue(
        text="web_page",
        description="A web page or web site.",
        meaning=COMMONMETA["WebPage"])
    workflow = PermissibleValue(
        text="workflow",
        description="""A structured series of steps which can be executed to produce a final outcome, allowing users a means to specify and enact their work in a more reproducible manner.""",
        meaning=DATACITE["Workflow"])
    other = PermissibleValue(
        text="other",
        description="""A resource that does not fit into any of the other categories. Describe the resource type in the 'resource_type_detail' field.""",
        meaning=DATACITE["Other"])

    _defn = EnumDefinition(
        name="ResourceType",
        description="""The type of resource being represented. Values combine the DataCite resourceTypeGeneral vocabulary (v4.7) with the resource types used by Commonmeta, Crossref, and OSTI. Where a resource type exists in DataCite, the DataCite term is used.""",
    )

class TitleType(EnumDefinitionImpl):
    """
    The type of title being represented.
    """
    subtitle = PermissibleValue(
        text="subtitle",
        description="Any subtitle for the resource.")
    alternative_title = PermissibleValue(
        text="alternative_title",
        description="Other title(s) or names for the resource.")
    translated_title = PermissibleValue(
        text="translated_title",
        description="Translation of the title into another language.")
    other = PermissibleValue(
        text="other",
        description="Anything that doesn't fit into the above categories.")

    _defn = EnumDefinition(
        name="TitleType",
        description="The type of title being represented.",
    )

class ContigCollectionTypeEnum(EnumDefinitionImpl):
    """
    Kind of contig collection, using the values and descriptions of KBase CDM ContigCollectionType.
    """
    isolate = PermissibleValue(
        text="isolate",
        description="Sequences assembled from DNA of isolated organism.")
    mag = PermissibleValue(
        text="mag",
        title="Metagenome-Assembled Genome",
        description="Sequences assembled from DNA of mixed community and binned.",
        meaning=MIXS["0010011"])
    metagenome = PermissibleValue(
        text="metagenome",
        description="Sequences assembled from DNA of mixed community.",
        meaning=MIXS["0010007"])
    metatranscriptome = PermissibleValue(
        text="metatranscriptome",
        description="Sequences assembled from RNA of mixed community.")
    sag = PermissibleValue(
        text="sag",
        title="Single Amplified Genome",
        description="Sequences assembled from DNA of single cell.",
        meaning=MIXS["0010010"])
    virus = PermissibleValue(
        text="virus",
        description="Sequences assembled from uncultivated virus genome (DNA/RNA).",
        meaning=MIXS["0010012"])
    marker = PermissibleValue(
        text="marker",
        description="Sequences from targeted region of DNA.")

    _defn = EnumDefinition(
        name="ContigCollectionTypeEnum",
        description="Kind of contig collection, using the values and descriptions of KBase CDM ContigCollectionType.",
    )

class ScoreTypeEnum(EnumDefinitionImpl):
    """
    Kind of number in a feature's score column.
    """
    bit_score = PermissibleValue(
        text="bit_score",
        title="Bit score",
        description="A score normalised so that scores from different searches compare, in bits.",
        meaning=EDAM["data_2335"])
    e_value = PermissibleValue(
        text="e_value",
        title="E-value",
        description="Expected number of hits at least this good by chance.",
        meaning=EDAM["data_1667"])
    p_value = PermissibleValue(
        text="p_value",
        title="P-value",
        description="Probability of a result at least this extreme by chance.",
        meaning=EDAM["data_1669"])
    score = PermissibleValue(
        text="score",
        description="A tool-specific score of no more specific kind.",
        meaning=EDAM["data_1772"])

    _defn = EnumDefinition(
        name="ScoreTypeEnum",
        description="Kind of number in a feature's score column.",
    )

class MethodEnum(EnumDefinitionImpl):
    """
    Annotation method or reference database that produced an evidence hit.
    """
    pfam = PermissibleValue(
        text="pfam",
        description="Pfam protein families, https://www.ebi.ac.uk/interpro/entry/pfam/")
    cog = PermissibleValue(
        text="cog",
        description="Clusters of Orthologous Genes, https://www.ncbi.nlm.nih.gov/research/cog/")
    tigrfam = PermissibleValue(
        text="tigrfam",
        description="TIGRFAMs protein families, https://www.ncbi.nlm.nih.gov/genome/annotation_prok/tigrfams/")
    smart = PermissibleValue(
        text="smart",
        description="SMART protein domains, https://smart.embl.de/")
    supfam = PermissibleValue(
        text="supfam",
        description="SUPERFAMILY structural domain assignments, https://supfam.org/")
    cath_funfam = PermissibleValue(
        text="cath_funfam",
        description="CATH functional families (FunFams), https://www.cathdb.info/")
    ko_ec = PermissibleValue(
        text="ko_ec",
        description="""KEGG Orthology assignments and the EC numbers that come with them, https://www.genome.jp/kegg/ko.html""")
    tmhmm = PermissibleValue(
        text="tmhmm",
        description="TMHMM transmembrane helix predictions.")
    signalp = PermissibleValue(
        text="signalp",
        description="SignalP signal peptide predictions.")

    _defn = EnumDefinition(
        name="MethodEnum",
        description="Annotation method or reference database that produced an evidence hit.",
    )

class TopologyEnum(EnumDefinitionImpl):
    """
    Reference topology used by location validation and distance queries.
    """
    linear = PermissibleValue(
        text="linear",
        description="Linear reference with no origin wrap.")
    circular = PermissibleValue(
        text="circular",
        description="Circular reference whose final base is adjacent to base one.")

    _defn = EnumDefinition(
        name="TopologyEnum",
        description="Reference topology used by location validation and distance queries.",
    )

class LocationOperatorEnum(EnumDefinitionImpl):
    """
    Relationship between ordered location parts.
    """
    single = PermissibleValue(
        text="single",
        description="One interval.")
    join = PermissibleValue(
        text="join",
        description="Parts are joined end to end.")
    order = PermissibleValue(
        text="order",
        description="Parts have known order without asserting a joined sequence.")

    _defn = EnumDefinition(
        name="LocationOperatorEnum",
        description="Relationship between ordered location parts.",
    )

class EndpointStatusEnum(EnumDefinitionImpl):
    """
    Relationship of the true endpoint to the reported position.
    """
    exact = PermissibleValue(
        text="exact",
        description="Exact coordinate.")
    before = PermissibleValue(
        text="before",
        description="Endpoint is before the reported coordinate, possibly outside the presented sequence.")
    after = PermissibleValue(
        text="after",
        description="Endpoint is after the reported coordinate, possibly outside the presented sequence.")

    _defn = EnumDefinition(
        name="EndpointStatusEnum",
        description="Relationship of the true endpoint to the reported position.",
    )

class StrandEnum(EnumDefinitionImpl):
    """
    GFF3 column-7 strand values.
    """
    _defn = EnumDefinition(
        name="StrandEnum",
        description="GFF3 column-7 strand values.",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "+",
            PermissibleValue(
                text="+",
                description="Plus/forward strand."))
        setattr(cls, "-",
            PermissibleValue(
                text="-",
                description="Minus/reverse strand."))
        setattr(cls, ".",
            PermissibleValue(
                text=".",
                description="Not stranded (GFF3 default)."))
        setattr(cls, "?",
            PermissibleValue(
                text="?",
                description="Strand is relevant but unknown (GFF3 allowance)."))

class CoordinateSystemEnum(EnumDefinitionImpl):
    """
    Which coordinate space a SequenceFeature's start/end are measured in.
    """
    contig = PermissibleValue(
        text="contig",
        description="start/end are nucleotide positions on the referenced Contig.")
    protein = PermissibleValue(
        text="protein",
        description="""start/end are amino-acid positions within the parent feature's translated sequence, not nucleotide positions on any contig.""")

    _defn = EnumDefinition(
        name="CoordinateSystemEnum",
        description="Which coordinate space a SequenceFeature's start/end are measured in.",
    )

class MaterialProcessingEnum(EnumDefinitionImpl):
    """
    A set of labels for common processes that involve the transformation of physical materials.
    """
    extraction = PermissibleValue(text="extraction")
    pooling = PermissibleValue(text="pooling")
    mixing = PermissibleValue(text="mixing")
    fractionation = PermissibleValue(text="fractionation")
    filtration = PermissibleValue(text="filtration")
    cultivation = PermissibleValue(text="cultivation")

    _defn = EnumDefinition(
        name="MaterialProcessingEnum",
        description="A set of labels for common processes that involve the transformation of physical materials.",
    )

class DataGenerationEnum(EnumDefinitionImpl):
    """
    A set of labels for common processes that involve the generation of data about physical entities.
    """
    nucleic_acid_sequencing = PermissibleValue(text="nucleic_acid_sequencing")
    mass_spectrometry = PermissibleValue(text="mass_spectrometry")
    imaging = PermissibleValue(text="imaging")

    _defn = EnumDefinition(
        name="DataGenerationEnum",
        description="A set of labels for common processes that involve the generation of data about physical entities.",
    )

class DataTransformationEnum(EnumDefinitionImpl):
    """
    A set of labels for common processes that involve the transformation of data.
    """
    annotation = PermissibleValue(text="annotation")
    assembly = PermissibleValue(text="assembly")
    taxonomy_analysis = PermissibleValue(text="taxonomy_analysis")
    molecular_formula_assignment = PermissibleValue(text="molecular_formula_assignment")

    _defn = EnumDefinition(
        name="DataTransformationEnum",
        description="A set of labels for common processes that involve the transformation of data.",
    )

class MappingPredicateEnum(EnumDefinitionImpl):
    """
    SKOS match relations, the predicate vocabulary SSSOM uses.
    """
    exactMatch = PermissibleValue(
        text="exactMatch",
        meaning=SKOS["exactMatch"])
    closeMatch = PermissibleValue(
        text="closeMatch",
        meaning=SKOS["closeMatch"])
    broadMatch = PermissibleValue(
        text="broadMatch",
        description="The object is broader than the subject.",
        meaning=SKOS["broadMatch"])
    narrowMatch = PermissibleValue(
        text="narrowMatch",
        description="The object is narrower than the subject.",
        meaning=SKOS["narrowMatch"])
    relatedMatch = PermissibleValue(
        text="relatedMatch",
        meaning=SKOS["relatedMatch"])

    _defn = EnumDefinition(
        name="MappingPredicateEnum",
        description="SKOS match relations, the predicate vocabulary SSSOM uses.",
    )

# Slots
class slots:
    pass

slots.id = Slot(uri=SCHEMA.identifier, name="id", curie=SCHEMA.curie('identifier'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.id, domain=None, range=URIRef)

slots.name = Slot(uri=SCHEMA.name, name="name", curie=SCHEMA.curie('name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.name, domain=None, range=Optional[str])

slots.description = Slot(uri=SCHEMA.description, name="description", curie=SCHEMA.curie('description'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.description, domain=None, range=Optional[str])

slots.feature_of_interest = Slot(uri=BRIDGE_CENTRAL_SCHEMA.feature_of_interest, name="feature_of_interest", curie=BRIDGE_CENTRAL_SCHEMA.curie('feature_of_interest'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.feature_of_interest, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.numeric_value = Slot(uri=BRIDGE_CENTRAL_SCHEMA.numeric_value, name="numeric_value", curie=BRIDGE_CENTRAL_SCHEMA.curie('numeric_value'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.numeric_value, domain=None, range=Optional[float])

slots.measurement_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.measurement_id, name="measurement_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('measurement_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.measurement_id, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.observed_property = Slot(uri=BRIDGE_CENTRAL_SCHEMA.observed_property, name="observed_property", curie=BRIDGE_CENTRAL_SCHEMA.curie('observed_property'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.observed_property, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^bridge_property:[a-z0-9_]+$'))

slots.property_label = Slot(uri=BRIDGE_CENTRAL_SCHEMA.property_label, name="property_label", curie=BRIDGE_CENTRAL_SCHEMA.curie('property_label'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.property_label, domain=None, range=Optional[str])

slots.raw_value = Slot(uri=BRIDGE_CENTRAL_SCHEMA.raw_value, name="raw_value", curie=BRIDGE_CENTRAL_SCHEMA.curie('raw_value'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.raw_value, domain=None, range=Optional[str])

slots.minimum_numeric_value = Slot(uri=BRIDGE_CENTRAL_SCHEMA.minimum_numeric_value, name="minimum_numeric_value", curie=BRIDGE_CENTRAL_SCHEMA.curie('minimum_numeric_value'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.minimum_numeric_value, domain=None, range=Optional[float])

slots.maximum_numeric_value = Slot(uri=BRIDGE_CENTRAL_SCHEMA.maximum_numeric_value, name="maximum_numeric_value", curie=BRIDGE_CENTRAL_SCHEMA.curie('maximum_numeric_value'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.maximum_numeric_value, domain=None, range=Optional[float])

slots.unit = Slot(uri=BRIDGE_CENTRAL_SCHEMA.unit, name="unit", curie=BRIDGE_CENTRAL_SCHEMA.curie('unit'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.unit, domain=None, range=Optional[str],
                   pattern=re.compile(r'^[!-~]+$'))

slots.unit_basis = Slot(uri=BRIDGE_CENTRAL_SCHEMA.unit_basis, name="unit_basis", curie=BRIDGE_CENTRAL_SCHEMA.curie('unit_basis'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.unit_basis, domain=None, range=Optional[str])

slots.coded_value = Slot(uri=BRIDGE_CENTRAL_SCHEMA.coded_value, name="coded_value", curie=BRIDGE_CENTRAL_SCHEMA.curie('coded_value'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.coded_value, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.comparator = Slot(uri=BRIDGE_CENTRAL_SCHEMA.comparator, name="comparator", curie=BRIDGE_CENTRAL_SCHEMA.curie('comparator'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.comparator, domain=None, range=Optional[Union[str, "ComparatorEnum"]])

slots.statistic = Slot(uri=BRIDGE_CENTRAL_SCHEMA.statistic, name="statistic", curie=BRIDGE_CENTRAL_SCHEMA.curie('statistic'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.statistic, domain=None, range=Optional[Union[str, "StatisticEnum"]])

slots.standard_deviation = Slot(uri=BRIDGE_CENTRAL_SCHEMA.standard_deviation, name="standard_deviation", curie=BRIDGE_CENTRAL_SCHEMA.curie('standard_deviation'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.standard_deviation, domain=None, range=Optional[float])

slots.sample_size = Slot(uri=BRIDGE_CENTRAL_SCHEMA.sample_size, name="sample_size", curie=BRIDGE_CENTRAL_SCHEMA.curie('sample_size'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.sample_size, domain=None, range=Optional[int])

slots.value_role = Slot(uri=BRIDGE_CENTRAL_SCHEMA.value_role, name="value_role", curie=BRIDGE_CENTRAL_SCHEMA.curie('value_role'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.value_role, domain=None, range=Optional[Union[str, "ValueRoleEnum"]])

slots.value_qualifier = Slot(uri=BRIDGE_CENTRAL_SCHEMA.value_qualifier, name="value_qualifier", curie=BRIDGE_CENTRAL_SCHEMA.curie('value_qualifier'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.value_qualifier, domain=None, range=Optional[Union[str, "ValueQualifierEnum"]])

slots.missing_value_reason = Slot(uri=BRIDGE_CENTRAL_SCHEMA.missing_value_reason, name="missing_value_reason", curie=BRIDGE_CENTRAL_SCHEMA.curie('missing_value_reason'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.missing_value_reason, domain=None, range=Optional[Union[str, "MissingValueReasonEnum"]])

slots.measurement_method = Slot(uri=BRIDGE_CENTRAL_SCHEMA.measurement_method, name="measurement_method", curie=BRIDGE_CENTRAL_SCHEMA.curie('measurement_method'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.measurement_method, domain=None, range=Optional[str])

slots.instrument = Slot(uri=BRIDGE_CENTRAL_SCHEMA.instrument, name="instrument", curie=BRIDGE_CENTRAL_SCHEMA.curie('instrument'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.instrument, domain=None, range=Optional[str])

slots.observed_time = Slot(uri=BRIDGE_CENTRAL_SCHEMA.observed_time, name="observed_time", curie=BRIDGE_CENTRAL_SCHEMA.curie('observed_time'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.observed_time, domain=None, range=Optional[Union[str, PartialDateTime]])

slots.observed_start_time = Slot(uri=BRIDGE_CENTRAL_SCHEMA.observed_start_time, name="observed_start_time", curie=BRIDGE_CENTRAL_SCHEMA.curie('observed_start_time'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.observed_start_time, domain=None, range=Optional[Union[str, PartialDateTime]])

slots.observed_end_time = Slot(uri=BRIDGE_CENTRAL_SCHEMA.observed_end_time, name="observed_end_time", curie=BRIDGE_CENTRAL_SCHEMA.curie('observed_end_time'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.observed_end_time, domain=None, range=Optional[Union[str, PartialDateTime]])

slots.source_system = Slot(uri=BRIDGE_CENTRAL_SCHEMA.source_system, name="source_system", curie=BRIDGE_CENTRAL_SCHEMA.curie('source_system'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.source_system, domain=None, range=Optional[str])

slots.source_record_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.source_record_id, name="source_record_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('source_record_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.source_record_id, domain=None, range=Optional[str])

slots.source_field = Slot(uri=BRIDGE_CENTRAL_SCHEMA.source_field, name="source_field", curie=BRIDGE_CENTRAL_SCHEMA.curie('source_field'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.source_field, domain=None, range=Optional[str])

slots.quality_flag = Slot(uri=BRIDGE_CENTRAL_SCHEMA.quality_flag, name="quality_flag", curie=BRIDGE_CENTRAL_SCHEMA.curie('quality_flag'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.quality_flag, domain=None, range=Optional[str])

slots.derived_from_samples = Slot(uri=BRIDGE_CENTRAL_SCHEMA.derived_from_samples, name="derived_from_samples", curie=BRIDGE_CENTRAL_SCHEMA.curie('derived_from_samples'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.derived_from_samples, domain=None, range=Optional[Union[Union[str, SampleId], list[Union[str, SampleId]]]])

slots.sample_of = Slot(uri=BRIDGE_CENTRAL_SCHEMA.sample_of, name="sample_of", curie=BRIDGE_CENTRAL_SCHEMA.curie('sample_of'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.sample_of, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.taxon_rank = Slot(uri=BRIDGE_CENTRAL_SCHEMA.taxon_rank, name="taxon_rank", curie=BRIDGE_CENTRAL_SCHEMA.curie('taxon_rank'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.taxon_rank, domain=None, range=Optional[Union[str, "TaxonRankEnum"]])

slots.common_names = Slot(uri=BRIDGE_CENTRAL_SCHEMA.common_names, name="common_names", curie=BRIDGE_CENTRAL_SCHEMA.curie('common_names'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.common_names, domain=None, range=Optional[Union[str, list[str]]])

slots.parent_taxon = Slot(uri=BRIDGE_CENTRAL_SCHEMA.parent_taxon, name="parent_taxon", curie=BRIDGE_CENTRAL_SCHEMA.curie('parent_taxon'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.parent_taxon, domain=None, range=Optional[Union[str, NCBITaxonId]])

slots.classified_as = Slot(uri=BRIDGE_CENTRAL_SCHEMA.classified_as, name="classified_as", curie=BRIDGE_CENTRAL_SCHEMA.curie('classified_as'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.classified_as, domain=None, range=Union[str, NCBITaxonId])

slots.derived_from_strains = Slot(uri=BRIDGE_CENTRAL_SCHEMA.derived_from_strains, name="derived_from_strains", curie=BRIDGE_CENTRAL_SCHEMA.curie('derived_from_strains'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.derived_from_strains, domain=None, range=Optional[Union[Union[str, StrainId], list[Union[str, StrainId]]]])

slots.alternative_names = Slot(uri=BRIDGE_CENTRAL_SCHEMA.alternative_names, name="alternative_names", curie=BRIDGE_CENTRAL_SCHEMA.curie('alternative_names'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.alternative_names, domain=None, range=Optional[Union[str, list[str]]])

slots.source_accessions = Slot(uri=BRIDGE_CENTRAL_SCHEMA.source_accessions, name="source_accessions", curie=BRIDGE_CENTRAL_SCHEMA.curie('source_accessions'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.source_accessions, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.genotype_of_strains = Slot(uri=BRIDGE_CENTRAL_SCHEMA.genotype_of_strains, name="genotype_of_strains", curie=BRIDGE_CENTRAL_SCHEMA.curie('genotype_of_strains'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.genotype_of_strains, domain=None, range=Optional[Union[Union[str, StrainId], list[Union[str, StrainId]]]])

slots.genomic_background = Slot(uri=BRIDGE_CENTRAL_SCHEMA.genomic_background, name="genomic_background", curie=BRIDGE_CENTRAL_SCHEMA.curie('genomic_background'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.genomic_background, domain=None, range=Optional[Union[str, StrainId]])

slots.chromosome = Slot(uri=BRIDGE_CENTRAL_SCHEMA.chromosome, name="chromosome", curie=BRIDGE_CENTRAL_SCHEMA.curie('chromosome'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.chromosome, domain=None, range=Optional[str])

slots.position = Slot(uri=BRIDGE_CENTRAL_SCHEMA.position, name="position", curie=BRIDGE_CENTRAL_SCHEMA.curie('position'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.position, domain=None, range=Optional[int])

slots.reference_allele = Slot(uri=BRIDGE_CENTRAL_SCHEMA.reference_allele, name="reference_allele", curie=BRIDGE_CENTRAL_SCHEMA.curie('reference_allele'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.reference_allele, domain=None, range=Optional[str])

slots.alternate_allele = Slot(uri=BRIDGE_CENTRAL_SCHEMA.alternate_allele, name="alternate_allele", curie=BRIDGE_CENTRAL_SCHEMA.curie('alternate_allele'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.alternate_allele, domain=None, range=Optional[str])

slots.reference_assembly = Slot(uri=BRIDGE_CENTRAL_SCHEMA.reference_assembly, name="reference_assembly", curie=BRIDGE_CENTRAL_SCHEMA.curie('reference_assembly'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.reference_assembly, domain=None, range=Optional[str])

slots.taxon = Slot(uri=BRIDGE_CENTRAL_SCHEMA.taxon, name="taxon", curie=BRIDGE_CENTRAL_SCHEMA.curie('taxon'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.taxon, domain=None, range=Union[str, NCBITaxonId])

slots.unique_name = Slot(uri=BRIDGE_CENTRAL_SCHEMA.unique_name, name="unique_name", curie=BRIDGE_CENTRAL_SCHEMA.curie('unique_name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.unique_name, domain=None, range=Optional[str])

slots.name_class = Slot(uri=BRIDGE_CENTRAL_SCHEMA.name_class, name="name_class", curie=BRIDGE_CENTRAL_SCHEMA.curie('name_class'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.name_class, domain=None, range=Union[str, "TaxonNameClassEnum"])

slots.genotype = Slot(uri=BRIDGE_CENTRAL_SCHEMA.genotype, name="genotype", curie=BRIDGE_CENTRAL_SCHEMA.curie('genotype'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.genotype, domain=None, range=Union[str, GenotypeId])

slots.variant = Slot(uri=BRIDGE_CENTRAL_SCHEMA.variant, name="variant", curie=BRIDGE_CENTRAL_SCHEMA.curie('variant'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.variant, domain=None, range=Union[str, VariantId])

slots.zygosity = Slot(uri=BRIDGE_CENTRAL_SCHEMA.zygosity, name="zygosity", curie=BRIDGE_CENTRAL_SCHEMA.curie('zygosity'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.zygosity, domain=None, range=Optional[Union[str, "ZygosityEnum"]])

slots.reference_publications = Slot(uri=BRIDGE_CENTRAL_SCHEMA.reference_publications, name="reference_publications", curie=BRIDGE_CENTRAL_SCHEMA.curie('reference_publications'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.reference_publications, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.source_location_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.source_location_id, name="source_location_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('source_location_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.source_location_id, domain=None, range=Optional[str])

slots.physical_feature_type = Slot(uri=BRIDGE_CENTRAL_SCHEMA.physical_feature_type, name="physical_feature_type", curie=BRIDGE_CENTRAL_SCHEMA.curie('physical_feature_type'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.physical_feature_type, domain=None, range=Optional[str])

slots.physical_feature_shape = Slot(uri=BRIDGE_CENTRAL_SCHEMA.physical_feature_shape, name="physical_feature_shape", curie=BRIDGE_CENTRAL_SCHEMA.curie('physical_feature_shape'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.physical_feature_shape, domain=None, range=Optional[Union[str, "FeatureShapeEnum"]])

slots.parent_physical_feature = Slot(uri=BRIDGE_CENTRAL_SCHEMA.parent_physical_feature, name="parent_physical_feature", curie=BRIDGE_CENTRAL_SCHEMA.curie('parent_physical_feature'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.parent_physical_feature, domain=None, range=Optional[Union[str, PhysicalFeatureId]])

slots.latitude = Slot(uri=BRIDGE_CENTRAL_SCHEMA.latitude, name="latitude", curie=BRIDGE_CENTRAL_SCHEMA.curie('latitude'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.latitude, domain=None, range=Optional[float])

slots.longitude = Slot(uri=BRIDGE_CENTRAL_SCHEMA.longitude, name="longitude", curie=BRIDGE_CENTRAL_SCHEMA.curie('longitude'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.longitude, domain=None, range=Optional[float])

slots.alt_coordinate_x = Slot(uri=BRIDGE_CENTRAL_SCHEMA.alt_coordinate_x, name="alt_coordinate_x", curie=BRIDGE_CENTRAL_SCHEMA.curie('alt_coordinate_x'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.alt_coordinate_x, domain=None, range=Optional[float])

slots.alt_coordinate_y = Slot(uri=BRIDGE_CENTRAL_SCHEMA.alt_coordinate_y, name="alt_coordinate_y", curie=BRIDGE_CENTRAL_SCHEMA.curie('alt_coordinate_y'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.alt_coordinate_y, domain=None, range=Optional[float])

slots.alt_coordinate_reference_system = Slot(uri=BRIDGE_CENTRAL_SCHEMA.alt_coordinate_reference_system, name="alt_coordinate_reference_system", curie=BRIDGE_CENTRAL_SCHEMA.curie('alt_coordinate_reference_system'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.alt_coordinate_reference_system, domain=None, range=Optional[str])

slots.alt_coordinate_unit = Slot(uri=BRIDGE_CENTRAL_SCHEMA.alt_coordinate_unit, name="alt_coordinate_unit", curie=BRIDGE_CENTRAL_SCHEMA.curie('alt_coordinate_unit'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.alt_coordinate_unit, domain=None, range=Optional[Union[str, "AltCoordinateUnitEnum"]])

slots.location_confidence = Slot(uri=BRIDGE_CENTRAL_SCHEMA.location_confidence, name="location_confidence", curie=BRIDGE_CENTRAL_SCHEMA.curie('location_confidence'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.location_confidence, domain=None, range=Optional[Union[str, "LocationConfidenceEnum"]])

slots.location_coordinates = Slot(uri=BRIDGE_CENTRAL_SCHEMA.location_coordinates, name="location_coordinates", curie=BRIDGE_CENTRAL_SCHEMA.curie('location_coordinates'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.location_coordinates, domain=None, range=Optional[str],
                   pattern=re.compile(r'^[ \t\r\n]*(?:\[[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*,[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*\]|\[[ \t\r\n]*\[[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*,[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*\](?:[ \t\r\n]*,[ \t\r\n]*\[[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*,[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*\])*[ \t\r\n]*\]|\[[ \t\r\n]*\[[ \t\r\n]*\[[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*,[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*\](?:[ \t\r\n]*,[ \t\r\n]*\[[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*,[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*\])*[ \t\r\n]*\](?:[ \t\r\n]*,[ \t\r\n]*\[[ \t\r\n]*\[[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*,[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*\](?:[ \t\r\n]*,[ \t\r\n]*\[[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*,[ \t\r\n]*-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?[ \t\r\n]*\])*[ \t\r\n]*\])*[ \t\r\n]*\])[ \t\r\n]*$'))

slots.location_accuracy = Slot(uri=BRIDGE_CENTRAL_SCHEMA.location_accuracy, name="location_accuracy", curie=BRIDGE_CENTRAL_SCHEMA.curie('location_accuracy'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.location_accuracy, domain=None, range=Optional[str])

slots.elevation = Slot(uri=BRIDGE_CENTRAL_SCHEMA.elevation, name="elevation", curie=BRIDGE_CENTRAL_SCHEMA.curie('elevation'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.elevation, domain=None, range=Optional[float])

slots.elevation_datum = Slot(uri=BRIDGE_CENTRAL_SCHEMA.elevation_datum, name="elevation_datum", curie=BRIDGE_CENTRAL_SCHEMA.curie('elevation_datum'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.elevation_datum, domain=None, range=Optional[Union[str, "ElevationDatumEnum"]])

slots.vertical_position = Slot(uri=BRIDGE_CENTRAL_SCHEMA.vertical_position, name="vertical_position", curie=BRIDGE_CENTRAL_SCHEMA.curie('vertical_position'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.vertical_position, domain=None, range=Optional[float])

slots.vertical_position_bottom = Slot(uri=BRIDGE_CENTRAL_SCHEMA.vertical_position_bottom, name="vertical_position_bottom", curie=BRIDGE_CENTRAL_SCHEMA.curie('vertical_position_bottom'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.vertical_position_bottom, domain=None, range=Optional[float])

slots.vertical_position_top = Slot(uri=BRIDGE_CENTRAL_SCHEMA.vertical_position_top, name="vertical_position_top", curie=BRIDGE_CENTRAL_SCHEMA.curie('vertical_position_top'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.vertical_position_top, domain=None, range=Optional[float])

slots.vertical_position_reference = Slot(uri=BRIDGE_CENTRAL_SCHEMA.vertical_position_reference, name="vertical_position_reference", curie=BRIDGE_CENTRAL_SCHEMA.curie('vertical_position_reference'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.vertical_position_reference, domain=None, range=Optional[Union[str, "VerticalPositionReferenceEnum"]])

slots.location_alias = Slot(uri=BRIDGE_CENTRAL_SCHEMA.location_alias, name="location_alias", curie=BRIDGE_CENTRAL_SCHEMA.curie('location_alias'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.location_alias, domain=None, range=Optional[str])

slots.coordinate_measurement_method = Slot(uri=BRIDGE_CENTRAL_SCHEMA.coordinate_measurement_method, name="coordinate_measurement_method", curie=BRIDGE_CENTRAL_SCHEMA.curie('coordinate_measurement_method'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.coordinate_measurement_method, domain=None, range=Optional[str])

slots.location_information_source = Slot(uri=BRIDGE_CENTRAL_SCHEMA.location_information_source, name="location_information_source", curie=BRIDGE_CENTRAL_SCHEMA.curie('location_information_source'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.location_information_source, domain=None, range=Optional[str])

slots.location_supplemental_file_name = Slot(uri=BRIDGE_CENTRAL_SCHEMA.location_supplemental_file_name, name="location_supplemental_file_name", curie=BRIDGE_CENTRAL_SCHEMA.curie('location_supplemental_file_name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.location_supplemental_file_name, domain=None, range=Optional[str])

slots.additional_details = Slot(uri=BRIDGE_CENTRAL_SCHEMA.additional_details, name="additional_details", curie=BRIDGE_CENTRAL_SCHEMA.curie('additional_details'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.additional_details, domain=None, range=Optional[str])

slots.key = Slot(uri=BRIDGE_CENTRAL_SCHEMA.key, name="key", curie=BRIDGE_CENTRAL_SCHEMA.curie('key'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.key, domain=None, range=Optional[str])

slots.value = Slot(uri=BRIDGE_CENTRAL_SCHEMA.value, name="value", curie=BRIDGE_CENTRAL_SCHEMA.curie('value'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.value, domain=None, range=Optional[str])

slots.attribute_cv_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.attribute_cv_id, name="attribute_cv_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('attribute_cv_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.attribute_cv_id, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.trait_term = Slot(uri=BRIDGE_CENTRAL_SCHEMA.trait_term, name="trait_term", curie=BRIDGE_CENTRAL_SCHEMA.curie('trait_term'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.trait_term, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.trait_entity_term = Slot(uri=BRIDGE_CENTRAL_SCHEMA.trait_entity_term, name="trait_entity_term", curie=BRIDGE_CENTRAL_SCHEMA.curie('trait_entity_term'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.trait_entity_term, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.trait_characteristic_term = Slot(uri=BRIDGE_CENTRAL_SCHEMA.trait_characteristic_term, name="trait_characteristic_term", curie=BRIDGE_CENTRAL_SCHEMA.curie('trait_characteristic_term'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.trait_characteristic_term, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.applies_to_actor = Slot(uri=BRIDGE_CENTRAL_SCHEMA.applies_to_actor, name="applies_to_actor", curie=BRIDGE_CENTRAL_SCHEMA.curie('applies_to_actor'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.applies_to_actor, domain=None, range=Union[str, PersonId, OrganizationId, SoftwareAgentId])

slots.applies_to_credit_metadata = Slot(uri=BRIDGE_CENTRAL_SCHEMA.applies_to_credit_metadata, name="applies_to_credit_metadata", curie=BRIDGE_CENTRAL_SCHEMA.curie('applies_to_credit_metadata'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.applies_to_credit_metadata, domain=None, range=Union[str, CreditMetadataId])

slots.applied_roles = Slot(uri=BRIDGE_CENTRAL_SCHEMA.applied_roles, name="applied_roles", curie=BRIDGE_CENTRAL_SCHEMA.curie('applied_roles'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.applied_roles, domain=None, range=Union[Union[str, "CreditEnum"], list[Union[str, "CreditEnum"]]])

slots.email = Slot(uri=BRIDGE_CENTRAL_SCHEMA.email, name="email", curie=BRIDGE_CENTRAL_SCHEMA.curie('email'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.email, domain=None, range=Optional[str])

slots.orcid = Slot(uri=BRIDGE_CENTRAL_SCHEMA.orcid, name="orcid", curie=BRIDGE_CENTRAL_SCHEMA.curie('orcid'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.orcid, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.affiliations = Slot(uri=BRIDGE_CENTRAL_SCHEMA.affiliations, name="affiliations", curie=BRIDGE_CENTRAL_SCHEMA.curie('affiliations'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.affiliations, domain=None, range=Optional[Union[Union[str, OrganizationId], list[Union[str, OrganizationId]]]])

slots.organization_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.organization_id, name="organization_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('organization_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.organization_id, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^ror:0[a-hj-km-np-tv-z0-9]{6}[0-9]{2}$|^doi:10\.\d{2,9}/.*$'))

slots.has_credit_metadata = Slot(uri=BRIDGE_CENTRAL_SCHEMA.has_credit_metadata, name="has_credit_metadata", curie=BRIDGE_CENTRAL_SCHEMA.curie('has_credit_metadata'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.has_credit_metadata, domain=None, range=Optional[Union[str, CreditMetadataId]])

slots.comments = Slot(uri=SCHEMA.comment, name="comments", curie=SCHEMA.curie('comment'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.comments, domain=None, range=Optional[Union[str, list[str]]])

slots.content_urls = Slot(uri=BRIDGE_CENTRAL_SCHEMA.content_urls, name="content_urls", curie=BRIDGE_CENTRAL_SCHEMA.curie('content_urls'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.content_urls, domain=None, range=Optional[Union[Union[str, URI], list[Union[str, URI]]]])

slots.event_dates = Slot(uri=BRIDGE_CENTRAL_SCHEMA.event_dates, name="event_dates", curie=BRIDGE_CENTRAL_SCHEMA.curie('event_dates'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.event_dates, domain=None, range=Optional[Union[Union[dict, EventDate], list[Union[dict, EventDate]]]])

slots.resource_descriptions = Slot(uri=BRIDGE_CENTRAL_SCHEMA.resource_descriptions, name="resource_descriptions", curie=BRIDGE_CENTRAL_SCHEMA.curie('resource_descriptions'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.resource_descriptions, domain=None, range=Optional[Union[Union[dict, ResourceDescription], list[Union[dict, ResourceDescription]]]])

slots.funding_references = Slot(uri=SCHEMA.funding, name="funding_references", curie=SCHEMA.curie('funding'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.funding_references, domain=None, range=Optional[Union[dict[Union[str, FundingReferenceId], Union[dict, FundingReference]], list[Union[dict, FundingReference]]]])

slots.language = Slot(uri=SCHEMA.inLanguage, name="language", curie=SCHEMA.curie('inLanguage'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.language, domain=None, range=Optional[str])

slots.licenses = Slot(uri=SCHEMA.license, name="licenses", curie=SCHEMA.curie('license'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.licenses, domain=None, range=Optional[Union[Union[dict, License], list[Union[dict, License]]]])

slots.publisher = Slot(uri=SCHEMA.provider, name="publisher", curie=SCHEMA.curie('provider'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.publisher, domain=None, range=Optional[Union[str, OrganizationId]])

slots.related_identifiers = Slot(uri=BRIDGE_CENTRAL_SCHEMA.related_identifiers, name="related_identifiers", curie=BRIDGE_CENTRAL_SCHEMA.curie('related_identifiers'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.related_identifiers, domain=None, range=Optional[Union[dict[Union[str, PermanentIDId], Union[dict, PermanentID]], list[Union[dict, PermanentID]]]])

slots.resource_type = Slot(uri=SCHEMA['@type'], name="resource_type", curie=SCHEMA.curie('@type'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.resource_type, domain=None, range=Union[str, "ResourceType"])

slots.resource_url = Slot(uri=BRIDGE_CENTRAL_SCHEMA.resource_url, name="resource_url", curie=BRIDGE_CENTRAL_SCHEMA.curie('resource_url'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.resource_url, domain=None, range=Optional[Union[str, URI]])

slots.titles = Slot(uri=BRIDGE_CENTRAL_SCHEMA.titles, name="titles", curie=BRIDGE_CENTRAL_SCHEMA.curie('titles'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.titles, domain=None, range=Union[Union[dict, ResourceTitle], list[Union[dict, ResourceTitle]]])

slots.version = Slot(uri=SCHEMA.version, name="version", curie=SCHEMA.curie('version'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.version, domain=None, range=Optional[str])

slots.credit_metadata_schema_version = Slot(uri=SCHEMA.schemaVersion, name="credit_metadata_schema_version", curie=SCHEMA.curie('schemaVersion'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.credit_metadata_schema_version, domain=None, range=str)

slots.credit_metadata_sources = Slot(uri=BRIDGE_CENTRAL_SCHEMA.credit_metadata_sources, name="credit_metadata_sources", curie=BRIDGE_CENTRAL_SCHEMA.curie('credit_metadata_sources'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.credit_metadata_sources, domain=None, range=Optional[Union[Union[dict, DataSource], list[Union[dict, DataSource]]]])

slots.saved_by = Slot(uri=SCHEMA.sdPublisher, name="saved_by", curie=SCHEMA.curie('sdPublisher'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.saved_by, domain=None, range=str)

slots.credit_added_timestamp = Slot(uri=SCHEMA.sdDatePublished, name="credit_added_timestamp", curie=SCHEMA.curie('sdDatePublished'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.credit_added_timestamp, domain=None, range=int)

slots.access_timestamp = Slot(uri=BRIDGE_CENTRAL_SCHEMA.access_timestamp, name="access_timestamp", curie=BRIDGE_CENTRAL_SCHEMA.curie('access_timestamp'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.access_timestamp, domain=None, range=int)

slots.source_data_updated = Slot(uri=BRIDGE_CENTRAL_SCHEMA.source_data_updated, name="source_data_updated", curie=BRIDGE_CENTRAL_SCHEMA.curie('source_data_updated'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.source_data_updated, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.source_name = Slot(uri=BRIDGE_CENTRAL_SCHEMA.source_name, name="source_name", curie=BRIDGE_CENTRAL_SCHEMA.curie('source_name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.source_name, domain=None, range=Optional[str])

slots.source_url = Slot(uri=BRIDGE_CENTRAL_SCHEMA.source_url, name="source_url", curie=BRIDGE_CENTRAL_SCHEMA.curie('source_url'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.source_url, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.description_text = Slot(uri=BRIDGE_CENTRAL_SCHEMA.description_text, name="description_text", curie=BRIDGE_CENTRAL_SCHEMA.curie('description_text'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.description_text, domain=None, range=str)

slots.description_type = Slot(uri=BRIDGE_CENTRAL_SCHEMA.description_type, name="description_type", curie=BRIDGE_CENTRAL_SCHEMA.curie('description_type'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.description_type, domain=None, range=Optional[Union[str, "DescriptionType"]])

slots.date = Slot(uri=BRIDGE_CENTRAL_SCHEMA.date, name="date", curie=BRIDGE_CENTRAL_SCHEMA.curie('date'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.date, domain=None, range=str,
                   pattern=re.compile(r'^(\d{4}(-\d{2}){0,2}(T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:?\d{2})?)?|unknown)(/(\d{4}(-\d{2}){0,2}(T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:?\d{2})?)?|unknown|open))?$'))

slots.event = Slot(uri=BRIDGE_CENTRAL_SCHEMA.event, name="event", curie=BRIDGE_CENTRAL_SCHEMA.curie('event'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.event, domain=None, range=Union[str, "EventType"])

slots.event_information = Slot(uri=BRIDGE_CENTRAL_SCHEMA.event_information, name="event_information", curie=BRIDGE_CENTRAL_SCHEMA.curie('event_information'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.event_information, domain=None, range=Optional[str])

slots.license_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.license_id, name="license_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('license_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.license_id, domain=None, range=Optional[str])

slots.license_url = Slot(uri=BRIDGE_CENTRAL_SCHEMA.license_url, name="license_url", curie=BRIDGE_CENTRAL_SCHEMA.curie('license_url'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.license_url, domain=None, range=Optional[Union[str, URI]])

slots.relationship_type = Slot(uri=BRIDGE_CENTRAL_SCHEMA.relationship_type, name="relationship_type", curie=BRIDGE_CENTRAL_SCHEMA.curie('relationship_type'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.relationship_type, domain=None, range=Optional[Union[str, "ResourceRelationshipType"]])

slots.relationship_type_information = Slot(uri=BRIDGE_CENTRAL_SCHEMA.relationship_type_information, name="relationship_type_information", curie=BRIDGE_CENTRAL_SCHEMA.curie('relationship_type_information'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.relationship_type_information, domain=None, range=Optional[str])

slots.title = Slot(uri=SCHEMA.name, name="title", curie=SCHEMA.curie('name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.title, domain=None, range=str)

slots.title_type = Slot(uri=BRIDGE_CENTRAL_SCHEMA.title_type, name="title_type", curie=BRIDGE_CENTRAL_SCHEMA.curie('title_type'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.title_type, domain=None, range=Optional[Union[str, "TitleType"]])

slots.funder = Slot(uri=SCHEMA.funder, name="funder", curie=SCHEMA.curie('funder'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.funder, domain=None, range=Optional[Union[str, OrganizationId]])

slots.grant_id = Slot(uri=SCHEMA.identifier, name="grant_id", curie=SCHEMA.curie('identifier'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.grant_id, domain=None, range=Optional[str])

slots.grant_title = Slot(uri=SCHEMA.name, name="grant_title", curie=SCHEMA.curie('name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.grant_title, domain=None, range=Optional[str])

slots.grant_url = Slot(uri=SCHEMA.url, name="grant_url", curie=SCHEMA.curie('url'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.grant_url, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^[a-zA-Z0-9._-]+:\S'))

slots.topology = Slot(uri=BRIDGE_CENTRAL_SCHEMA.topology, name="topology", curie=BRIDGE_CENTRAL_SCHEMA.curie('topology'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.topology, domain=None, range=Optional[Union[str, "TopologyEnum"]])

slots.translation_table = Slot(uri=BRIDGE_CENTRAL_SCHEMA.translation_table, name="translation_table", curie=BRIDGE_CENTRAL_SCHEMA.curie('translation_table'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.translation_table, domain=None, range=Optional[int])

slots.target = Slot(uri=BRIDGE_CENTRAL_SCHEMA.target, name="target", curie=BRIDGE_CENTRAL_SCHEMA.curie('target'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.target, domain=None, range=Optional[Union[dict, AlignmentTarget]])

slots.target_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.target_id, name="target_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('target_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.target_id, domain=None, range=str)

slots.target_start = Slot(uri=BRIDGE_CENTRAL_SCHEMA.target_start, name="target_start", curie=BRIDGE_CENTRAL_SCHEMA.curie('target_start'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.target_start, domain=None, range=int)

slots.target_end = Slot(uri=BRIDGE_CENTRAL_SCHEMA.target_end, name="target_end", curie=BRIDGE_CENTRAL_SCHEMA.curie('target_end'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.target_end, domain=None, range=int)

slots.target_strand = Slot(uri=BRIDGE_CENTRAL_SCHEMA.target_strand, name="target_strand", curie=BRIDGE_CENTRAL_SCHEMA.curie('target_strand'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.target_strand, domain=None, range=Optional[Union[str, "StrandEnum"]])

slots.gap = Slot(uri=BRIDGE_CENTRAL_SCHEMA.gap, name="gap", curie=BRIDGE_CENTRAL_SCHEMA.curie('gap'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.gap, domain=None, range=Optional[str])

slots.location = Slot(uri=BRIDGE_CENTRAL_SCHEMA.location, name="location", curie=BRIDGE_CENTRAL_SCHEMA.curie('location'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.location, domain=None, range=Optional[Union[dict, FeatureLocation]])

slots.location_operator = Slot(uri=BRIDGE_CENTRAL_SCHEMA.location_operator, name="location_operator", curie=BRIDGE_CENTRAL_SCHEMA.curie('location_operator'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.location_operator, domain=None, range=Union[str, "LocationOperatorEnum"])

slots.parts = Slot(uri=BRIDGE_CENTRAL_SCHEMA.parts, name="parts", curie=BRIDGE_CENTRAL_SCHEMA.curie('parts'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.parts, domain=None, range=Union[Union[dict, LocationPart], list[Union[dict, LocationPart]]])

slots.crosses_origin = Slot(uri=BRIDGE_CENTRAL_SCHEMA.crosses_origin, name="crosses_origin", curie=BRIDGE_CENTRAL_SCHEMA.curie('crosses_origin'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.crosses_origin, domain=None, range=Union[bool, Bool])

slots.start_status = Slot(uri=BRIDGE_CENTRAL_SCHEMA.start_status, name="start_status", curie=BRIDGE_CENTRAL_SCHEMA.curie('start_status'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.start_status, domain=None, range=Union[str, "EndpointStatusEnum"])

slots.end_status = Slot(uri=BRIDGE_CENTRAL_SCHEMA.end_status, name="end_status", curie=BRIDGE_CENTRAL_SCHEMA.curie('end_status'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.end_status, domain=None, range=Union[str, "EndpointStatusEnum"])

slots.contig_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.contig_id, name="contig_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('contig_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.contig_id, domain=None, range=URIRef)

slots.member_of_contig_collections = Slot(uri=BRIDGE_CENTRAL_SCHEMA.member_of_contig_collections, name="member_of_contig_collections", curie=BRIDGE_CENTRAL_SCHEMA.curie('member_of_contig_collections'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.member_of_contig_collections, domain=None, range=Optional[Union[Union[str, ContigCollectionCollectionId], list[Union[str, ContigCollectionCollectionId]]]])

slots.collection_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.collection_id, name="collection_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('collection_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.collection_id, domain=None, range=Optional[str])

slots.collection_type = Slot(uri=BRIDGE_CENTRAL_SCHEMA.collection_type, name="collection_type", curie=BRIDGE_CENTRAL_SCHEMA.curie('collection_type'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.collection_type, domain=None, range=Optional[Union[str, "ContigCollectionTypeEnum"]])

slots.display_name = Slot(uri=BRIDGE_CENTRAL_SCHEMA.display_name, name="display_name", curie=BRIDGE_CENTRAL_SCHEMA.curie('display_name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.display_name, domain=None, range=Optional[str])

slots.notes = Slot(uri=BRIDGE_CENTRAL_SCHEMA.notes, name="notes", curie=BRIDGE_CENTRAL_SCHEMA.curie('notes'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.notes, domain=None, range=Optional[Union[str, list[str]]])

slots.dbxrefs = Slot(uri=BRIDGE_CENTRAL_SCHEMA.dbxrefs, name="dbxrefs", curie=BRIDGE_CENTRAL_SCHEMA.curie('dbxrefs'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.dbxrefs, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.ontology_terms = Slot(uri=BRIDGE_CENTRAL_SCHEMA.ontology_terms, name="ontology_terms", curie=BRIDGE_CENTRAL_SCHEMA.curie('ontology_terms'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.ontology_terms, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.length_bp = Slot(uri=BRIDGE_CENTRAL_SCHEMA.length_bp, name="length_bp", curie=BRIDGE_CENTRAL_SCHEMA.curie('length_bp'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.length_bp, domain=None, range=Optional[int])

slots.taxonomic_lineage_names = Slot(uri=BRIDGE_CENTRAL_SCHEMA.taxonomic_lineage_names, name="taxonomic_lineage_names", curie=BRIDGE_CENTRAL_SCHEMA.curie('taxonomic_lineage_names'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.taxonomic_lineage_names, domain=None, range=Optional[Union[str, list[str]]])

slots.lineage_confidence = Slot(uri=BRIDGE_CENTRAL_SCHEMA.lineage_confidence, name="lineage_confidence", curie=BRIDGE_CENTRAL_SCHEMA.curie('lineage_confidence'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.lineage_confidence, domain=None, range=Optional[float])

slots.lineage_was_generated_by = Slot(uri=BRIDGE_CENTRAL_SCHEMA.lineage_was_generated_by, name="lineage_was_generated_by", curie=BRIDGE_CENTRAL_SCHEMA.curie('lineage_was_generated_by'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.lineage_was_generated_by, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.lineage_gene_count = Slot(uri=BRIDGE_CENTRAL_SCHEMA.lineage_gene_count, name="lineage_gene_count", curie=BRIDGE_CENTRAL_SCHEMA.curie('lineage_gene_count'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.lineage_gene_count, domain=None, range=Optional[int])

slots.feature_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.feature_id, name="feature_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('feature_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.feature_id, domain=None, range=Optional[str])

slots.stable_identifiers = Slot(uri=BRIDGE_CENTRAL_SCHEMA.stable_identifiers, name="stable_identifiers", curie=BRIDGE_CENTRAL_SCHEMA.curie('stable_identifiers'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.stable_identifiers, domain=None, range=Optional[Union[str, list[str]]])

slots.seqid = Slot(uri=BRIDGE_CENTRAL_SCHEMA.seqid, name="seqid", curie=BRIDGE_CENTRAL_SCHEMA.curie('seqid'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.seqid, domain=None, range=Union[str, ContigContigId, SequenceFeatureFeatureId])

slots.source = Slot(uri=BRIDGE_CENTRAL_SCHEMA.source, name="source", curie=BRIDGE_CENTRAL_SCHEMA.curie('source'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.source, domain=None, range=Optional[str])

slots.feature_type = Slot(uri=BRIDGE_CENTRAL_SCHEMA.feature_type, name="feature_type", curie=BRIDGE_CENTRAL_SCHEMA.curie('feature_type'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.feature_type, domain=None, range=Optional[str])

slots.method = Slot(uri=BRIDGE_CENTRAL_SCHEMA.method, name="method", curie=BRIDGE_CENTRAL_SCHEMA.curie('method'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.method, domain=None, range=Optional[Union[str, "MethodEnum"]])

slots.start = Slot(uri=BRIDGE_CENTRAL_SCHEMA.start, name="start", curie=BRIDGE_CENTRAL_SCHEMA.curie('start'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.start, domain=None, range=int)

slots.end = Slot(uri=BRIDGE_CENTRAL_SCHEMA.end, name="end", curie=BRIDGE_CENTRAL_SCHEMA.curie('end'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.end, domain=None, range=int)

slots.coordinate_system = Slot(uri=BRIDGE_CENTRAL_SCHEMA.coordinate_system, name="coordinate_system", curie=BRIDGE_CENTRAL_SCHEMA.curie('coordinate_system'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.coordinate_system, domain=None, range=Union[str, "CoordinateSystemEnum"])

slots.score = Slot(uri=BRIDGE_CENTRAL_SCHEMA.score, name="score", curie=BRIDGE_CENTRAL_SCHEMA.curie('score'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.score, domain=None, range=Optional[float])

slots.score_type = Slot(uri=BRIDGE_CENTRAL_SCHEMA.score_type, name="score_type", curie=BRIDGE_CENTRAL_SCHEMA.curie('score_type'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.score_type, domain=None, range=Optional[Union[str, "ScoreTypeEnum"]])

slots.strand = Slot(uri=BRIDGE_CENTRAL_SCHEMA.strand, name="strand", curie=BRIDGE_CENTRAL_SCHEMA.curie('strand'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.strand, domain=None, range=Optional[Union[str, "StrandEnum"]])

slots.phase = Slot(uri=BRIDGE_CENTRAL_SCHEMA.phase, name="phase", curie=BRIDGE_CENTRAL_SCHEMA.curie('phase'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.phase, domain=None, range=Optional[int])

slots.parents = Slot(uri=BRIDGE_CENTRAL_SCHEMA.parents, name="parents", curie=BRIDGE_CENTRAL_SCHEMA.curie('parents'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.parents, domain=None, range=Optional[Union[Union[str, SequenceFeatureFeatureId], list[Union[str, SequenceFeatureFeatureId]]]])

slots.was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.was_generated_by, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.source_files = Slot(uri=BRIDGE_CENTRAL_SCHEMA.source_files, name="source_files", curie=BRIDGE_CENTRAL_SCHEMA.curie('source_files'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.source_files, domain=None, range=Optional[Union[Union[str, URI], list[Union[str, URI]]]])

slots.is_selected = Slot(uri=BRIDGE_CENTRAL_SCHEMA.is_selected, name="is_selected", curie=BRIDGE_CENTRAL_SCHEMA.curie('is_selected'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.is_selected, domain=None, range=Optional[Union[bool, Bool]])

slots.is_representative = Slot(uri=BRIDGE_CENTRAL_SCHEMA.is_representative, name="is_representative", curie=BRIDGE_CENTRAL_SCHEMA.curie('is_representative'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.is_representative, domain=None, range=Optional[Union[bool, Bool]])

slots.product = Slot(uri=BRIDGE_CENTRAL_SCHEMA.product, name="product", curie=BRIDGE_CENTRAL_SCHEMA.curie('product'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.product, domain=None, range=Optional[str])

slots.product_sources = Slot(uri=BRIDGE_CENTRAL_SCHEMA.product_sources, name="product_sources", curie=BRIDGE_CENTRAL_SCHEMA.curie('product_sources'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.product_sources, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.translated_sequence = Slot(uri=BRIDGE_CENTRAL_SCHEMA.translated_sequence, name="translated_sequence", curie=BRIDGE_CENTRAL_SCHEMA.curie('translated_sequence'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.translated_sequence, domain=None, range=Optional[str])

slots.websites = Slot(uri=BRIDGE_CENTRAL_SCHEMA.websites, name="websites", curie=BRIDGE_CENTRAL_SCHEMA.curie('websites'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.websites, domain=None, range=Optional[Union[Union[str, URI], list[Union[str, URI]]]])

slots.part_of_projects = Slot(uri=BRIDGE_CENTRAL_SCHEMA.part_of_projects, name="part_of_projects", curie=BRIDGE_CENTRAL_SCHEMA.curie('part_of_projects'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.part_of_projects, domain=None, range=Optional[Union[Union[str, ResearchProjectId], list[Union[str, ResearchProjectId]]]])

slots.associated_products = Slot(uri=BRIDGE_CENTRAL_SCHEMA.associated_products, name="associated_products", curie=BRIDGE_CENTRAL_SCHEMA.curie('associated_products'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.associated_products, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.protocol_link = Slot(uri=BRIDGE_CENTRAL_SCHEMA.protocol_link, name="protocol_link", curie=BRIDGE_CENTRAL_SCHEMA.curie('protocol_link'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.protocol_link, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.has_inputs = Slot(uri=BRIDGE_CENTRAL_SCHEMA.has_inputs, name="has_inputs", curie=BRIDGE_CENTRAL_SCHEMA.curie('has_inputs'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.has_inputs, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.has_outputs = Slot(uri=BRIDGE_CENTRAL_SCHEMA.has_outputs, name="has_outputs", curie=BRIDGE_CENTRAL_SCHEMA.curie('has_outputs'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.has_outputs, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.process_categories = Slot(uri=BRIDGE_CENTRAL_SCHEMA.process_categories, name="process_categories", curie=BRIDGE_CENTRAL_SCHEMA.curie('process_categories'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.process_categories, domain=None, range=Optional[Union[str, list[str]]])

slots.process_details = Slot(uri=BRIDGE_CENTRAL_SCHEMA.process_details, name="process_details", curie=BRIDGE_CENTRAL_SCHEMA.curie('process_details'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.process_details, domain=None, range=Optional[Union[Union[dict, Attribute], list[Union[dict, Attribute]]]])

slots.subject_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.subject_id, name="subject_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('subject_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.subject_id, domain=None, range=Union[str, URIorCURIE])

slots.predicate_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.predicate_id, name="predicate_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('predicate_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.predicate_id, domain=None, range=Union[str, "MappingPredicateEnum"])

slots.object_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.object_id, name="object_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('object_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.object_id, domain=None, range=Union[str, URIorCURIE])

slots.object_label = Slot(uri=BRIDGE_CENTRAL_SCHEMA.object_label, name="object_label", curie=BRIDGE_CENTRAL_SCHEMA.curie('object_label'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.object_label, domain=None, range=Optional[str])

slots.object_source = Slot(uri=BRIDGE_CENTRAL_SCHEMA.object_source, name="object_source", curie=BRIDGE_CENTRAL_SCHEMA.curie('object_source'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.object_source, domain=None, range=Optional[str])

slots.object_source_version = Slot(uri=BRIDGE_CENTRAL_SCHEMA.object_source_version, name="object_source_version", curie=BRIDGE_CENTRAL_SCHEMA.curie('object_source_version'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.object_source_version, domain=None, range=Optional[str])

slots.mapping_justification = Slot(uri=BRIDGE_CENTRAL_SCHEMA.mapping_justification, name="mapping_justification", curie=BRIDGE_CENTRAL_SCHEMA.curie('mapping_justification'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.mapping_justification, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.dataset = Slot(uri=BRIDGE_CENTRAL_SCHEMA.dataset, name="dataset", curie=BRIDGE_CENTRAL_SCHEMA.curie('dataset'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.dataset, domain=None, range=Union[str, DatasetId])

slots.research_project = Slot(uri=BRIDGE_CENTRAL_SCHEMA.research_project, name="research_project", curie=BRIDGE_CENTRAL_SCHEMA.curie('research_project'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.research_project, domain=None, range=Union[str, ResearchProjectId])

slots.variable_measured = Slot(uri=BRIDGE_CENTRAL_SCHEMA.variable_measured, name="variable_measured", curie=BRIDGE_CENTRAL_SCHEMA.curie('variable_measured'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.variable_measured, domain=None, range=Union[str, URIorCURIE],
                   pattern=re.compile(r'^bridge_property:[a-z0-9_]+$'))

slots.persistent_identifier = Slot(uri=BRIDGE_CENTRAL_SCHEMA.persistent_identifier, name="persistent_identifier", curie=BRIDGE_CENTRAL_SCHEMA.curie('persistent_identifier'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.persistent_identifier, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.temporal_coverage_start = Slot(uri=BRIDGE_CENTRAL_SCHEMA.temporal_coverage_start, name="temporal_coverage_start", curie=BRIDGE_CENTRAL_SCHEMA.curie('temporal_coverage_start'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.temporal_coverage_start, domain=None, range=Optional[Union[str, PartialDateTime]])

slots.temporal_coverage_end = Slot(uri=BRIDGE_CENTRAL_SCHEMA.temporal_coverage_end, name="temporal_coverage_end", curie=BRIDGE_CENTRAL_SCHEMA.curie('temporal_coverage_end'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.temporal_coverage_end, domain=None, range=Optional[Union[str, PartialDateTime]])

slots.spatial_coverage_features = Slot(uri=SCHEMA.spatialCoverage, name="spatial_coverage_features", curie=SCHEMA.curie('spatialCoverage'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.spatial_coverage_features, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.keywords = Slot(uri=SCHEMA.keywords, name="keywords", curie=SCHEMA.curie('keywords'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.keywords, domain=None, range=Optional[Union[str, list[str]]])

slots.variable_measured_labels = Slot(uri=BRIDGE_CENTRAL_SCHEMA.variable_measured_labels, name="variable_measured_labels", curie=BRIDGE_CENTRAL_SCHEMA.curie('variable_measured_labels'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.variable_measured_labels, domain=None, range=Optional[Union[str, list[str]]])

slots.methods = Slot(uri=BRIDGE_CENTRAL_SCHEMA.methods, name="methods", curie=BRIDGE_CENTRAL_SCHEMA.curie('methods'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.methods, domain=None, range=Optional[str])

slots.citation = Slot(uri=DCTERMS.bibliographicCitation, name="citation", curie=DCTERMS.curie('bibliographicCitation'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.citation, domain=None, range=Optional[str])

slots.factor_property = Slot(uri=BRIDGE_CENTRAL_SCHEMA.factor_property, name="factor_property", curie=BRIDGE_CENTRAL_SCHEMA.curie('factor_property'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.factor_property, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^bridge_property:[a-z0-9_]+$'))

slots.factor_term = Slot(uri=BRIDGE_CENTRAL_SCHEMA.factor_term, name="factor_term", curie=BRIDGE_CENTRAL_SCHEMA.curie('factor_term'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.factor_term, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.part_of_experiment = Slot(uri=BRIDGE_CENTRAL_SCHEMA.part_of_experiment, name="part_of_experiment", curie=BRIDGE_CENTRAL_SCHEMA.curie('part_of_experiment'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.part_of_experiment, domain=None, range=Optional[Union[str, ExperimentId]])

slots.treatment_group = Slot(uri=BRIDGE_CENTRAL_SCHEMA.treatment_group, name="treatment_group", curie=BRIDGE_CENTRAL_SCHEMA.curie('treatment_group'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.treatment_group, domain=None, range=Optional[Union[str, TreatmentGroupId]])

slots.factor = Slot(uri=BRIDGE_CENTRAL_SCHEMA.factor, name="factor", curie=BRIDGE_CENTRAL_SCHEMA.curie('factor'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.factor, domain=None, range=Optional[Union[str, ExperimentalFactorId]])

slots.factor_value = Slot(uri=BRIDGE_CENTRAL_SCHEMA.factor_value, name="factor_value", curie=BRIDGE_CENTRAL_SCHEMA.curie('factor_value'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.factor_value, domain=None, range=str)

slots.part_of_project = Slot(uri=BRIDGE_CENTRAL_SCHEMA.part_of_project, name="part_of_project", curie=BRIDGE_CENTRAL_SCHEMA.curie('part_of_project'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.part_of_project, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.design_description = Slot(uri=BRIDGE_CENTRAL_SCHEMA.design_description, name="design_description", curie=BRIDGE_CENTRAL_SCHEMA.curie('design_description'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.design_description, domain=None, range=Optional[str])

slots.growth_facility = Slot(uri=BRIDGE_CENTRAL_SCHEMA.growth_facility, name="growth_facility", curie=BRIDGE_CENTRAL_SCHEMA.curie('growth_facility'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.growth_facility, domain=None, range=Optional[str])

slots.start_date = Slot(uri=BRIDGE_CENTRAL_SCHEMA.start_date, name="start_date", curie=BRIDGE_CENTRAL_SCHEMA.curie('start_date'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.start_date, domain=None, range=Optional[Union[str, PartialDateTime]])

slots.end_date = Slot(uri=BRIDGE_CENTRAL_SCHEMA.end_date, name="end_date", curie=BRIDGE_CENTRAL_SCHEMA.curie('end_date'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.end_date, domain=None, range=Optional[Union[str, PartialDateTime]])

slots.associated_datasets = Slot(uri=BRIDGE_CENTRAL_SCHEMA.associated_datasets, name="associated_datasets", curie=BRIDGE_CENTRAL_SCHEMA.curie('associated_datasets'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.associated_datasets, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.Measurement_observed_property = Slot(uri=BRIDGE_CENTRAL_SCHEMA.observed_property, name="Measurement_observed_property", curie=BRIDGE_CENTRAL_SCHEMA.curie('observed_property'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Measurement_observed_property, domain=Measurement, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^bridge_property:[a-z0-9_]+$'))

slots.Measurement_raw_value = Slot(uri=BRIDGE_CENTRAL_SCHEMA.raw_value, name="Measurement_raw_value", curie=BRIDGE_CENTRAL_SCHEMA.curie('raw_value'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Measurement_raw_value, domain=Measurement, range=Optional[str])

slots.NCBITaxon_name = Slot(uri=SCHEMA.name, name="NCBITaxon_name", curie=SCHEMA.curie('name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.NCBITaxon_name, domain=NCBITaxon, range=Optional[str])

slots.Strain_name = Slot(uri=SCHEMA.name, name="Strain_name", curie=SCHEMA.curie('name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Strain_name, domain=Strain, range=Optional[str])

slots.Genotype_name = Slot(uri=SCHEMA.name, name="Genotype_name", curie=SCHEMA.curie('name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Genotype_name, domain=Genotype, range=Optional[str])

slots.Variant_name = Slot(uri=SCHEMA.name, name="Variant_name", curie=SCHEMA.curie('name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Variant_name, domain=Variant, range=Optional[str])

slots.TaxonName_name = Slot(uri=SCHEMA.name, name="TaxonName_name", curie=SCHEMA.curie('name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.TaxonName_name, domain=TaxonName, range=str)

slots.PhysicalFeature_id = Slot(uri=SCHEMA.identifier, name="PhysicalFeature_id", curie=SCHEMA.curie('identifier'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.PhysicalFeature_id, domain=PhysicalFeature, range=Union[str, PhysicalFeatureId])

slots.PhysicalFeature_name = Slot(uri=SCHEMA.name, name="PhysicalFeature_name", curie=SCHEMA.curie('name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.PhysicalFeature_name, domain=PhysicalFeature, range=str)

slots.PhysicalFeature_description = Slot(uri=SCHEMA.description, name="PhysicalFeature_description", curie=SCHEMA.curie('description'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.PhysicalFeature_description, domain=PhysicalFeature, range=str)

slots.Attribute_key = Slot(uri=BRIDGE_CENTRAL_SCHEMA.key, name="Attribute_key", curie=BRIDGE_CENTRAL_SCHEMA.curie('key'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Attribute_key, domain=Attribute, range=str)

slots.Attribute_value = Slot(uri=BRIDGE_CENTRAL_SCHEMA.value, name="Attribute_value", curie=BRIDGE_CENTRAL_SCHEMA.curie('value'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Attribute_value, domain=Attribute, range=str)

slots.Attribute_numeric_value = Slot(uri=BRIDGE_CENTRAL_SCHEMA.numeric_value, name="Attribute_numeric_value", curie=BRIDGE_CENTRAL_SCHEMA.curie('numeric_value'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Attribute_numeric_value, domain=Attribute, range=Optional[float])

slots.PhenotypicMeasurement_coded_value = Slot(uri=BRIDGE_CENTRAL_SCHEMA.coded_value, name="PhenotypicMeasurement_coded_value", curie=BRIDGE_CENTRAL_SCHEMA.curie('coded_value'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.PhenotypicMeasurement_coded_value, domain=PhenotypicMeasurement, range=Optional[Union[str, URIorCURIE]])

slots.Person_name = Slot(uri=SCHEMA.name, name="Person_name", curie=SCHEMA.curie('name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Person_name, domain=Person, range=Optional[str])

slots.Person_orcid = Slot(uri=BRIDGE_CENTRAL_SCHEMA.orcid, name="Person_orcid", curie=BRIDGE_CENTRAL_SCHEMA.curie('orcid'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Person_orcid, domain=Person, range=Optional[Union[str, URIorCURIE]])

slots.Organization_name = Slot(uri=SCHEMA.name, name="Organization_name", curie=SCHEMA.curie('name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Organization_name, domain=Organization, range=Optional[str])

slots.CreditMetadata_id = Slot(uri=SCHEMA.identifier, name="CreditMetadata_id", curie=SCHEMA.curie('identifier'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.CreditMetadata_id, domain=CreditMetadata, range=Union[str, CreditMetadataId])

slots.License_name = Slot(uri=SCHEMA.name, name="License_name", curie=SCHEMA.curie('name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.License_name, domain=License, range=Optional[str])

slots.PermanentID_id = Slot(uri=SCHEMA.identifier, name="PermanentID_id", curie=SCHEMA.curie('identifier'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.PermanentID_id, domain=PermanentID, range=Union[str, PermanentIDId])

slots.PermanentID_description = Slot(uri=SCHEMA.description, name="PermanentID_description", curie=SCHEMA.curie('description'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.PermanentID_description, domain=PermanentID, range=Optional[str])

slots.ContigCollection_collection_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.collection_id, name="ContigCollection_collection_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('collection_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.ContigCollection_collection_id, domain=ContigCollection, range=Union[str, ContigCollectionCollectionId])

slots.SequenceFeature_feature_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.feature_id, name="SequenceFeature_feature_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('feature_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.SequenceFeature_feature_id, domain=SequenceFeature, range=Union[str, SequenceFeatureFeatureId])

slots.SequenceFeature_display_name = Slot(uri=BRIDGE_CENTRAL_SCHEMA.display_name, name="SequenceFeature_display_name", curie=BRIDGE_CENTRAL_SCHEMA.curie('display_name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.SequenceFeature_display_name, domain=SequenceFeature, range=Optional[str])

slots.LocationPart_seqid = Slot(uri=BRIDGE_CENTRAL_SCHEMA.seqid, name="LocationPart_seqid", curie=BRIDGE_CENTRAL_SCHEMA.curie('seqid'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.LocationPart_seqid, domain=LocationPart, range=Union[str, ContigContigId, SequenceFeatureFeatureId])

slots.LocationPart_strand = Slot(uri=BRIDGE_CENTRAL_SCHEMA.strand, name="LocationPart_strand", curie=BRIDGE_CENTRAL_SCHEMA.curie('strand'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.LocationPart_strand, domain=LocationPart, range=Union[str, "StrandEnum"])

slots.MaterialTransformationProcess_process_categories = Slot(uri=BRIDGE_CENTRAL_SCHEMA.process_categories, name="MaterialTransformationProcess_process_categories", curie=BRIDGE_CENTRAL_SCHEMA.curie('process_categories'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.MaterialTransformationProcess_process_categories, domain=MaterialTransformationProcess, range=Optional[Union[Union[str, "MaterialProcessingEnum"], list[Union[str, "MaterialProcessingEnum"]]]])

slots.DataGenerationProcess_process_categories = Slot(uri=BRIDGE_CENTRAL_SCHEMA.process_categories, name="DataGenerationProcess_process_categories", curie=BRIDGE_CENTRAL_SCHEMA.curie('process_categories'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.DataGenerationProcess_process_categories, domain=DataGenerationProcess, range=Optional[Union[Union[str, "DataGenerationEnum"], list[Union[str, "DataGenerationEnum"]]]])

slots.DataTransformationProcess_process_categories = Slot(uri=BRIDGE_CENTRAL_SCHEMA.process_categories, name="DataTransformationProcess_process_categories", curie=BRIDGE_CENTRAL_SCHEMA.curie('process_categories'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.DataTransformationProcess_process_categories, domain=DataTransformationProcess, range=Optional[Union[Union[str, "DataTransformationEnum"], list[Union[str, "DataTransformationEnum"]]]])

slots.Dataset_name = Slot(uri=SCHEMA.name, name="Dataset_name", curie=SCHEMA.curie('name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Dataset_name, domain=Dataset, range=str)

slots.Dataset_description = Slot(uri=SCHEMA.description, name="Dataset_description", curie=SCHEMA.curie('description'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Dataset_description, domain=Dataset, range=Optional[str])

slots.TreatmentGroup_part_of_experiment = Slot(uri=BRIDGE_CENTRAL_SCHEMA.part_of_experiment, name="TreatmentGroup_part_of_experiment", curie=BRIDGE_CENTRAL_SCHEMA.curie('part_of_experiment'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.TreatmentGroup_part_of_experiment, domain=TreatmentGroup, range=Optional[Union[str, ExperimentId]])

slots.TreatmentGroupFactorValueAssociation_treatment_group = Slot(uri=BRIDGE_CENTRAL_SCHEMA.treatment_group, name="TreatmentGroupFactorValueAssociation_treatment_group", curie=BRIDGE_CENTRAL_SCHEMA.curie('treatment_group'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.TreatmentGroupFactorValueAssociation_treatment_group, domain=TreatmentGroupFactorValueAssociation, range=Union[str, TreatmentGroupId])

slots.TreatmentGroupFactorValueAssociation_factor = Slot(uri=BRIDGE_CENTRAL_SCHEMA.factor, name="TreatmentGroupFactorValueAssociation_factor", curie=BRIDGE_CENTRAL_SCHEMA.curie('factor'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.TreatmentGroupFactorValueAssociation_factor, domain=TreatmentGroupFactorValueAssociation, range=Union[str, ExperimentalFactorId])
