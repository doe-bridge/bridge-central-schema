# PhysicalFeature: items to revisit

These are design questions for `PhysicalFeature`; resolved items record the decisions made.

1. **Bounding boxes and `location_coordinates`.** Discuss whether bounding boxes are common enough across BRIDGE to need a dedicated slot or other shared handling. The existing `location_coordinates` slot could hold bounding box coordinates; confirm the intended JSON representation and whether that is sufficient.
2. **Habitat and environment type.** Consider a dedicated habitat or environment type slot, or whether the `Attribute` concept can cover this and other observations or characterizations of a physical feature.
3. **Physical feature type.** Revisit the `physical_feature_type` slot. BASIN-3D has a feature type, but ESS-DIVE deliberately omitted one because an enumeration that contributors would use consistently seemed impractical. ESS-DIVE instead encourages contributors to include common feature type descriptors in the location name or description; examples are currently in a figure in the [ESS-DIVE instructions](https://github.com/ess-dive-workspace/essdive-location-metadata/blob/release-v2.0.0/instructions.md).
4. **Source location identifiers.** Discuss why `source_location_id` is needed alongside `id` and whether source identifiers should follow a common pattern across BRIDGE classes, including `Measurement.source_record_id`.
5. **Site.** Reconcile the Site concept with `PhysicalFeature`, including whether Site should be a subclass or use a physical feature reference.
6. **Notes — Resolved.** Renamed `notes` to `additional_details` for additional context about the physical feature, retaining the ESS-DIVE `notes` mapping.
7. **`other` enum values.** `ElevationDatumEnum` and `VerticalPositionReferenceEnum` currently include `other` for ESS-DIVE compatibility. Discuss how to handle these values, which are not desired in BRIDGE schemas.
8. **Both coordinate systems.** Discuss whether a physical feature may supply both latitude/longitude and the complete alternate-coordinate suite. The current schema requires one complete suite and prohibits supplying both.
9. **Geometry as a position.** Discuss whether `location_coordinates` alone should satisfy the geocoordinate requirement, so that latitude/longitude, the complete alternate-coordinate suite, or `location_coordinates` would be required. Currently, every physical feature requires latitude/longitude or the complete alternate-coordinate suite, with a representative point for curves and surfaces; `location_coordinates` alone is insufficient. Related to #1.
10. **Support for human structure.** Do we need a volume shape for human structures like a greenhouse? (if we decide to support these types of human locations)
11. **`location_coordinates` for a point.** Decide if a point can have `location_coordinates` give that lat/long or alt_ suite are required.
