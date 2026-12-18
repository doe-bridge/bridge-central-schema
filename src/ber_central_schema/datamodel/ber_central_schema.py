# Auto generated from ber_central_schema.yaml by pythongen.py version: 0.0.1
# Schema: ber-central-schema
#
# id: https://w3id.org/ber-data/bridge-central-schema
# description: The central BRIDGE schema for harmonized cross-BER data access. Defines shared base elements and composes domain modules (currently: core.yaml, measurements.yaml, samples.yaml, attributes.yaml, ber_feature_model.yaml and research_project.yaml).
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

from linkml_runtime.linkml_model.types import Boolean, Double, Float, Integer, String, Uri, Uriorcurie
from linkml_runtime.utils.metamodelcore import Bool, URI, URIorCURIE

metamodel_version = "1.12.0"
version = None

# Namespaces
BFO = CurieNamespace('BFO', 'http://purl.obolibrary.org/obo/BFO_')
MIXS = CurieNamespace('MIXS', 'https://w3id.org/mixs/')
OBI = CurieNamespace('OBI', 'http://purl.obolibrary.org/obo/OBI_')
RO = CurieNamespace('RO', 'http://purl.obolibrary.org/obo/RO_')
SO = CurieNamespace('SO', 'http://purl.obolibrary.org/obo/SO_')
BASALT_SCHEMA = CurieNamespace('basalt_schema', 'https://emsl-computing.github.io/BASALT-Schema/elements/')
BIOLINK = CurieNamespace('biolink', 'https://w3id.org/biolink/vocab/')
BRIDGE_CENTRAL_SCHEMA = CurieNamespace('bridge_central_schema', 'https://w3id.org/ber-data/bridge-central-schema/')
DCTERMS = CurieNamespace('dcterms', 'http://purl.org/dc/terms/')
DWC = CurieNamespace('dwc', 'http://rs.tdwg.org/dwc/terms/')
EDAM = CurieNamespace('edam', 'http://edamontology.org/')
FALDO = CurieNamespace('faldo', 'http://biohackathon.org/resource/faldo#')
GFF3 = CurieNamespace('gff3', 'https://github.com/The-Sequence-Ontology/Specifications/blob/master/gff3.md#')
KB_CDM = CurieNamespace('kb_cdm', 'http://kbase.github.io/cdm-schema/linkml/')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
NMDC = CurieNamespace('nmdc', 'https://w3id.org/nmdc/')
ODM2REL = CurieNamespace('odm2rel', 'http://vocabulary.odm2.org/relationshiptype/')
ODM2SFT = CurieNamespace('odm2sft', 'http://vocabulary.odm2.org/samplingfeaturetype/')
PROV = CurieNamespace('prov', 'http://www.w3.org/ns/prov#')
SCHEMA = CurieNamespace('schema', 'http://schema.org/')
SOSA = CurieNamespace('sosa', 'http://www.w3.org/ns/sosa/')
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
    treatment: Optional[str] = None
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

        if self.treatment is not None and not isinstance(self.treatment, str):
            self.treatment = str(self.treatment)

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
    derived_from: Optional[Union[Union[str, SampleId], list[Union[str, SampleId]]]] = empty_list()
    sample_of: Optional[Union[str, URIorCURIE]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SampleId):
            self.id = SampleId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if not isinstance(self.derived_from, list):
            self.derived_from = [self.derived_from] if self.derived_from is not None else []
        self.derived_from = [v if isinstance(v, SampleId) else SampleId(v) for v in self.derived_from]

        if self.sample_of is not None and not isinstance(self.sample_of, URIorCURIE):
            self.sample_of = URIorCURIE(self.sample_of)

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
    member_of: Optional[Union[Union[str, ContigCollectionCollectionId], list[Union[str, ContigCollectionCollectionId]]]] = empty_list()
    length_bp: Optional[int] = None
    topology: Optional[Union[str, "TopologyEnum"]] = None
    translation_table: Optional[int] = None
    taxonomic_lineage: Optional[Union[str, list[str]]] = empty_list()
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

        if not isinstance(self.member_of, list):
            self.member_of = [self.member_of] if self.member_of is not None else []
        self.member_of = [v if isinstance(v, ContigCollectionCollectionId) else ContigCollectionCollectionId(v) for v in self.member_of]

        if self.length_bp is not None and not isinstance(self.length_bp, int):
            self.length_bp = int(self.length_bp)

        if self.topology is not None and not isinstance(self.topology, TopologyEnum):
            self.topology = TopologyEnum(self.topology)

        if self.translation_table is not None and not isinstance(self.translation_table, int):
            self.translation_table = int(self.translation_table)

        if not isinstance(self.taxonomic_lineage, list):
            self.taxonomic_lineage = [self.taxonomic_lineage] if self.taxonomic_lineage is not None else []
        self.taxonomic_lineage = [v if isinstance(v, str) else str(v) for v in self.taxonomic_lineage]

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
    taxonomic_lineage: Optional[Union[str, list[str]]] = empty_list()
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

        if not isinstance(self.taxonomic_lineage, list):
            self.taxonomic_lineage = [self.taxonomic_lineage] if self.taxonomic_lineage is not None else []
        self.taxonomic_lineage = [v if isinstance(v, str) else str(v) for v in self.taxonomic_lineage]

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
    parent: Optional[Union[Union[str, SequenceFeatureFeatureId], list[Union[str, SequenceFeatureFeatureId]]]] = empty_list()
    was_generated_by: Optional[Union[str, URIorCURIE]] = None
    source_files: Optional[Union[Union[str, URI], list[Union[str, URI]]]] = empty_list()
    is_selected: Optional[Union[bool, Bool]] = None
    is_representative: Optional[Union[bool, Bool]] = None
    product: Optional[str] = None
    product_sources: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    taxonomic_lineage: Optional[Union[str, list[str]]] = empty_list()
    name: Optional[str] = None
    note: Optional[Union[str, list[str]]] = empty_list()
    dbxref: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    ontology_term: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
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

        if not isinstance(self.parent, list):
            self.parent = [self.parent] if self.parent is not None else []
        self.parent = [v if isinstance(v, SequenceFeatureFeatureId) else SequenceFeatureFeatureId(v) for v in self.parent]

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

        if not isinstance(self.taxonomic_lineage, list):
            self.taxonomic_lineage = [self.taxonomic_lineage] if self.taxonomic_lineage is not None else []
        self.taxonomic_lineage = [v if isinstance(v, str) else str(v) for v in self.taxonomic_lineage]

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if not isinstance(self.note, list):
            self.note = [self.note] if self.note is not None else []
        self.note = [v if isinstance(v, str) else str(v) for v in self.note]

        if not isinstance(self.dbxref, list):
            self.dbxref = [self.dbxref] if self.dbxref is not None else []
        self.dbxref = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.dbxref]

        if not isinstance(self.ontology_term, list):
            self.ontology_term = [self.ontology_term] if self.ontology_term is not None else []
        self.ontology_term = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.ontology_term]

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
    part_of: Optional[Union[Union[str, ResearchProjectId], list[Union[str, ResearchProjectId]]]] = empty_list()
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

        if not isinstance(self.part_of, list):
            self.part_of = [self.part_of] if self.part_of is not None else []
        self.part_of = [v if isinstance(v, ResearchProjectId) else ResearchProjectId(v) for v in self.part_of]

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
    has_input: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    has_output: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    process_category: Optional[Union[str, list[str]]] = empty_list()
    process_details: Optional[Union[Union[dict, Attribute], list[Union[dict, Attribute]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ProcessId):
            self.id = ProcessId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if not isinstance(self.has_input, list):
            self.has_input = [self.has_input] if self.has_input is not None else []
        self.has_input = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.has_input]

        if not isinstance(self.has_output, list):
            self.has_output = [self.has_output] if self.has_output is not None else []
        self.has_output = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.has_output]

        if not isinstance(self.process_category, list):
            self.process_category = [self.process_category] if self.process_category is not None else []
        self.process_category = [v if isinstance(v, str) else str(v) for v in self.process_category]

        self._normalize_inlined_as_list(slot_name="process_details", slot_type=Attribute, key_name="key", keyed=False)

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
    protocol_link: Optional[Union[str, URIorCURIE]] = None
    process_category: Optional[Union[Union[str, "MaterialProcessingEnum"], list[Union[str, "MaterialProcessingEnum"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MaterialTransformationProcessId):
            self.id = MaterialTransformationProcessId(self.id)

        if self.protocol_link is not None and not isinstance(self.protocol_link, URIorCURIE):
            self.protocol_link = URIorCURIE(self.protocol_link)

        if not isinstance(self.process_category, list):
            self.process_category = [self.process_category] if self.process_category is not None else []
        self.process_category = [v if isinstance(v, MaterialProcessingEnum) else MaterialProcessingEnum(v) for v in self.process_category]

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
    process_category: Optional[Union[Union[str, "DataGenerationEnum"], list[Union[str, "DataGenerationEnum"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DataGenerationProcessId):
            self.id = DataGenerationProcessId(self.id)

        if not isinstance(self.process_category, list):
            self.process_category = [self.process_category] if self.process_category is not None else []
        self.process_category = [v if isinstance(v, DataGenerationEnum) else DataGenerationEnum(v) for v in self.process_category]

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
    process_category: Optional[Union[Union[str, "DataTransformationEnum"], list[Union[str, "DataTransformationEnum"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DataTransformationProcessId):
            self.id = DataTransformationProcessId(self.id)

        if not isinstance(self.process_category, list):
            self.process_category = [self.process_category] if self.process_category is not None else []
        self.process_category = [v if isinstance(v, DataTransformationEnum) else DataTransformationEnum(v) for v in self.process_category]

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
        description="A score normalised so that scores from different searches compare, in bits.",
        meaning=EDAM["data_2335"])
    e_value = PermissibleValue(
        text="e_value",
        description="Expected number of hits at least this good by chance.",
        meaning=EDAM["data_1667"])
    p_value = PermissibleValue(
        text="p_value",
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

slots.treatment = Slot(uri=BRIDGE_CENTRAL_SCHEMA.treatment, name="treatment", curie=BRIDGE_CENTRAL_SCHEMA.curie('treatment'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.treatment, domain=None, range=Optional[str])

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

slots.derived_from = Slot(uri=BRIDGE_CENTRAL_SCHEMA.derived_from, name="derived_from", curie=BRIDGE_CENTRAL_SCHEMA.curie('derived_from'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.derived_from, domain=None, range=Optional[Union[Union[str, SampleId], list[Union[str, SampleId]]]])

slots.sample_of = Slot(uri=BRIDGE_CENTRAL_SCHEMA.sample_of, name="sample_of", curie=BRIDGE_CENTRAL_SCHEMA.curie('sample_of'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.sample_of, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.key = Slot(uri=BRIDGE_CENTRAL_SCHEMA.key, name="key", curie=BRIDGE_CENTRAL_SCHEMA.curie('key'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.key, domain=None, range=Optional[str])

slots.value = Slot(uri=BRIDGE_CENTRAL_SCHEMA.value, name="value", curie=BRIDGE_CENTRAL_SCHEMA.curie('value'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.value, domain=None, range=Optional[str])

slots.attribute_cv_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.attribute_cv_id, name="attribute_cv_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('attribute_cv_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.attribute_cv_id, domain=None, range=Optional[Union[str, URIorCURIE]])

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

slots.member_of = Slot(uri=BRIDGE_CENTRAL_SCHEMA.member_of, name="member_of", curie=BRIDGE_CENTRAL_SCHEMA.curie('member_of'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.member_of, domain=None, range=Optional[Union[Union[str, ContigCollectionCollectionId], list[Union[str, ContigCollectionCollectionId]]]])

slots.collection_id = Slot(uri=BRIDGE_CENTRAL_SCHEMA.collection_id, name="collection_id", curie=BRIDGE_CENTRAL_SCHEMA.curie('collection_id'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.collection_id, domain=None, range=Optional[str])

slots.collection_type = Slot(uri=BRIDGE_CENTRAL_SCHEMA.collection_type, name="collection_type", curie=BRIDGE_CENTRAL_SCHEMA.curie('collection_type'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.collection_type, domain=None, range=Optional[Union[str, "ContigCollectionTypeEnum"]])

slots.display_name = Slot(uri=BRIDGE_CENTRAL_SCHEMA.display_name, name="display_name", curie=BRIDGE_CENTRAL_SCHEMA.curie('display_name'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.display_name, domain=None, range=Optional[str])

slots.note = Slot(uri=BRIDGE_CENTRAL_SCHEMA.note, name="note", curie=BRIDGE_CENTRAL_SCHEMA.curie('note'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.note, domain=None, range=Optional[Union[str, list[str]]])

slots.dbxref = Slot(uri=BRIDGE_CENTRAL_SCHEMA.dbxref, name="dbxref", curie=BRIDGE_CENTRAL_SCHEMA.curie('dbxref'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.dbxref, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.ontology_term = Slot(uri=BRIDGE_CENTRAL_SCHEMA.ontology_term, name="ontology_term", curie=BRIDGE_CENTRAL_SCHEMA.curie('ontology_term'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.ontology_term, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.length_bp = Slot(uri=BRIDGE_CENTRAL_SCHEMA.length_bp, name="length_bp", curie=BRIDGE_CENTRAL_SCHEMA.curie('length_bp'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.length_bp, domain=None, range=Optional[int])

slots.taxonomic_lineage = Slot(uri=BRIDGE_CENTRAL_SCHEMA.taxonomic_lineage, name="taxonomic_lineage", curie=BRIDGE_CENTRAL_SCHEMA.curie('taxonomic_lineage'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.taxonomic_lineage, domain=None, range=Optional[Union[str, list[str]]])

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

slots.parent = Slot(uri=BRIDGE_CENTRAL_SCHEMA.parent, name="parent", curie=BRIDGE_CENTRAL_SCHEMA.curie('parent'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.parent, domain=None, range=Optional[Union[Union[str, SequenceFeatureFeatureId], list[Union[str, SequenceFeatureFeatureId]]]])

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

slots.part_of = Slot(uri=BRIDGE_CENTRAL_SCHEMA.part_of, name="part_of", curie=BRIDGE_CENTRAL_SCHEMA.curie('part_of'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.part_of, domain=None, range=Optional[Union[Union[str, ResearchProjectId], list[Union[str, ResearchProjectId]]]])

slots.associated_products = Slot(uri=BRIDGE_CENTRAL_SCHEMA.associated_products, name="associated_products", curie=BRIDGE_CENTRAL_SCHEMA.curie('associated_products'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.associated_products, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.protocol_link = Slot(uri=BRIDGE_CENTRAL_SCHEMA.protocol_link, name="protocol_link", curie=BRIDGE_CENTRAL_SCHEMA.curie('protocol_link'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.protocol_link, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.has_input = Slot(uri=BRIDGE_CENTRAL_SCHEMA.has_input, name="has_input", curie=BRIDGE_CENTRAL_SCHEMA.curie('has_input'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.has_input, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.has_output = Slot(uri=BRIDGE_CENTRAL_SCHEMA.has_output, name="has_output", curie=BRIDGE_CENTRAL_SCHEMA.curie('has_output'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.has_output, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.process_category = Slot(uri=BRIDGE_CENTRAL_SCHEMA.process_category, name="process_category", curie=BRIDGE_CENTRAL_SCHEMA.curie('process_category'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.process_category, domain=None, range=Optional[Union[str, list[str]]])

slots.process_details = Slot(uri=BRIDGE_CENTRAL_SCHEMA.process_details, name="process_details", curie=BRIDGE_CENTRAL_SCHEMA.curie('process_details'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.process_details, domain=None, range=Optional[Union[Union[dict, Attribute], list[Union[dict, Attribute]]]])

slots.Measurement_observed_property = Slot(uri=BRIDGE_CENTRAL_SCHEMA.observed_property, name="Measurement_observed_property", curie=BRIDGE_CENTRAL_SCHEMA.curie('observed_property'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Measurement_observed_property, domain=Measurement, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^bridge_property:[a-z0-9_]+$'))

slots.Measurement_raw_value = Slot(uri=BRIDGE_CENTRAL_SCHEMA.raw_value, name="Measurement_raw_value", curie=BRIDGE_CENTRAL_SCHEMA.curie('raw_value'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Measurement_raw_value, domain=Measurement, range=Optional[str])

slots.Attribute_key = Slot(uri=BRIDGE_CENTRAL_SCHEMA.key, name="Attribute_key", curie=BRIDGE_CENTRAL_SCHEMA.curie('key'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Attribute_key, domain=Attribute, range=str)

slots.Attribute_value = Slot(uri=BRIDGE_CENTRAL_SCHEMA.value, name="Attribute_value", curie=BRIDGE_CENTRAL_SCHEMA.curie('value'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Attribute_value, domain=Attribute, range=str)

slots.Attribute_numeric_value = Slot(uri=BRIDGE_CENTRAL_SCHEMA.numeric_value, name="Attribute_numeric_value", curie=BRIDGE_CENTRAL_SCHEMA.curie('numeric_value'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.Attribute_numeric_value, domain=Attribute, range=Optional[float])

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

slots.MaterialTransformationProcess_process_category = Slot(uri=BRIDGE_CENTRAL_SCHEMA.process_category, name="MaterialTransformationProcess_process_category", curie=BRIDGE_CENTRAL_SCHEMA.curie('process_category'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.MaterialTransformationProcess_process_category, domain=MaterialTransformationProcess, range=Optional[Union[Union[str, "MaterialProcessingEnum"], list[Union[str, "MaterialProcessingEnum"]]]])

slots.DataGenerationProcess_process_category = Slot(uri=BRIDGE_CENTRAL_SCHEMA.process_category, name="DataGenerationProcess_process_category", curie=BRIDGE_CENTRAL_SCHEMA.curie('process_category'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.DataGenerationProcess_process_category, domain=DataGenerationProcess, range=Optional[Union[Union[str, "DataGenerationEnum"], list[Union[str, "DataGenerationEnum"]]]])

slots.DataTransformationProcess_process_category = Slot(uri=BRIDGE_CENTRAL_SCHEMA.process_category, name="DataTransformationProcess_process_category", curie=BRIDGE_CENTRAL_SCHEMA.curie('process_category'),
                   model_uri=BRIDGE_CENTRAL_SCHEMA.DataTransformationProcess_process_category, domain=DataTransformationProcess, range=Optional[Union[Union[str, "DataTransformationEnum"], list[Union[str, "DataTransformationEnum"]]]])
