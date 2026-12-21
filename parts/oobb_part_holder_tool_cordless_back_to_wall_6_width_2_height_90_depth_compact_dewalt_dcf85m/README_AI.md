<!-- oobb-presentation:start -->
# DeWalt DCF85M compact open motor cradle · AI notes

Part ID `oobb_part_holder_tool_cordless_back_to_wall_6_width_2_height_90_depth_compact_dewalt_dcf85m`

[Part folder](./) · [Project workflow](../../README_AI.md)

## Inputs

Edit the [source definition](../../config/part_details/oobb_part_holder_tool_cordless_back_to_wall_6_width_2_height_90_depth_compact_dewalt_dcf85m/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/oobb_part_holder_tool_cordless_back_to_wall_6_width_2_height_90_depth_compact_dewalt_dcf85m/working.yaml) · [Generated record](working.yaml)

[Geometry recipe](../../helper/three_d/motor_sleeve/reference.md) · [Production SCAD](3dpr.scad) · [Indexed piece](part_1/) · [Print settings and validation](plates.yaml)

## Geometry and constraints

Compact version of the 90 mm lipped sleeve. Omit the roof and upper sides, keep the motor supports, open handle slot and long corner fasteners.

Millimetres from wall face centre. X across, Y up, Z out toward the bit. Print with Z up.

User requested a front catch. Both lower arcs ramp up 4 mm from Z 78 to 82 with an 8 mm land ending at Z 90. The estimated hammer case narrows beyond Z 73.5. Check actual contact and lift clearance. The lip resists sliding but does not lock.

Four full-depth M6 bores at X ±37.5 and Y ±7.5 mm with 14 mm cover seats. Allow for wall engagement beyond 90 mm. Covers may hide adjacent M3 holes.

## Rebuild and verify

The indexed STL comes from the standalone OpenSCAD source. The fit report checks that STL against the reference models. STEP uses the same dimensions and an independent solid representation.

Run `python action_make_all.py` at the repository root to repopulate the record, rebuild the solid and regenerate the views. [Hole centres and checks](geometry.json) use millimetres from the centre of the wall face.

From the repository root, rebuild this design and its views with

```powershell
python -c "import action_make_all as a; a.main(filter='oobb_part_holder_tool_cordless_back_to_wall_6_width_2_height_90_depth_compact_dewalt_dcf85m', run_3mf=False)"
python working_3mf.py --slice
python action_generate_readmes.py
```

## Reference models and fit evidence

[OOMP Tools source](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m/working.yaml) · OOMP Tools records caliper widths of 63 mm at the motor and 77 mm at the bare base. The body length is nominal. Height, rear tab, motor end and the neck and switch widths from the compact helper are estimates.

The sweep uses a 9 mm lift and a straight slide, then lowers the tool. The extra contact probe reached Badge backing, Cap boss 1 -1, Cap boss 1 1. Bare tool. No wall hardware, fitted pack, belt clip or load test.

Pulling the model forward 12 mm at its seated height brings the casing into both front lips. The ramps allow lift-out.

[tool.glb](../../config/part_details/oobb_part_holder_tool_cordless_back_to_wall_6_width_2_height_90_depth_compact_dewalt_dcf85m/tool.glb) · SHA-256 `bf761183cc41f8124f0f6f39cf2568d0bcf65a4b81956fb38e599658282a1d71`

Rebuild both views with `python working_assembly.py` after a SCAD build. The embedded holder is the print source. The reference meshes use the tested GLB transforms.

## Open checks

The OOMP model omits the battery and clip. Check rear projection of the fitted pack, grip and switch clearance, rail contact and retention with the actual driver. No load rating or printer compensation beyond OOBB bore allowances.

Material proposal — PETG trial, untested. The supplied 3MF uses the shared PLA profile. Record measurements and print results in the source definition.
<!-- oobb-presentation:end -->
