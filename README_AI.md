# OOBB cordless tool holders · AI guide

[Overview](README.md) · [Part definitions](config/part_details/README.md) · [CAD options](CAD_BUILDING.md) · [Helper gallery](helper/README.md)

This project is largely AI-generated and intended for reuse by AI assistants and their users. Check each design against its actual application and record what remains uncertain.

## Rebuild

Use the project-base Python environment with OOMP, oomp_populate_helper, oomp_helper and oomlout_roboclick on the Python path. The local build used Python 3.12, cadquery-ocp 7.7.2, trimesh 5.1.0, manifold3d 3.5.4, rtree, NumPy, Jinja2 and PyYAML. Install Blender on PATH or set `BLENDER_EXE`. The studio views use the shared OOBB teal material and the exported print mesh.

```powershell
python working_oomp_populate.py
python action_make_all.py
python action_helper.py test --changed
python action_helper.py docs --check
python -m pytest -q tests helper
```

Make All runs population, OOMP materialisation, [holder export](working_holder.py), Blender, helper documentation and paired READMEs. The [sleeve](helper/three_d/motor_sleeve/reference.md) and [inverted cradle](helper/three_d/battery_base/reference.md) share their [OOBB grid](helper/three_d/holder_grid.py) and [Open Cascade exporter](helper/three_d/holder_solid.py). The STEP and STL use the same print clearances. The SCAD and SolidCraft switches are off for this recipe. For a geometry-only rebuild of an already materialised part, run `python working_holder.py`.

## Loose batteries

The [pack definition](config/part_details/oobb_part_holder_tool_cordless_battery_pack_8x2_dewalt_dcb182/working.yaml) selects [the open battery fork](helper/three_d/battery_pack/reference.md). The DCB182 supplies the main view through `primary_reference`. Add a GLB and a keyed record under `tool_references` to check another pack. Keep its OOMP ID, source hash, dimensions, evidence and expected plastic contact surfaces together. The release points toward the wall and the electrical side faces down.

Check the outer shoulder ledges and the lower deck ledges separately. The datum is the modelled shoulder height. A pack-specific `seat_drop_mm` lets the case settle until it touches both ledges. The probe verifies support on both sides and rejects unexpected contacts. All twelve reference packs share an estimated slide profile. Physical checks still need to cover the deck width, release clearance, bearing overlap and balance of the longest pack.

## Sideways battery shoe

The [FK-XBJ definition](config/part_details/oobb_part_holder_tool_cordless_battery_base_10x5_geebood_fk_xbj/working.yaml) reuses the battery base helper with level shelves. The offset slot centres the spindle under the shoe while leaving space for the switches. The two reliefs in each shelf clear the fasteners beneath the casing. Position them from the wall along Z. Check both seats, the sole-to-wall gap, and the lift needed to pass the front lips at the actual depth setting.

For an upright tool with a flat bearing face, use a single `tool_reference`. Set `rotation_deg` in Blender's Z-up frame, then set `origin_x_mm` across the wall and `origin_z_mm` out from the wall. Measure `bearing_height_mm` vertically from the rotated model origin. The fit sweep and the loaded view share this pose. The optional `forward_probe_mm` checks that a straight pull at the seated height would hit both front lips. It cannot predict how easily a real tool might tilt or ride up a ramp.

## Add a tool to the inverted cradle

The [XR definition](config/part_details/oobb_part_holder_tool_cordless_battery_base_8x5_dewalt_18_volt_xr/working.yaml) contains one printable part and several bare-tool references. Add a keyed entry under `tool_references` and save its OOMP Tools GLB beside the definition. Record the OOMP ID, source hash, shoe measurements and evidence, motor rear position, shoe height in the loaded pose and intended contacts. Each key gets its own clearance check and render. The first key alphabetically supplies the main view.

The shelves rise toward the inside walls. The 90 mm version uses a 2° inward slope instead of front stops so the longer bases can overhang the opening. The lifted model must clear the roof throughout the slide. A small downward probe must hit the exterior foot surface on both shelves. The DCF787 and DCF85M widths were measured with calipers. Treat the DCD778 base dimensions as estimates. The modelling source for each entry is `oomp_tool_version_5/parts/<id>/three_d_model/working.glb`.

The grid helper checks every 7.5 mm site against the rounded solid before drilling. It selects M6 on the full grid when possible, then M3 wherever a smaller bore fits. It keeps accessible back holes inside the opening. Each long bore has a `depth_mm` in `geometry.json`. The four corner covers overlap nearby M3 holes by request. The quoted depth is the distance through the printed holder. Allow additional fastener length for the wall or mounting hardware.

## Add a wraparound motor holder

1. Copy the [DCF85M definition](config/part_details/oobb_part_holder_tool_cordless_back_to_wall_6x6_dewalt_dcf85m/working.yaml) to a new folder. Update the taxonomy, grid size token, title and tool references. The folder name is the nonempty taxonomy tokens joined with underscores. Keep `style: back_to_wall` and the same helper for this shape.
2. Set the motor diameter, widest neck or control width and clearance per side. Size the plate in 15 mm units. The seat radius is half the motor diameter plus the allowance at each end. A smaller allowance at the front raises the bearing surface. Each outside span is the grid count times 15 mm less 1 mm. The four outermost sites must be full-depth M6 holes 7 mm from the edges. The front round stops at the 14 mm cover seats. Increase the grid by whole units if more room is needed. Check the wall thickness and the corner mount access. The wall is Z = 0, the centre of the back is the origin and positive Y points up.
3. For an OOMP cordless-body model with the same axes, save the GLB beside the YAML and update its SHA-256, reference dimensions, pose and expected bearing surface names. Without a model, omit `model_file`, `model_sha256` and `loaded_view`. The bare holder still builds. Rebuild and inspect the new part folder and `geometry.json`.

## Motor fit checks

The [reference snapshot](config/part_details/oobb_part_holder_tool_cordless_back_to_wall_6x6_dewalt_dcf85m/tool.glb) comes from [OOMP Tools](https://github.com/oomlout/oomp_tool_version_5/tree/main/parts/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m). The owner measured the rear housing and the bare shoe. The neck, trigger and other housing contours are approximate. The DCF85M definition records the evidence and proposed PETG trial.

The [fit check](holder_fit.py) sweeps each model component through the slide and drop using conservative convex hulls. A separate small downward probe identifies contact on the motor housing. It does not predict balance, friction, strength or creep. The illustrated pose leaves 12.5 mm between the wall and the motor rear datum. Measure how far the fitted pack and clip project behind that datum. Test with the actual fasteners, battery and printed part. The tighter front opening helps locate the tool but provides no positive lock.

## Work on a part

1. Read [AGENTS.md](AGENTS.md) and the matching `config/part_details/<id>/working.yaml`. Taxonomy tokens determine the stable folder name. Keep values, units, uncertainty, evidence and helper choices in that record.
2. Run `python working_oomp_populate.py` from the repository root. Compare the generated `parts_source/<id>/working.yaml` with the source and check any `oobb_details` overrides.
3. Run `python action_make_all.py` with the required OOMP and CAD dependencies installed. Confirm that the selected geometry, drawings and exports exist in `parts/<id>/`. Record the checks actually performed.
4. For a documentation-only refresh run `python action_generate_readmes.py`. It reads existing outputs. New part pages are written for populated definitions or normalized packages. A generated block is delimited by `<!-- oomp:readme:start -->` and `<!-- oomp:readme:end -->`. Keep manual notes outside the block.

## Documentation contract

| File | Reader and content |
| --- | --- |
| `README.md` | A person choosing a part. Show the purpose, main view, practical limits and links to finished resources. |
| `README_AI.md` | An assistant resuming work. Link the source record, explain the build, record evidence and identify open checks. |

Use a relative link to each canonical asset. If a part has `oomp_normalized/`, link to its presentation images and printable files directly. Check the manifest for provenance before using files under `original/`, `original_converted/` or `oomp/`. For other parts, use the available CAD outputs in the part directory. A render alone cannot establish a successful physical build.
