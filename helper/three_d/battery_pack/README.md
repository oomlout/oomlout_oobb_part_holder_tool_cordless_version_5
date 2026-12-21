# Contacts-down battery holder

![Contacts-down battery holder](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/battery_pack

Carry a loose slide battery on the plastic shoulders with its connector clear.

Avoid when a lock or a charging interface is needed.

## Source files relative to the project root

- [`helper/three_d/battery_pack/working.py`](working.py)
- [`helper/three_d/battery_pack/solid.py`](solid.py)

## Run from the repository root

```sh
python action_helper.py example three_d/battery_pack
python action_helper.py test three_d/battery_pack
python action_helper.py docs three_d/battery_pack
```

## Example input

```yaml
width: 8
height: 2
depth: 90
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
slot_mm: 54.4
release_gap_mm: 59
release_end_mm: 50
transition_mm: 5
guide_width_mm: 88
seat_y_mm: 4
deck_width_mm: 64
deck_drop_mm: 2
```

## Expected result

Open two-level fork, short side guides and an OOBB grid with four long corner mounts.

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
- cover_diameter_mm (number, mm, required, min 1) Diameter of the four corner lands.
- slot_mm (number, mm, required, min 1) Open span between ledges for the slide.
- release_gap_mm (number, mm, required, min 1) Wider opening around the release end.
- release_end_mm (number, mm, required, min 1) Distance from wall to start of taper.
- transition_mm (number, mm, required, min 1) Run of taper down to the slide opening.
- guide_width_mm (number, mm, required, min 1) Inside spacing between the outer guides.
- seat_y_mm (number, mm, required) Height of the upper ledge from the grid centre.
- deck_width_mm (number, mm, required, min 1) Distance between the feet of the two shoulder ramps.
- deck_drop_mm (number, mm, required, min 0.1) Step under the outer shoulders with a 45 degree approach.

## Selection

```json
{"fields": {"oobb_type": ["holder_tool_cordless"], "style": ["battery_pack"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Set the guide spacing from the widest case. Position the outer ledge under the shoulder, and the lower ledge under the plastic alongside the slide. The slot must clear the flange while keeping enough plastic on each ledge. The release end points toward the wall and needs a wider opening. The transition to the narrow slot prints with the wall face down.

The preview shows the front section and back mounting pattern. Tests check both ledge levels, the open path for the connector, the rear relief, all four corner mounts, rejected profiles and a watertight export. Make All checks each saved pack model against the rounded holder through insertion and seating. The common slide is approximate. Check stability, overhead clearance and actual bearing surfaces before use.

## Local dependencies

- [`helper/three_d/battery_pack/solid.py`](../../../helper/three_d/battery_pack/solid.py)
- [`helper/three_d/holder_grid.py`](../../../helper/three_d/holder_grid.py)
- [`helper/three_d/holder_solid.py`](../../../helper/three_d/holder_solid.py)
