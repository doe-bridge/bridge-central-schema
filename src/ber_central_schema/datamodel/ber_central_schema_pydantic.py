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
                    'modules (currently: core.yaml, measurements.yaml, '
                    'samples.yaml, attributes.yaml, ber_feature_model.yaml and '
                    'research_project.yaml).',
     'id': 'https://w3id.org/ber-data/bridge-central-schema',
     'imports': ['linkml:types',
                 'core',
                 'measurements',
                 'samples',
                 'attributes',
                 'ber_feature_model',
                 'research_project',
                 'process'],
     'license': 'Apache-2.0',
     'name': 'ber-central-schema',
     'prefixes': {'MIXS': {'prefix_prefix': 'MIXS',
                           'prefix_reference': 'https://w3id.org/mixs/'},
                  'bridge_central_schema': {'prefix_prefix': 'bridge_central_schema',
                                            'prefix_reference': 'https://w3id.org/ber-data/bridge-central-schema/'},
                  'edam': {'prefix_prefix': 'edam',
                           'prefix_reference': 'http://edamontology.org/'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'schema': {'prefix_prefix': 'schema',
                             'prefix_reference': 'http://schema.org/'}},
     'see_also': ['https://github.com/doe-bridge/bridge-central-schema',
                  'https://github.com/doe-bridge/lakehouse-registry'],
     'source_file': 'src/ber_central_schema/schema/ber_central_schema.yaml',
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
    bit_score = "bit_score"
    """
    A score normalised so that scores from different searches compare, in bits.
    """
    e_value = "e_value"
    """
    Expected number of hits at least this good by chance.
    """
    p_value = "p_value"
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
         'domain_of': ['Identified'],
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
                      'source_record_id and source_field.'],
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
    unit: Optional[str] = Field(default=None, description="""The unit as a UCUM code, written in printable ASCII (for example um, not µm). Leave empty for values without a unit, such as pH. The source's own spelling stays in raw_value. UCUM is a grammar rather than a fixed list, so most units can be written even when no common code exists, and annotations in braces cover counted things ({cells}/g). When a unit cannot be written in UCUM, leave unit empty and keep the source's unit in raw_value. Many units from QUDT (used by ESS-DIVE) carry a UCUM code (qudt:ucumCode) that can go here.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:has_unit'], 'domain_of': ['Measurement']} })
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
    treatment: Optional[str] = Field(default=None, description="""The experimental treatment applied to the target measured, such as a warming or nitrogen addition plot, kept apart from measurement_method because downstream users filter and compare on it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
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
         'domain_of': ['Sample', 'ResearchProject', 'Process'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample', 'ResearchProject', 'Process'],
         'slot_uri': 'schema:description'} })
    derived_from: Optional[list[str]] = Field(default=None, description="""The samples this sample was taken or made from, such as the scoop of mud a silt fraction was separated from, or the cores pooled into a composite.""", json_schema_extra = { "linkml_meta": {'aliases': ['subsample of', 'child of', 'parent sample'],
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
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified'],
         'slot_uri': 'schema:identifier'} })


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
                       'value': 'edam:data_1667'}]} })
    numeric_value: Optional[float] = Field(default=None, title="Numeric value", description="""value read as a number, only for keys known to be numeric. value keeps the source text, so 3.4e-28 and 3.40E-28 stay distinguishable.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:has_numeric_value', 'OBI:0001937'],
         'comments': ['Defined here rather than in measurements.yaml or '
                      'attributes.yaml so that Attribute and Measurement share one '
                      'definition. Before this, each module defined its own '
                      'numeric_value with the same URI.'],
         'domain_of': ['Measurement', 'Attribute'],
         'exact_mappings': ['kb_cdm:numeric_value']} })


class Contig(ConfiguredBaseModel):
    """
    A reference sequence, chromosome, scaffold, or contig that features are located on.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'bridge_central_schema:Contig',
         'from_schema': 'https://w3id.org/ber-data/bridge-central-schema/feature-model',
         'title': 'Contig'})

    contig_id: str = Field(default=..., title="Contig ID", description="""Native NMDC or source-system identifier for the contig or scaffold.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig'], 'slot_uri': 'bridge_central_schema:contig_id'} })
    member_of: Optional[list[str]] = Field(default=None, title="Member of", description="""Contig collections this contig belongs to, for example its isolate genome, or both its assembly and its MAG bin.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig'],
         'notes': ['Multivalued because one metagenome contig belongs to its assembly '
                   'and can also be binned into a MAG. Membership in a bin is a '
                   "statement by the binning workflow, so the bin's own "
                   'was_generated_by names that workflow rather than the assembly.'],
         'slot_uri': 'bridge_central_schema:member_of'} })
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
    taxonomic_lineage: Optional[list[str]] = Field(default=None, title="Taxonomic lineage", description="""Ranked lineage path, domain to strain, one string per rank.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig', 'ContigCollection', 'SequenceFeature'],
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
         'slot_uri': 'bridge_central_schema:taxonomic_lineage'} })
    lineage_confidence: Optional[float] = Field(default=None, title="Lineage confidence", description="""Fraction of the contig's genes with a taxonomic hit whose lineage agrees with taxonomic_lineage.""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'comments': ['Third column of the scaffold lineage file '
                      '(prefix_scaffold_lineage.tsv) from the NMDC metagenome '
                      'annotation workflow, written by create_scaffold_lineage.py from '
                      'the gene phylogeny file '
                      '(https://github.com/microbiomedata/mg_annotation/blob/1bfcf898975cd2aa90906a54637d1380471c47c1/functional-annotation.wdl#L195).',
                      "The script is part of JGI's IMG Annotation Pipeline "
                      '(https://code.jgi.doe.gov/img/img-pipelines/img-annotation-pipeline/-/blob/5.3.0/bin/functional_annotation/create_scaffold_lineage.py, '
                      "version 5.3.0, the version NMDC's workflow image installs).",
                      'In NMDC files the value is per scaffold. Nearly every scaffold '
                      'in NMDC metagenome assemblies is a single contig.',
                      'taxonomic_lineage is the most specific rank at which at least '
                      '51% of those genes agree, or at least 3 genes when the contig '
                      'has 4 to 9.',
                      'Read it with lineage_gene_count. A short contig often has one '
                      'gene with a hit, and then the value is 1.0.'],
         'domain_of': ['Contig'],
         'slot_uri': 'bridge_central_schema:lineage_confidence'} })
    lineage_gene_count: Optional[int] = Field(default=None, title="Lineage gene count", description="""Number of the contig's genes with a taxonomic hit that lineage_confidence is computed from.""", ge=1, json_schema_extra = { "linkml_meta": {'comments': ["The contig's rows in the gene phylogeny file "
                      '(prefix_gene_phylogeny.tsv). The scaffold lineage file does not '
                      'include it.'],
         'domain_of': ['Contig'],
         'slot_uri': 'bridge_central_schema:lineage_gene_count'} })
    lineage_was_generated_by: Optional[str] = Field(default=None, title="Lineage was generated by", description="""The workflow execution that computed this contig's taxonomic_lineage, lineage_confidence and lineage_gene_count.""", json_schema_extra = { "linkml_meta": {'comments': ['Usually an annotation workflow execution, not the assembly that '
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
    taxonomic_lineage: Optional[list[str]] = Field(default=None, title="Taxonomic lineage", description="""Ranked lineage path, domain to strain, one string per rank.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig', 'ContigCollection', 'SequenceFeature'],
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
         'slot_uri': 'bridge_central_schema:taxonomic_lineage'} })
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
                   'pipeline reports about a gene, linked to the gene through parent '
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
                   'member_of. That is the IMG Taxon OID for an IMG metagenome and the '
                   'assembly workflow execution for NMDC. collection_id and feature_id '
                   'together are not always enough, because separate annotation runs '
                   'or files for the same assembly can reuse a feature_id. In that '
                   "case also keep the feature's was_generated_by (the annotation run) "
                   'or its source_files.',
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
         'notes': ["A protein-coordinate feature's parent is the same CDS. "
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
                   'the row has target positions, and in dbxref when it does not. An '
                   'EC number goes in ontology_term.',
                   'Converters move accessions out of this column because real files '
                   'put them here. Measured 2026-09-11, 7 of 14 real NMDC GFF file '
                   'types put a bare database accession in GFF3 column 3 (Pfam, COG, '
                   "TIGRFAM, SMART, and others), and NMDC's ko_ec GFF packs two "
                   '(KO:K00059__EC:1.1.1.100). The converter writes the KO to dbxref '
                   'and the EC number to ontology_term.',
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
                   'accession goes in dbxref as a CURIE (rfam:RF02005).'],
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
    parent: Optional[list[str]] = Field(default=None, title="Parent", description="""GFF3 column-9 Parent tag(s).""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'exact_mappings': ['gff3:Parent'],
         'notes': ['Multivalued because one feature can belong to several parents, '
                   'such as an exon shared by multiple transcripts. This differs from '
                   'a discontinuous feature, which repeats the same ID across multiple '
                   'GFF3 lines.',
                   'The 2026-09-17 BRIDGE discussion confirmed that this relationship '
                   'does not have to be flattened into a join table.'],
         'slot_uri': 'bridge_central_schema:parent'} })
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
    taxonomic_lineage: Optional[list[str]] = Field(default=None, title="Taxonomic lineage", description="""Ranked lineage path, domain to strain, one string per rank.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contig', 'ContigCollection', 'SequenceFeature'],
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
         'slot_uri': 'bridge_central_schema:taxonomic_lineage'} })
    name: Optional[str] = Field(default=None, title="Name", description="""Human-readable name, not an identifier and not unique: for a contig collection an organism and strain or a bin label; for a feature the GFF3 Name, its display name.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ContigCollection', 'SequenceFeature'],
         'exact_mappings': ['gff3:Name', 'biolink:name'],
         'slot_uri': 'bridge_central_schema:display_name'} })
    note: Optional[list[str]] = Field(default=None, title="Note", description="""GFF3 Note values, free-text remarks about the feature, in source order.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'exact_mappings': ['gff3:Note'],
         'list_elements_ordered': True,
         'slot_uri': 'bridge_central_schema:note'} })
    dbxref: Optional[list[str]] = Field(default=None, title="Database cross-reference", description="""GFF3 Dbxref values, db:id references to records in other databases, in source order. Unlike stable_identifiers, a cross-reference can point at a related record rather than at this feature itself, such as a GeneID on a CDS.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['biolink:xref'],
         'domain_of': ['SequenceFeature'],
         'exact_mappings': ['gff3:Dbxref'],
         'list_elements_ordered': True,
         'slot_uri': 'bridge_central_schema:dbxref'} })
    ontology_term: Optional[list[str]] = Field(default=None, title="Ontology term", description="""GFF3 Ontology_term values, ontology term CURIEs such as GO:0003677, in source order.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SequenceFeature'],
         'exact_mappings': ['gff3:Ontology_term'],
         'list_elements_ordered': True,
         'slot_uri': 'bridge_central_schema:ontology_term'} })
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
         'notes': ["A protein-coordinate feature's parent is the same CDS. "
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
         'domain_of': ['Sample', 'ResearchProject', 'Process'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample', 'ResearchProject', 'Process'],
         'slot_uri': 'schema:description'} })
    websites: Optional[list[str]] = Field(default=None, description="""The websites associated with the research project.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['nmdc:websites', 'basalt_schema:websites'],
         'domain_of': ['ResearchProject']} })
    part_of: Optional[list[str]] = Field(default=None, description="""The larger initiative, investigation, or campaign this research project is part of.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResearchProject'], 'exact_mappings': ['nmdc:part_of']} })
    associated_products: Optional[list[str]] = Field(default=None, description="""External link(s) to products associated with the project, such as publications, datasets, or software.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResearchProject'],
         'narrow_mappings': ['nmdc:alternative_identifiers',
                             'nmdc:associated_dois',
                             'basalt_schema:associated_dois']} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified'],
         'slot_uri': 'schema:identifier'} })


class Process(Identified, Thing):
    """
    A process within the BRIDGE framework, representing a sequence of actions or steps taken to achieve a specific outcome.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'from_schema': 'https://w3id.org/ber-data/process',
         'mixins': ['Identified']})

    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample', 'ResearchProject', 'Process'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample', 'ResearchProject', 'Process'],
         'slot_uri': 'schema:description'} })
    has_input: Optional[list[str]] = Field(default=None, description="""The entity input to the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process'], 'exact_mappings': ['nmdc:has_input']} })
    has_output: Optional[list[str]] = Field(default=None, description="""The output produced by the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process'], 'exact_mappings': ['nmdc:has_output']} })
    process_category: Optional[list[str]] = Field(default=None, description="""A label representing the type of process if it falls into a commonly used category.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process']} })
    process_details: Optional[list[Attribute]] = Field(default=None, description="""Additional details about the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process']} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified'],
         'slot_uri': 'schema:identifier'} })


class MaterialTransformationProcess(Process):
    """
    A process that transforms physical entities into other physical entities.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['nmdc:MaterialProcessing',
                            'basalt_schema:SampleProcessing'],
         'from_schema': 'https://w3id.org/ber-data/process',
         'slot_usage': {'process_category': {'name': 'process_category',
                                             'range': 'MaterialProcessingEnum'}}})

    protocol_link: Optional[str] = Field(default=None, description="""A link to a document describing the protocol used in the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MaterialTransformationProcess']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample', 'ResearchProject', 'Process'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample', 'ResearchProject', 'Process'],
         'slot_uri': 'schema:description'} })
    has_input: Optional[list[str]] = Field(default=None, description="""The entity input to the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process'], 'exact_mappings': ['nmdc:has_input']} })
    has_output: Optional[list[str]] = Field(default=None, description="""The output produced by the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process'], 'exact_mappings': ['nmdc:has_output']} })
    process_category: Optional[list[MaterialProcessingEnum]] = Field(default=None, description="""A label representing the type of process if it falls into a commonly used category.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process']} })
    process_details: Optional[list[Attribute]] = Field(default=None, description="""Additional details about the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process']} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified'],
         'slot_uri': 'schema:identifier'} })


class DataGenerationProcess(Process):
    """
    A process that generates data about physical entities.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['nmdc:DataGeneration',
                            'basalt_schema:DataGenerationActivity'],
         'from_schema': 'https://w3id.org/ber-data/process',
         'slot_usage': {'process_category': {'name': 'process_category',
                                             'range': 'DataGenerationEnum'}},
         'todos': ['how does the idea of data generation as a process relate to the '
                   'Measurement class?']})

    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample', 'ResearchProject', 'Process'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample', 'ResearchProject', 'Process'],
         'slot_uri': 'schema:description'} })
    has_input: Optional[list[str]] = Field(default=None, description="""The entity input to the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process'], 'exact_mappings': ['nmdc:has_input']} })
    has_output: Optional[list[str]] = Field(default=None, description="""The output produced by the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process'], 'exact_mappings': ['nmdc:has_output']} })
    process_category: Optional[list[DataGenerationEnum]] = Field(default=None, description="""A label representing the type of process if it falls into a commonly used category.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process']} })
    process_details: Optional[list[Attribute]] = Field(default=None, description="""Additional details about the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process']} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified'],
         'slot_uri': 'schema:identifier'} })


class DataTransformationProcess(Process):
    """
    A process that transforms data.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['nmdc:WorkflowExecution',
                            'basalt_schema:DataProcessingActivity'],
         'from_schema': 'https://w3id.org/ber-data/process',
         'slot_usage': {'process_category': {'name': 'process_category',
                                             'range': 'DataTransformationEnum'}}})

    name: Optional[str] = Field(default=None, description="""A human-readable name for a Thing.""", json_schema_extra = { "linkml_meta": {'aliases': ['label', 'title'],
         'domain_of': ['Sample', 'ResearchProject', 'Process'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description of a Thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample', 'ResearchProject', 'Process'],
         'slot_uri': 'schema:description'} })
    has_input: Optional[list[str]] = Field(default=None, description="""The entity input to the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process'], 'exact_mappings': ['nmdc:has_input']} })
    has_output: Optional[list[str]] = Field(default=None, description="""The output produced by the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process'], 'exact_mappings': ['nmdc:has_output']} })
    process_category: Optional[list[DataTransformationEnum]] = Field(default=None, description="""A label representing the type of process if it falls into a commonly used category.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process']} })
    process_details: Optional[list[Attribute]] = Field(default=None, description="""Additional details about the process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Process']} })
    id: str = Field(default=..., description="""A unique identifier for a Thing. When the data provider does not supply an id, the loader assigns one. That id need not stay the same across loads, but it must be unique within a load so records can be joined.""", json_schema_extra = { "linkml_meta": {'aliases': ['identifier', 'primary key'],
         'close_mappings': ['dcterms:identifier'],
         'domain_of': ['Identified'],
         'slot_uri': 'schema:identifier'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Thing.model_rebuild()
Identified.model_rebuild()
Measurable.model_rebuild()
Measurement.model_rebuild()
Sample.model_rebuild()
Attribute.model_rebuild()
Contig.model_rebuild()
ContigCollection.model_rebuild()
SequenceFeature.model_rebuild()
AlignmentTarget.model_rebuild()
FeatureLocation.model_rebuild()
LocationPart.model_rebuild()
ResearchProject.model_rebuild()
Process.model_rebuild()
MaterialTransformationProcess.model_rebuild()
DataGenerationProcess.model_rebuild()
DataTransformationProcess.model_rebuild()
