# Side-on tool cradle

![Side-on tool cradle](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/side_on

Hang a drill or driver parallel to the wall on two front-loading seats with retaining lips.

Avoid when tool controls or moving parts occupy a proposed bearing area.

## Source files relative to the project root

- [`helper/three_d/side_on/working.py`](working.py)
- [`helper/three_d/side_on/solid.py`](solid.py)

## Run from the repository root

```sh
python action_helper.py example three_d/side_on
python action_helper.py test three_d/side_on
python action_helper.py docs three_d/side_on
```

## Example input

```yaml
width: 10
height: 4
depth: 84
plate_mm: 6
pitch_mm: 15
edge_reduction_mm: 1
corner_radius_mm: 7
edge_radius_mm: 1.5
m6_radius_mm: 3.25
m3_radius_mm: 1.8
m6_head_radius_mm: 5
m3_head_radius_mm: 3
cover_diameter_mm: 14
roof_mm: 0
left_wall_x_mm: -53
right_wall_x_mm: 53
seat_edge_mm: -46
hook_edge_mm: 38.650000000000006
seat_y_mm: -18.1
hook_y_mm: 1.42
hook_width_mm: 3.75
collar_drop_mm: 10
stop_rise_mm: 6
stop_land_mm: 4.5
hook_land_mm: 21
```

## Expected result

Offset seats, handle opening and verified OOBB bore plan in millimetres.

## Parameters

- width (integer, grid, required, min 3) Plate columns.
- height (integer, grid, required, min 2) Plate rows.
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
- cover_diameter_mm (number, mm, required, min 1) Flat front diameter at the long corner bores.
- roof_mm (number, mm, required, min 0) Set zero for an open top.
- left_wall_x_mm (number, mm, required) Left edge of the pocket.
- right_wall_x_mm (number, mm, required) Right edge of the pocket. Extend past the stock for a projecting chuck.
- seat_edge_mm (number, mm, required) Inside edge of the rear motor seat along X.
- hook_edge_mm (number, mm, required) Inside edge of the right support along X.
- seat_y_mm (number, mm, required) Level of rear motor seat.
- hook_y_mm (number, mm, required) Bearing level under the bit holder or torque collar.
- hook_width_mm (number, mm, default 0, min 0) Width of raised spindle support. Zero for a broad shelf.
- collar_drop_mm (number, mm, default 0, min 0) Lower the adjacent surface to clear the release collar.
- stop_rise_mm (number, mm, required, min 0) Height and run of both retaining ramps.
- stop_land_mm (number, mm, required, min 0) Front flat length on the motor seat.
- hook_land_mm (number, mm, required, min 0) Front flat length on the right seat.

## Selection

```json
{"fields": {"oobb_type": ["holder_tool_cordless"], "style": ["side_on"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Keep the tool horizontal, nose to the right. Both shelves rise into retaining ramps near the mouth. Set the seat elevations from the loaded tool cross sections. With a projecting chuck, the right pocket boundary extends beyond the stock. An open top in that configuration leaves the upper right mounting hole in the back plate only.

Use a raised hook under an exposed fixed spindle and lower the neighbouring shelf beneath the moving collar. The hook width and the collar drop must both accommodate the edge fillets. Measure the tool before printing. The illustrated contacts are estimates.

Checks cover the grip opening, separate seat elevations, paired ramps, corner mounting and the printed mesh. The complete build checks both loaded supports, insertion and lowering, and a straight forward probe against the saved reference. It does not establish strength or physical retention.

## Local dependencies

- [`helper/three_d/side_on/solid.py`](../../../helper/three_d/side_on/solid.py)
- [`helper/three_d/battery_base/solid.py`](../../../helper/three_d/battery_base/solid.py)
- [`helper/three_d/holder_grid.py`](../../../helper/three_d/holder_grid.py)
- [`helper/three_d/holder_solid.py`](../../../helper/three_d/holder_solid.py)
