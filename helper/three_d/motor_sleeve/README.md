# Motor sleeves and open cradles

![Motor sleeves and open cradles](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/motor_sleeve

Support the motor above a handle slot with optional lips and four through mounts.

Avoid when the handle is too wide to leave a bearing surface on each side.

## Source files relative to the project root

- [`helper/three_d/motor_sleeve/working.py`](working.py)
- [`helper/three_d/motor_sleeve/solid.py`](solid.py)

## Run from the repository root

```sh
python action_helper.py example three_d/motor_sleeve
python action_helper.py test three_d/motor_sleeve
python action_helper.py docs three_d/motor_sleeve
```

## Example input

```yaml
width: 6
height: 6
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
head_diameter_mm: 62
neck_width_mm: 41
neck_clearance_mm: 2
axis_y_mm: -5
lift_room_mm: 10
cover_diameter_mm: 14
root_allowance_mm: 4.35
tip_allowance_mm: 2.15
```

## Expected result

Millimetre sleeve, screw cover clearances and wall grid plan.

## Parameters

- width (integer, grid, required, min 3) Plate columns.
- height (integer, grid, required, min 2) Plate rows.
- open_top (boolean, default False) End the side walls below the motor axis and omit the roof.
- stop_rise_mm (number, mm, default 0, min 0) Vertical rise and horizontal run of the last seat ramp.
- stop_land_mm (number, mm, default 0, min 0) Length of the raised seat after the ramp.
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
- lift_room_mm (number, mm, required, min 1) Separation of the lower and upper arc centres.
- cover_diameter_mm (number, mm, required, min 1) Clear flat diameter on front around each corner bore.
- axis_y_mm (number, mm, required) Motor seat axis above plate centre.
- root_allowance_mm (number, mm, required, min 0) Added radial room at base.
- tip_allowance_mm (number, mm, required, min 0) Added radial room at mouth.

## Selection

```json
{"fields": {"sleeve_style": ["wraparound", "open"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

The lower arc supports the motor. The top arc and straight sides allow a lifted front insertion. The helper checks the complete bore axis against the uncut model, including its rounds. Nearby M3 holes can sit under the corner covers. The example shows the front silhouette before fillets.

The outside spans use the full grid count times the pitch less the edge reduction. The front edge round stops at each corner seat. Local checks cover the exported outline, four outer M6 bores, full-length cylinders, the flat seats, grid clearance, export validity and rejection of oversized covers and undersized grids. CAD requires cadquery-ocp and trimesh. The catalogue build also checks the saved driver model. Test the print, fasteners and tool physically.

Set both stop dimensions to zero for an uninterrupted taper. With a lip, the lower arc rises over a 45 degree ramp and the roof crown stays level to provide lift clearance. The stop land includes the front edge round. For an open cradle, set open_top and place the axis above the top edge. Check the approach over the lips as well as the final seated pose.

## Local dependencies

- [`helper/three_d/motor_sleeve/solid.py`](../../../helper/three_d/motor_sleeve/solid.py)
- [`helper/three_d/holder_grid.py`](../../../helper/three_d/holder_grid.py)
- [`helper/three_d/holder_solid.py`](../../../helper/three_d/holder_solid.py)
