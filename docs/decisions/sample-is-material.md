# A Sample is material

Decided 2026-11-16, in https://github.com/doe-bridge/bridge-central-schema/issues/32#issuecomment-6932827732, and applied to `Sample` in https://github.com/doe-bridge/bridge-central-schema/pull/39.

## Question

Must a `Sample` be a material entity, something with mass that takes up space? Or can a sample be a transect, a pixel, a subset of a population, or words drawn from a document?

## Decision

A `Sample` is material. Anything else a measurement is made on is named by the measurement's `feature_of_interest`, which can point at anything, so it doesn't need to be a `Sample` or share a parent class with one.

## Inputs

- The first draft of `Sample`, in https://github.com/doe-bridge/bridge-central-schema/pull/16, said a sample is material. @turbomam's review comment of 2026-11-03 gave three conditions, the first being that it is material (`nmdc:MaterialEntity`), and listed a station or site and a MAG bin as things that are not samples: https://github.com/doe-bridge/bridge-central-schema/pull/16#discussion_r4458577362
- @corilo proposed on 2026-11-05 that `Sample` be a kind of `Material`, "a physical substance that can be handled, measured, and transformed": https://github.com/doe-bridge/bridge-central-schema/pull/16#issuecomment-6670910682
- @bmeluch suggested on 2026-11-04 a parent class for everything measured, with `Site`, `Subject` and `Sample` as children, or else letting measurements refer to any of them: https://github.com/doe-bridge/bridge-central-schema/issues/32#issuecomment-6641393437
- At the 2026-11-11 Samples, Projects and Processes squad hackathon, measurements on things that are not material were raised, such as the voltage of a photovoltaic panel and a respiration rate. Others held that everything measured is material, even data in storage. Afterwards @turbomam wrote that a material-only definition leaves out sampling of non-material things, such as words in a document or photons in an accelerator ring. The first commit of https://github.com/doe-bridge/bridge-central-schema/pull/39 (7e8a4a8) therefore left the material requirement out, as the standards below do.
- @dschristianson is drafting a class for sites, plots, transects and other places measurements are made: https://github.com/doe-bridge/bridge-central-schema/pull/60
- On 2026-11-16 @turbomam listed measured things in BER schemas that are hard to call material (genome bins, organisms and proteins, plots and whole plants, model runs) and proposed keeping `Sample` material and letting `feature_of_interest` point at anything: https://github.com/doe-bridge/bridge-central-schema/issues/32#issuecomment-6932827732
- @aclum asked on 2026-11-17 where "a sample does not have to be material" came from, and said the group had agreed a sample must be a material entity: https://github.com/doe-bridge/bridge-central-schema/pull/39#discussion_r4604320000
- @bmeluch agreed on 2026-11-18 that if plots and transects are the only non-physical samples, the physical feature work covers them and `Sample` can be physical again: https://github.com/doe-bridge/bridge-central-schema/pull/39#discussion_r4620534835

## Standards

- ISO 19156:2023 (the same text as OGC Abstract Specification Topic 20, https://docs.ogc.org/as/20-082r4/20-082r4.html) defines a Sample as "an object that is representative of a concept, real-world object or phenomenon", with three kinds: `MaterialSample` ("a physical, tangible Sample"), `SpatialSample` (a station, a transect, a swath) and `StatisticalSample` (a subset of a population). BRIDGE's `Sample` is ISO's `MaterialSample`.
- W3C SOSA (https://www.w3.org/TR/vocab-ssn/) does not make being material part of `sosa:Sample`. `Sample` keeps `sosa:Sample` as a close mapping, not an exact one.
- The ODM2 sampling feature type vocabulary (http://vocabulary.odm2.org/samplingfeaturetype/) puts specimens in the same list as sites, transects and scenes. `Sample` maps narrowly to `odm2sft:specimen` only.
- nmdc-schema, BASALT, KBase CDM and LAMBDA each define a sample as material, so the material definition maps to each of them without loss.

## Alternatives

1. `Sample` need not be material, as in ISO 19156 and SOSA. Benefit: one class covers specimens, transects and population subsets. Cost: a record can't show from its class alone whether it is a physical thing, and the mappings to nmdc-schema, BASALT, KBase CDM and LAMBDA become narrower than `Sample`.
2. `Sample` is material, and other measured things are reached through `feature_of_interest` (chosen). Benefit: `Sample` matches the BER schemas BRIDGE maps from. Cost: the schema can't check what `feature_of_interest` points at. That check is planned as a test over the loaded tables.
3. Add sibling classes later, following ISO 19156, such as a spatial or statistical sample class beside `Sample`. This stays open, and adding one would not change `Sample`.
4. Count data and information as material because they are stored somewhere. Not taken: it would make the material requirement exclude nothing.

## When to revisit

If a BRIDGE partner needs to record something sampled that is not material, such as a subset of a dataset, a set of numbers or a set of survey answers, and `feature_of_interest` on a measurement does not serve, reopen this page and consider alternative 3.
