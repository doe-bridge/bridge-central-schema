# Experiments, treatments and phenotypes

How the Experiment, Treatment, PhenotypicMeasurement and
PhenotypeAnnotation classes fit together, with one worked soil
microbiome example and one worked plant example. The classes arrive in
four pull requests (Experiment, Treatment, PhenotypicMeasurement,
PhenotypeAnnotation); this page is their shared map.

## The chain from design to outcome

```
ResearchProject        the funded unit (draft PR #48)
    ▲ part_of_project
Experiment             one designed unit of work: a trial, a survey,
    ▲                  one season of a campaign
    │ part_of_experiment
Treatment              one level of one varied factor; the control arm
    ▲                  is a record with is_control true
    │ applied_treatments
Sample                 the material; lineage in derived_from
    ▲ feature_of_interest
Measurement            a stated fact about a thing
```

Three rules carry most of the model:

1. **A condition is a Measurement.** Environment and husbandry
   conditions are Measurement records with `feature_of_interest` the
   Experiment id and `value_role: setting` (a programmed temperature)
   or `measured` (a sensed one), written once per experiment. There is
   no Environment class.
2. **A varied condition is a Treatment.** Something deliberately set
   differently between groups, so the groups can be compared, is one
   Treatment record per level. The same fact can be either: 22 °C for
   every plant is a setting; 22 °C for half the plants and 30 °C for
   the other half is a factor with two levels.
3. **An empty table is information.** No Treatment records means
   nothing was varied (an observational study). No Process records
   means the acts were not tracked. Neither is missing data.

## Measured and claimed

| | class | stands on | example |
|---|---|---|---|
| measured | PhenotypicMeasurement (is_a Measurement) | the value, method and source fields | shoot area 98.9 mm², RGB imaging |
| claimed | PhenotypeAnnotation | a required single_reference | "Sphagnum productivity declines under warming" (Norby et al. 2019) |

A Measurement with `value_role: interpreted` summarizes measurements in
the same dataset. A PhenotypeAnnotation comes from a publication or a
curator, always names its reference, can be negated (a non-motile
isolate), and names the Treatment levels it holds under in
`condition_treatments`.

## Worked example: a soil microbiome survey and a manipulation

**Survey (East River).** One Experiment record ("East River watershed
bulk soil survey", part_of_project the NMDC study, dataset DOIs in
associated_datasets). Each core is a Sample pointing at the Experiment
through `associated_experiment`, with `applied_treatments` empty: the
survey varied nothing. Site conditions are setting- or measured-role
Measurements against the Experiment. The processing chain from core to
aliquot to extract is Sample records linked by `derived_from`, with the
dated acts as Process records (draft PR #49) when a source has them.

**Manipulation (SPRUCE).** The same shape plus one filled table: five
Treatment records share `factor_name: temperature_differential` (+0
with `is_control: true`, +2.25, +4.5, +6.75, +9), and each peat Sample
points at its level. A literature claim about the outcome — Sphagnum
productivity declined, Norby et al. 2019 — is a PhenotypeAnnotation
whose `condition_treatments` names the +9 level.

## Worked example: a greenhouse plant experiment

**OPAL study 67.** One Experiment record carries the design (12
genotypes × 6 doses × 5 replicates, dates, the APPL facility). Six
Treatment records share `factor_name: spike_dose`; the zero dose has
`is_control: true`. Each plant is one Sample with
`associated_experiment` and one entry in `applied_treatments`.
Phenotypes land as PhenotypicMeasurement records: shoot area with the
entity (PO shoot system) and characteristic (PATO area) as terms,
because the export carries no pre-composed trait accession. Watering
Wednesdays and Fridays is study metadata, not per-plant records: no one
tracks the pouring, and the schema does not ask them to.

In a multi-factor design (OPAL crosses genotype with dose), the control
group is the set of samples whose every applied treatment has
`is_control: true`. Control levels are marked; the control group falls
out as a query.

## MIAPPE mapping

The backbone maps one to one; the rest maps by design. PPEO is the OWL
rendering of MIAPPE, so ppeo mappings carry MIAPPE names.

| MIAPPE | BRIDGE | how |
|---|---|---|
| Investigation | ResearchProject (draft PR #48) | one to one |
| Study | Experiment (`exact_mappings: ppeo:study`) | one to one |
| Person | Person (draft PR #48) | one to one |
| Event | Process (draft PR #49) | one to one |
| Data File | Dataset (draft PR #42) | one to one |
| Observation Unit | Sample | two MIAPPE classes collapse into |
| Sample | Sample, `derived_from` the unit's record | one class with lineage |
| Biological Material | Strain + OrganismTaxon (PR #84) | one class splits into two |
| Experimental Factor | Treatment records sharing `factor_name` | one factor record becomes rows, one per level |
| Environment parameter | Measurement with `value_role: setting` on the Experiment | pattern, not a class |
| Observed Variable | `observed_property` + `measurement_method` + `unit` | the triplet on Measurement |
| Trait | `trait_term`, or `trait_entity_term` + `trait_characteristic_term` | PhenotypicMeasurement columns |
| Method | `measurement_method` | existing slot |
| Scale | `unit` (UCUM), `coded_value` for ordinal scales | existing slots |

The test of the mapping is round-trippability: a MIAPPE export ingests
without loss, and regenerating it is joins and group-bys. The OPAL
study 67 export exercises every row of this table except Person and
Data File.

## What stays out, for now

- **ObservationUnit as a class**: Sample plus `derived_from` covers it;
  a position slot can be added if a source needs spatial layout.
- **The MIxS environmental triad** (env_broad_scale, env_local_scale,
  env_medium): three draft conventions exist on branches; one should be
  chosen before any merges.
- **Requiring measurement_id**: `supported_by` on PhenotypeAnnotation
  takes ids when a source has them; forcing ids onto every Measurement
  row serves only that join.
- **TreatmentProcess**: the dated act of applying a treatment composes
  with Process (draft PR #49) through a future `implements_treatment`
  slot, once Process lands.
