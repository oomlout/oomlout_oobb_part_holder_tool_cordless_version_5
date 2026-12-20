# Back-to-wall motor cradle

![Back-to-wall motor cradle](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/back_to_wall

Size two tapered motor seats and select accessible OOBB mounting sites.

Avoid when the tool has no shoulder wider than its neck or needs a positive latch.

## Source files relative to the project root

- [`helper/three_d/back_to_wall/working.py`](working.py)
- [`helper/three_d/back_to_wall/solid.py`](solid.py)

## Run from the repository root

```sh
python action_helper.py example three_d/back_to_wall
python action_helper.py test three_d/back_to_wall
python action_helper.py docs three_d/back_to_wall
```

## Example input

```yaml
width: 7
height: 5
depth: 75
plate_mm: 6
pitch_mm: 15
edge_reduction_mm: 1
corner_radius_mm: 7
edge_radius_mm: 1.5
m6_radius_mm: 3.25
m3_radius_mm: 1.8
m6_head_radius_mm: 5
m3_head_radius_mm: 3
head_diameter_mm: 60
neck_width_mm: 38
neck_clearance_mm: 2
rail_outer_mm: 38
rail_bottom_mm: -23
rail_top_mm: 2
axis_y_mm: 11
root_allowance_mm: 4
tip_allowance_mm: 2
```

## Expected result

Millimetre geometry plan and through-hole centres for the Open Cascade builder.

## Parameters

- width (integer, grid, required, min 3) Plate columns.
- height (integer, grid, required, min 3) Plate rows.
- depth (number, mm, required, min 1) Overall projection from wall.
- plate_mm (number, mm, required, min 1) Back thickness.
- pitch_mm (number, mm, required, min 1) Full pitch.
- edge_reduction_mm (number, mm, required, min 0) Total reduction per axis.
- corner_radius_mm (number, mm, required, min 0.1) Plan corner radius.
- edge_radius_mm (number, mm, required, min 0.1) Body fillet.
- m6_radius_mm (number, mm, required, min 0.1) Large bore radius.
- m3_radius_mm (number, mm, required, min 0.1) Small bore radius.
- m6_head_radius_mm (number, mm, required, min 0.1) Large screw head clearance.
- m3_head_radius_mm (number, mm, required, min 0.1) Small screw head clearance.
- head_diameter_mm (number, mm, required, min 1) Motor diameter.
- neck_width_mm (number, mm, required, min 1) Widest neck feature.
- neck_clearance_mm (number, mm, required, min 0.1) Additional space per side.
- rail_outer_mm (number, mm, required, min 1) Outer face from centre.
- rail_bottom_mm (number, mm, required) Lower rail face.
- rail_top_mm (number, mm, required) Upper rail face below axis.
- axis_y_mm (number, mm, required) Motor seat axis above plate centre.
- root_allowance_mm (number, mm, required, min 0) Added radial room at base.
- tip_allowance_mm (number, mm, required, min 0) Added radial room at mouth.

## Selection

```json
{"fields": {"oobb_type": ["holder_tool_cordless"], "style": ["back_to_wall"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Use the motor width at the bearing surface, the largest width passing through the slot and clearance per side. The axis and the two rail heights use the centre of the mounting face as the origin. The two radial allowances control the conical cut at the plate and mouth. Check the narrowest cross section and the driver model before printing.

The preview shows the front profile before edge rounds. Local checks cover mirrored hole sites, the four corner mounts, invalid envelopes and an alternate-size solid exported to STEP and STL. The build uses cadquery-ocp and trimesh. Physical load and fit remain unverified.

## Local dependencies

- [`helper/three_d/back_to_wall/solid.py`](../../../helper/three_d/back_to_wall/solid.py)
- [`helper/three_d/holder_grid.py`](../../../helper/three_d/holder_grid.py)
- [`helper/three_d/holder_solid.py`](../../../helper/three_d/holder_solid.py)
