<!-- oobb-presentation:start -->
# DeWalt DCD778 side-on compact combi drill holder · AI notes

Part ID `oobb_part_holder_tool_cordless_side_on_10_width_3_height_75_depth_compact_dewalt_dcd778`

[Part folder](./) · [Project workflow](../../README_AI.md)

## Inputs

Edit the [source definition](../../config/part_details/oobb_part_holder_tool_cordless_side_on_10_width_3_height_75_depth_compact_dewalt_dcd778/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/oobb_part_holder_tool_cordless_side_on_10_width_3_height_75_depth_compact_dewalt_dcd778/working.yaml) · [Generated record](working.yaml)

[Geometry recipe](../../helper/three_d/side_on/reference.md) · [Production SCAD](3dpr.scad) · [Indexed piece](part_1/) · [Print settings and validation](plates.yaml)

## Geometry and constraints

Front-loading side-on holder with two rounded retaining lips and a free handle. Open top.

Millimetres from the rear face centre. X right along the drive axis, Y up, Z out from the wall. Tool rear is the model rear datum. Print wall face down.

M6 corners at X ±67.5 and Y ±15 mm. The upper right corner mounts through the 6 mm back only so the chuck can pass. Use a short fastener there. The other three use full-length bores. Long corner bores have 14 mm cover seats. Leave off a cover that hides a needed M3 hole.

Both ramps rise 6 mm from Z 56.5 to 62.5. Leave the last 12.5 mm raised.

## Rebuild and verify

The indexed STL comes from the standalone OpenSCAD source. The fit report checks that STL against the reference models. STEP uses the same dimensions and an independent solid representation.

Run `python action_make_all.py` at the repository root to repopulate the record, rebuild the solid and regenerate the views. [Hole centres and checks](geometry.json) use millimetres from the centre of the wall face.

From the repository root, rebuild this design and its views with

```powershell
python -c "import action_make_all as a; a.main(filter='oobb_part_holder_tool_cordless_side_on_10_width_3_height_75_depth_compact_dewalt_dcd778', run_3mf=False)"
python working_3mf.py --slice
python action_generate_readmes.py
```

## Reference models and fit evidence

[OOMP Tools source](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_drill_hammer_18_volt_dewalt_xr_dewalt_dcd778/working.yaml) · OOMP Tools DCD778 Type 2. Owner measured 197 mm along the drive axis with open chuck, 56.5 mm across motor, 66.5 mm across empty base. The grip, case, joint, torque collar and switch positions are illustrative. This is a newer snapshot than the XR shoe trial.

The sweep uses a 9 mm lift and a straight slide, then lowers the tool. The extra contact probe reached Rear cap, Torque collar. Bare tool. No wall hardware, fitted pack, belt clip or load test.

Pulling the model forward 15 mm at its seated height brings the casing into both front lips. The ramps allow lift-out.

[tool.glb](../../config/part_details/oobb_part_holder_tool_cordless_side_on_10_width_3_height_75_depth_compact_dewalt_dcd778/tool.glb) · SHA-256 `22980be4156d7b0791145da4fbf5637d184150c472d767b8bbcf87531fc1cac3`

Rebuild both views with `python working_assembly.py` after a SCAD build. The embedded holder is the print source. The reference meshes use the tested GLB transforms.

## Open checks

Check the actual tool, including battery and belt clip, before use. Test balance, retention, fasteners and load on a sample. No load rating or mechanical lock. Confirm the collar setting stays unchanged and check rear cap bearing. The illustrated case and torque collar outlines are estimates.

Material proposal — PETG trial, untested. The supplied 3MF uses the shared PLA profile. Record measurements and print results in the source definition.
<!-- oobb-presentation:end -->
