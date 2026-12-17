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

- Run `just validate-terms`. This runs `linkml-term-validator` over the full
  schema (via `ber_central_schema_container.yaml`, whose import closure covers
  every module) and must pass with **zero issues**. CI runs the same check on
  every PR.
- The tool checks only enum `meaning` fields. Mappings and bare URIs must be
  verified separately against the source ontology (OAK/semantic-sql, OLS, or
  the ontology's own published source), confirming the label.
- Adapter configuration lives in `oak_config.yaml`; most prefixes resolve
  live (note EDAM terms must be written with the uppercase `EDAM:` prefix,
  which its semantic-sql build answers). MIxS has no working OAK adapter and
  resolves from the hand-verified seed cache in
  `.linkml-term-validator-cache/` — read that directory's README before
  adding MIXS terms.
- The validator accepts a permissible value as matching when the ontology
  label equals its name, `title`, `description`, or an alias. When a value's
  name deliberately differs from the ontology label, record the exact label
  in `title` or `aliases` rather than loosening the check. (The tool also
  reads `label`-tagged annotations, but as of linkml-term-validator 0.x it
  crashes on LinkML's inline `annotations: {label: ...}` form, so use
  `aliases`.)
