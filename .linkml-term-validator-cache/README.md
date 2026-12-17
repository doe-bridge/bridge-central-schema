# linkml-term-validator label cache

Committed label cache for `just validate-terms` (see `oak_config.yaml` at the
repo root). One directory per CURIE prefix, each holding a `terms.csv` with
`curie,label,retrieved_at` rows.

The `mixs/` entries are **hand-verified seeds**: MIxS is published as a
LinkML schema, not OWL, so no OAK adapter can serve it and the validator can
only resolve its terms from this cache. Before adding a row here, verify the
id and label yourself against the source: the term's `title` in
<https://github.com/GenomicsStandardsConsortium/mixs>
`src/mixs/schema/mixs.yaml` (match on `slot_uri`/`class_uri`).

A MIXS term that has no row here fails validation on purpose: that is the
prompt to go verify it. This directory can be retired entirely once OAK can
read a LinkML schema as a vocabulary
(<https://github.com/INCATools/ontology-access-kit> feature request).

Prefixes with a live adapter (for example PECO and EDAM) also write rows
here as an ordinary cache when the validator runs; those directories are
refreshable, need no hand-verification, and are gitignored.
