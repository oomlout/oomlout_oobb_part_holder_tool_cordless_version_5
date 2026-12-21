<!-- oobb-presentation:start -->
# DeWalt DCF85M side-on compact impact driver holder · AI notes

Part ID `oobb_part_holder_tool_cordless_side_on_10_width_4_height_84_depth_compact_dewalt_dcf85m`

[Part folder](./) · [Project workflow](../../README_AI.md)

## Inputs

Edit the [source definition](../../config/part_details/oobb_part_holder_tool_cordless_side_on_10_width_4_height_84_depth_compact_dewalt_dcf85m/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/oobb_part_holder_tool_cordless_side_on_10_width_4_height_84_depth_compact_dewalt_dcf85m/working.yaml) · [Generated record](working.yaml)

[Geometry recipe](../../helper/three_d/side_on/reference.md) · [Production SCAD](3dpr.scad) · [Indexed piece](part_1/) · [Print settings and validation](plates.yaml)

## Geometry and constraints

Front-loading side-on holder with two rounded retaining lips and a free handle. Open top.

Millimetres from the rear face centre. X right along the drive axis, Y up, Z out from the wall. Tool rear is the model rear datum. Print wall face down.

The modelled spindle has radius 9 mm. Between the light at 87.3 mm and the release at 93 mm from the motor rear, a 3.75 mm hook spans 88.65 to 92.4 mm. Its seat lies 9.08 mm below the axis. This is a narrow model-based fit with no measured tolerance.

The 5 mm trial relief touched the moving collar during a forward probe. Lower the outer shelf by 10 mm to keep the release collar clear. The rear seat ends 4 mm beyond the motor rear, before the neck at 5 mm.

M6 corners at X ±67.5 and Y ±22.5 mm. All four M6 corner bores span the complete projection. Long corner bores have 14 mm cover seats. Leave off a cover that hides a needed M3 hole.

Rear ramp starts at Z 73.5 beyond the cap bosses, spindle ramp at Z 57. Both rise 6 mm at 45 degrees. The rear cap bosses require the longer projection.

## Rebuild and verify

The indexed STL comes from the standalone OpenSCAD source. The fit report checks that STL against the reference models. STEP uses the same dimensions and an independent solid representation.

Run `python action_make_all.py` at the repository root to repopulate the record, rebuild the solid and regenerate the views. [Hole centres and checks](geometry.json) use millimetres from the centre of the wall face.

From the repository root, rebuild this design and its views with

```powershell
python -c "import action_make_all as a; a.main(filter='oobb_part_holder_tool_cordless_side_on_10_width_4_height_84_depth_compact_dewalt_dcf85m', run_3mf=False)"
python working_3mf.py --slice
python action_generate_readmes.py
```

## Reference models and fit evidence

[OOMP Tools source](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m/working.yaml) · Owner calipers give 63 mm across the motor and 77 mm across the bare shoe. The 100 mm head, spindle dimensions, light, rear shoulder and release geometry are illustrative.

The sweep uses a 9 mm lift and a straight slide, then lowers the tool. The extra contact probe reached Hex drive spindle, Rear housing. Bare tool. No wall hardware, fitted pack, belt clip or load test.

Pulling the model forward 15 mm at its seated height brings the casing into both front lips. The ramps allow lift-out.

[tool.glb](../../config/part_details/oobb_part_holder_tool_cordless_side_on_10_width_4_height_84_depth_compact_dewalt_dcf85m/tool.glb) · SHA-256 `bf761183cc41f8124f0f6f39cf2568d0bcf65a4b81956fb38e599658282a1d71`

Rebuild both views with `python working_assembly.py` after a SCAD build. The embedded holder is the print source. The reference meshes use the tested GLB transforms.

## Open checks

Check the actual tool, including battery and belt clip, before use. Test balance, retention, fasteners and load on a sample. No load rating or mechanical lock. Measure the short fixed spindle and rear overhang. Check for clearance around the moving release collar and nose guard.

Material proposal — PETG trial, untested. The supplied 3MF uses the shared PLA profile. Record measurements and print results in the source definition.
<!-- oobb-presentation:end -->
