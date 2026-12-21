# Instructions for coding agents

## Ontology terms must be validated before any PR

Every ontology term in this schema — enum `meaning` values, `*_mappings`
(exact, close, related, narrow, broad), `slot_uri`/`class_uri`, and any other
CURIE or URI pointing at an external vocabulary — must be validated before a
PR is generated. Never emit an ontology id from memory: ids that "look right"
have shipped wrong before (PR #90's factor-type enum cited retired and
mismatched EO terms throughout, caught only in human review).

Validation means two checks for each id:

1. **It resolves** in the current release of its source ontology and is not
   obsolete.
2. **Its label matches the intended concept**, read by a human or agent, not
   assumed from the id.

How to do it:

- Run `just validate-terms`. This runs linkml-term-validator (via
  `src/ber_central_schema/validate_terms.py`) over the full schema
  (`ber_central_schema_container.yaml`, whose import closure covers every
  module) and must pass. CI runs the same check on every PR.
- The tool checks only enum `meaning` fields. Mappings and bare URIs must be
  verified separately against the source ontology (OAK/semantic-sql, OLS, or
  the ontology's own published source), confirming the label.
- Adapter configuration lives in `oak_config.yaml`; prefixes listed there
  resolve live (note EDAM terms must be written with the uppercase `EDAM:`
  prefix, which its semantic-sql build answers). A term under any other
  prefix fails the run — except **MIXS**, which is on the skip list in
  `validate_terms.py` because no OAK adapter can read MIxS (a LinkML schema,
  not OWL; issue #113, upstream INCATools/ontology-access-kit#963). Skipped
  MIXS terms are reported but NOT validated, so every MIXS id must be
  verified by hand against `src/mixs/schema/mixs.yaml` in
  GenomicsStandardsConsortium/mixs (match `slot_uri`/`class_uri`; the label
  is the `title`) before it goes into a PR.
- The validator accepts a permissible value as matching when the ontology
  label equals its name, `title`, `description`, or an alias. When a value's
  name deliberately differs from the ontology label, record the exact label
  in `title` or `aliases` rather than loosening the check. (The tool also
  reads `label`-tagged annotations, but as of linkml-term-validator 0.x it
  crashes on LinkML's inline `annotations: {label: ...}` form, so use
  `aliases`.)
