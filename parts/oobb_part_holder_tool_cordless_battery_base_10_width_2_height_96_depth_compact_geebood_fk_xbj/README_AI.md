<!-- oobb-presentation:start -->
# GGEEBOOD FK-XBJ compact open router cradle · AI notes

Part ID `oobb_part_holder_tool_cordless_battery_base_10_width_2_height_96_depth_compact_geebood_fk_xbj`

[Part folder](./) · [Project workflow](../../README_AI.md)

## Inputs

Edit the [source definition](../../config/part_details/oobb_part_holder_tool_cordless_battery_base_10_width_2_height_96_depth_compact_geebood_fk_xbj/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/oobb_part_holder_tool_cordless_battery_base_10_width_2_height_96_depth_compact_geebood_fk_xbj/working.yaml) · [Generated record](working.yaml)

[Geometry recipe](../../helper/three_d/battery_base/reference.md) · [Production SCAD](3dpr.scad) · [Indexed piece](part_1/) · [Print settings and validation](plates.yaml)

## Geometry and constraints

Hang the bare FK-XBJ by its battery end with the long side parallel to the wall. The underside of the casing rests on level shelves. Keep the open battery channel, switches, motor and clear sole unloaded.

The underside of the bridge is 125 mm above the sole in the model. Fastener heads project by up to 0.6 mm at 28.5 mm each side of the spindle along the insertion axis. Leave 13 mm wide shallow reliefs centred there on both shelves, with 45 degree transitions.

Four full-depth M6 bores at X ±67.5 and Y ±7.5 mm with 14 mm cover seats. Allow for wall engagement beyond 96 mm. Covers may hide adjacent M3 holes.

## Rebuild and verify

The indexed STL comes from the standalone OpenSCAD source. The fit report checks that STL against the reference models. STEP uses the same dimensions and an independent solid representation.

Run `python action_make_all.py` at the repository root to repopulate the record, rebuild the solid and regenerate the views. [Hole centres and checks](geometry.json) use millimetres from the centre of the wall face.

From the repository root, rebuild this design and its views with

```powershell
python -c "import action_make_all as a; a.main(filter='oobb_part_holder_tool_cordless_battery_base_10_width_2_height_96_depth_compact_geebood_fk_xbj', run_3mf=False)"
python working_3mf.py --slice
python action_generate_readmes.py
```

## Reference models and fit evidence

[OOMP Tools source](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_router_trim_18_volt_dewalt_xr_geebood_fk_xbj/working.yaml) · OOMP Tools records owner measurements of 171 mm overall, 75 mm across the empty shoe, a 75.5 mm padded sleeve and an 88 by 82.5 mm sole. The 108 mm length including the switch pod, fasteners and underside contours are photo estimates. The workshop nameplate reads GGEEBOOD. The catalogue uses geebood.

The sweep uses a 6.5 mm lift and a straight slide, then lowers the tool. The extra contact probe reached Bridge. Bare tool. No wall hardware, fitted pack, belt clip or load test.

Pulling the model forward 10 mm at its seated height brings the casing into both front lips. The ramps allow lift-out.

[tool.glb](../../config/part_details/oobb_part_holder_tool_cordless_battery_base_10_width_2_height_96_depth_compact_geebood_fk_xbj/tool.glb) · SHA-256 `9d0d2af0160ebd8aa6342dca2a581ff97ab00d374867ae34b545163b78a76600`

Rebuild both views with `python working_assembly.py` after a SCAD build. The embedded holder is the print source. The reference meshes use the tested GLB transforms.

## Open checks

Check the actual bridge width, screw projections, switch clearance, wall gap behind the sole and retention at your depth setting. Use the corner mounts so hardware stays clear of the bare shoe. No load rating.

Material proposal — PETG trial, untested. The supplied 3MF uses the shared PLA profile. Record measurements and print results in the source definition.
<!-- oobb-presentation:end -->
