# linkml-term-validator label cache

Committed label cache for `just validate-terms` (see `oak_config.yaml` at the
repo root). One directory per CURIE prefix, each holding a `terms.csv` with
`curie,label,retrieved_at` rows.

The `mixs/` and `edam/` entries are **hand-verified seeds**: neither prefix
has a working OAK adapter (MIxS is LinkML, not OWL; EDAM's semantic-sql build
only answers uppercase `EDAM:` CURIEs), so the validator can only resolve
these terms from this cache. Before adding a row here, verify the id and
label yourself against the source:

- MIxS: the term's `title` in
  <https://github.com/GenomicsStandardsConsortium/mixs>
  `src/mixs/schema/mixs.yaml` (match on `slot_uri`/`class_uri`).
- EDAM: <https://edamontology.org/> or OLS, keeping the label exactly as
  published.

A schema term under these prefixes that has no row here fails validation on
purpose: that is the prompt to go verify it.

Prefixes with a live adapter (for example PECO) may also write rows here as
an ordinary cache; those rows are refreshable and need no hand-verification.
