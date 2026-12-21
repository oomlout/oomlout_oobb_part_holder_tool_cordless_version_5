<!-- oobb-presentation:start -->
# DeWalt 18 V XR wraparound base holder · AI notes

Part ID `oobb_part_holder_tool_cordless_battery_base_8_width_5_height_90_depth_dewalt_18_volt_xr`

[Part folder](./) · [Project workflow](../../README_AI.md)

## Inputs

Edit the [source definition](../../config/part_details/oobb_part_holder_tool_cordless_battery_base_8_width_5_height_90_depth_dewalt_18_volt_xr/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/oobb_part_holder_tool_cordless_battery_base_8_width_5_height_90_depth_dewalt_18_volt_xr/working.yaml) · [Generated record](working.yaml)

[Geometry recipe](../../helper/three_d/battery_base/reference.md) · [Production SCAD](3dpr.scad) · [Indexed piece](part_1/) · [Print settings and validation](plates.yaml)

## Geometry and constraints

User requested one holder for a variety of cordless DeWalt tools, supporting the exterior of the inverted battery base with the battery slot free.

Millimetres from the centre of the back face. X across, Y up, Z out from the wall. Each shelf rises from Y -18 at its inner edge to Y -9 at the side wall. Print with Z up.

The 50 mm opening clears the modelled grips up to 42 mm and the 48 mm DCF787 upper shoe insert. It leaves 8.5 mm of nominal overlap on each side of a centred 67 mm base before taper and edge rounds. Check actual bearing width.

Four 6.5 mm corner bores span 90 mm at X ±52.5 and Y ±30 mm. A 14 mm cover overlaps adjacent M3 holes by request. Use those holes with the cover removed. Allow extra screw length for attachment behind the holder.

## Rebuild and verify

The indexed STL comes from the standalone OpenSCAD source. The fit report checks that STL against the reference models. STEP uses the same dimensions and an independent solid representation.

Run `python action_make_all.py` at the repository root to repopulate the record, rebuild the solid and regenerate the views. [Hole centres and checks](geometry.json) use millimetres from the centre of the wall face.

From the repository root, rebuild this design and its views with

```powershell
python -c "import action_make_all as a; a.main(filter='oobb_part_holder_tool_cordless_battery_base_8_width_5_height_90_depth_dewalt_18_volt_xr', run_3mf=False)"
python working_3mf.py --slice
python action_generate_readmes.py
```

## Reference models and fit evidence

[DCD778](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_drill_hammer_18_volt_dewalt_xr_dewalt_dcd778/working.yaml) · DCD778 combi drill. Both width and length of the battery base are illustrative. The model cleared a 6 mm lift and slide. The probe reached Foot surround on both sides.

[DCF787](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf787/working.yaml) · DCF787 Type 1. Measured bare width, estimated shoe length and transition to the grip. The model cleared a 6 mm lift and slide. The probe reached Foot surround on both sides.

[DCF85M](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m/working.yaml) · DCF85M. Measured bare width. Allow for an estimated rear tab reaching 4 mm behind the head. The model cleared a 6 mm lift and slide. The probe reached Foot surround on both sides.

[dcf787.glb](../../config/part_details/oobb_part_holder_tool_cordless_battery_base_8_width_5_height_90_depth_dewalt_18_volt_xr/dcf787.glb) · SHA-256 `e649132666ef2ca091cfc436c372b9c40b1596762ddee85546dd1d65d4f10ea5`

[dcf85m.glb](../../config/part_details/oobb_part_holder_tool_cordless_battery_base_8_width_5_height_90_depth_dewalt_18_volt_xr/dcf85m.glb) · SHA-256 `bf761183cc41f8124f0f6f39cf2568d0bcf65a4b81956fb38e599658282a1d71`

[dcd778.glb](../../config/part_details/oobb_part_holder_tool_cordless_battery_base_8_width_5_height_90_depth_dewalt_18_volt_xr/dcd778.glb) · SHA-256 `ad8ff923203a6b5ec5bcffe3d02597f3f84326802b05fa715f5b1b58875e3e13`

Rebuild both views with `python working_assembly.py` after a SCAD build. The embedded holder is the print source. The reference meshes use the tested GLB transforms.

## Open checks

Bare tools only. Check belt hook clearance, shoulder contact, balance of long tools and retention before use. The models omit working battery rails. No load rating or battery compatibility claim.

Material proposal — PETG trial, untested. The supplied 3MF uses the shared PLA profile. Record measurements and print results in the source definition.
<!-- oobb-presentation:end -->
