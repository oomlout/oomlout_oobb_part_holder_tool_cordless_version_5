# Battery base sleeve

![Battery base sleeve](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/battery_base

Hang a cordless tool by the flared casing at its battery opening.

Avoid when the handle is as wide as the base or a positive latch is required.

## Source files relative to the project root

- [`helper/three_d/battery_base/working.py`](working.py)
- [`helper/three_d/battery_base/solid.py`](solid.py)

## Run from the repository root

```sh
python action_helper.py example three_d/battery_base
python action_helper.py test three_d/battery_base
python action_helper.py docs three_d/battery_base
```

## Example input

```yaml
width: 8
height: 5
depth: 115
plate_mm: 6
pitch_mm: 15
edge_reduction_mm: 1
corner_radius_mm: 7
edge_radius_mm: 1.5
m6_radius_mm: 3.25
m3_radius_mm: 1.8
m6_head_radius_mm: 5
m3_head_radius_mm: 3
slot_mm: 50
min_shoe_mm: 65
max_shoe_mm: 77
side_clearance_mm: 1.5
cover_diameter_mm: 14
roof_mm: 6
seat_y_mm: -18
seat_rise_mm: 9
stop_rise_mm: 9
stop_land_mm: 6
```

## Expected result

Millimetre plan for open or enclosed supports with level or sloping shelves, optional stops and four through mounts.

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
- slot_mm (number, mm, required, min 1) Free gap between shelves for the grip.
- slot_offset_mm (number, mm, default 0) Shift a level slot right from the centre of the shoe opening.
- min_shoe_mm (number, mm, required, min 1) Narrowest base across the exterior.
- max_shoe_mm (number, mm, required, min 1) Widest base across the exterior.
- side_clearance_mm (number, mm, required, min 0.1) Gap at each side of the widest base.
- cover_diameter_mm (number, mm, required, min 1) Flat screw cover diameter.
- roof_mm (number, mm, required, min 0) Material above the opening. Zero leaves the top open.
- seat_y_mm (number, mm, required) Inner shelf height from grid centre.
- seat_rise_mm (number, mm, required, min 0) Rise across the shelf toward the side wall.
- stop_rise_mm (number, mm, required, min 0) Height and run of the optional front ramp.
- stop_land_mm (number, mm, required, min 0) Flat at the top of each optional stop.
- seat_pitch_deg (number, deg, default 0, min 0, max 15) Forward rise for a short open sleeve.
- relief_centres_mm (array, mm, default []) Increasing distances from the wall to fastener reliefs on both level shelves.
- relief_width_mm (number, mm, default 0, min 0) Width of each flat relief floor before fillets.
- relief_depth_mm (number, mm, default 0, min 0) Depth below the bearing face with equal run on each ramp.

## Selection

```json
{"fields": {"oobb_type": ["holder_tool_cordless"], "style": ["battery_base"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

The front view shows the closed roof, internal shelves and open grip slot before fillets. Check clearance above the raised tool as well as the shelf overlap below the base. The long corner screws must span the entire sleeve plus the engagement required by the mounting hardware. Keep the casing clear of the roof and screw heads during insertion.

Use the continuous pitch for a short holder with overhanging shoes. Set both stop dimensions to zero in this case. Long versions can instead use front stops and zero pitch. The full-depth grid is limited by actual wall and fillet clearance. Covers can hide adjacent M3 holes.

For a flat shoe with an offset neck, shift the slot toward the neck and leave the guide opening centred. Level shelves accept transverse reliefs to clear fastener heads. Specify their centres in increasing order from the wall, the flat width and the depth. The ends ramp at 45 degrees. The front preview hides these grooves behind the stops. Ray tests measure the exported shelf, relief floors and lips on both sides.

The outside spans use the full grid count times the pitch less the edge reduction. The front edge round stops at each corner seat. Local checks cover the exported outline, four outer M6 bores, full-depth mounts, pitch, roof and side walls, invalid dimensions and an alternate-size watertight export. Make All checks front insertion and contact on the saved bare-tool models. CAD and ray tests require cadquery-ocp, trimesh, NumPy and rtree. Check fit and load capacity physically.

A roof thickness of zero opens the pocket through the top. Keep enough guide height above the outer shelf edge. Preserve the distance from the seat to the underside when reducing the height around the router collar. Move absolute shoe datums with the shelf.

## Local dependencies

- [`helper/three_d/battery_base/solid.py`](../../../helper/three_d/battery_base/solid.py)
- [`helper/three_d/holder_grid.py`](../../../helper/three_d/holder_grid.py)
- [`helper/three_d/holder_solid.py`](../../../helper/three_d/holder_solid.py)
