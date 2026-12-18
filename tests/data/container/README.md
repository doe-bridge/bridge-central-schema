# Container examples

Each file in `tests/data/container/valid/` and `tests/data/container/invalid/` is one `Database` document: lists of records, one list per table, as they would be loaded together. Examples of a single record of one class are in `tests/data/valid/`, `tests/data/invalid/` and `tests/data/problem/`. Every sample, measurement and attribute row in a valid file must also exist as a single-record example in `tests/data/valid` (checked by `test_valid_container_rows_are_existing_examples` in `tests/test_database.py`), so each of those records' sources is cited once, in that file's header comment. Other rows cite their sources in the container file's own comments.

## One home for each fact

A fact should be stored once, on the record it is about, in the slot meant for it. A copy elsewhere can disagree with the original, and a query has to join across tables to find out which value is right. When a fact has to appear in two places, who keeps the copies in step is not decided yet.

`tests/data/container/valid/Database-credit-grow-and-blue-hole.yaml` shows where each kind of fact goes today, and where some facts still sit in a second-best place because the schema has no better one yet.

| fact | where the example puts it | why |
|---|---|---|
| When the GROW surface water sample was collected | an `Attribute` row on the sample `nmdc:bsm-11-je8b1157`, key `collection_date` | The date describes the sample, not the dataset made from it. `Sample` has no collection date slot yet. See https://github.com/doe-bridge/bridge-central-schema/issues/13 |
| When the Blue Hole samples were collected (May 2019) | an `event_dates` entry with event `collected` on the figshare dataset's credit record | The source describes only the dataset and names no samples, so there is no sample record to put the date on |
| The GOLD sequencing project `Gp0503312` and GOLD analysis project `Ga0451497` behind the JGI dataset | `related_identifiers` on the dataset's credit record, as the KBase credit_engine source gives them | Their home is a sequencing process record that takes the sample as input and produces the data. `DataGenerationProcess` exists, but `Database` has no list for it yet. See https://github.com/doe-bridge/bridge-central-schema/issues/102 . The source calls `Gp0503312` a GOLD sample ID. NMDC lists it as the GOLD sequencing project of `nmdc:omprc-11-ek9xpz19` |
| The GROW project's name, description, websites, the studies it is part of, and the datasets that are part of it | the GROW project's credit record | Their home is a `ResearchProject` record. `Database` has no list for `ResearchProject` yet either |
| Who did what, funding, license, publisher and citation details | the credit records, contributor role rows, people and organizations | These are what credit metadata is for |

## Facts from more than one source

The credit records cite their source in `credit_metadata_source`, with the source's own update time where it gives one. The sample and attribute rows cite theirs in the header comments of their single-record examples. When two sources give different values for the same fact, the schema does not yet say how to record both. Credit for query results (which citation and license apply to a set of returned records) is open in https://github.com/doe-bridge/bridge-central-schema/issues/44 .

## When the credit classes change

The credit metadata classes are being flattened into separate tables. This example will be rewritten to match.
