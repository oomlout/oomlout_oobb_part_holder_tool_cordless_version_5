<!-- oobb-presentation:start -->
# DeWalt DCF85M side-on compact impact driver holder

> AI-generated CAD images and instructions. Errors possible.

## Summary

[AI guide](README_AI.md) · [Project overview](../../)

Point the empty bit holder to the right, parallel to the wall. Lift 9 mm, slide in from the front and lower behind both 6 mm lips. Rest the fixed spindle on the narrow hook. Leave the release collar clear. Lift before pulling out.

This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

[![AI-generated view of DeWalt DCF85M side-on compact impact driver holder in use](three_d_model/render_loaded.png)](./)

## Details

[Part folder](./) · [OOBB navigation](../../navigation_oobb/oobb/part/holder/tool/cordless/)

OOMP ID `oobb_part_holder_tool_cordless_side_on_10_width_4_height_84_depth_compact_dewalt_dcf85m`

| Feature | Size or count |
| --- | --- |
| Wall face | 149 × 59 mm |
| OOBB grid | 10 × 4 units |
| Projection | 84 mm |
| Slot | 84.65 mm |
| Mounting holes | 31 M6 and 81 M3 |

10 M6 and 23 M3 bores run the full 84 mm. The rest pass through the 6 mm back only.

M6 corners at X ±67.5 and Y ±22.5 mm. All four M6 corner bores span the complete projection. Long corner bores have 14 mm cover seats. Leave off a cover that hides a needed M3 hole.

The 3.75 mm hook fits a short section of the modelled spindle. Check that the hook fits your driver and the release collar moves freely before loading it.

## Parts

[Complete print](3dpr.stl) · [OpenSCAD](3dpr.scad) · [Indexed piece records](pieces.json)

[<img src="part_1/3dpr.png" alt="DeWalt DCF85M side-on compact impact driver holder" width="240">](part_1/)

Plate 1 · 1 × [DeWalt DCF85M side-on compact impact driver holder](part_1/) · [oom.lt/a/9kpu3c_1](https://oom.lt/a/9kpu3c_1) · [STL](part_1/3dpr.stl) · [OpenSCAD](part_1/3dpr.scad)

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | DeWalt DCF85M side-on compact impact driver holder | 1 | Print one holder with the flat wall face on the bed. |

[Plate details (YAML)](plates.yaml)

[Print STEP](3dpr.step) · [Empty cradle](three_d_model/render.png) · [Front view](three_d_model/render_front.png) · [OOMP label](label_oomp.svg)

<details>
<summary>Full OOMP metadata</summary>

```yaml
axis_y_mm: 10.5
axis_z_mm: 45
bip_39_2_word_array:
- voice
- edge
bip_39_2_word_no_space: voiceedge
bip_39_2_word_space: voice edge
bip_39_2_word_underscore: voice_edge
bip_39_3_word_array:
- voice
- edge
- shiver
bip_39_3_word_no_space: voiceedgeshiver
bip_39_3_word_space: voice edge shiver
bip_39_3_word_underscore: voice_edge_shiver
bip_39_4_word_array:
- voice
- edge
- shiver
- manual
bip_39_4_word_no_space: voiceedgeshivermanual
bip_39_4_word_space: voice edge shiver manual
bip_39_4_word_underscore: voice_edge_shiver_manual
bip_39_full_array:
- voice
- edge
- shiver
- manual
- mountain
- sponsor
- census
- erosion
- under
- vibrant
- switch
- inmate
bip_39_full_no_space: voiceedgeshivermanualmountainsponsorcensuserosionundervibrantswitchinmate
bip_39_full_space: voice edge shiver manual mountain sponsor census erosion under
  vibrant switch inmate
bip_39_full_underscore: voice_edge_shiver_manual_mountain_sponsor_census_erosion_under_vibrant_switch_inmate
blender: &id001
  bevel_mm: 0
  height: 900
  objects:
  - material: teal
    rotation_deg:
    - 90
    - 0
    - 0
    source: 3dpr.stl
  samples: 16
  save_scene: false
  views:
    render:
      eye:
      - 1.25
      - -1.5
      - 1.18
      helper: blender/studio
      margin: 1.13
    render_front:
      eye:
      - 0
      - -1
      - 0
      helper: blender/studio
      margin: 1.12
  width: 1000
collar_drop_mm: 10
corner_radius_mm: 7
cover_diameter_mm: 14
depth: 84
design_basis: &id002
  axes: Millimetres from the rear face centre. X right along the drive axis, Y up,
    Z out from the wall. Tool rear is the model rear datum. Print wall face down.
  brief: Front-loading side-on holder with two rounded retaining lips and a free handle.
    Open top.
  cover_seats: "M6 corners at X \xB167.5 and Y \xB122.5 mm. All four M6 corner bores\
    \ span the complete projection. Long corner bores have 14 mm cover seats. Leave\
    \ off a cover that hides a needed M3 hole."
  hook: The modelled spindle has radius 9 mm. Between the light at 87.3 mm and the
    release at 93 mm from the motor rear, a 3.75 mm hook spans 88.65 to 92.4 mm. Its
    seat lies 9.08 mm below the axis. This is a narrow model-based fit with no measured
    tolerance.
  outline: 149 by 59 by 84 mm. OOBB v5 pitch 15 mm less 1 mm per wall span. R7 corners,
    R1.5 exposed edges, flat back.
  pattern: Complete M6 and M3 through bores on a 7.5 mm grid. Only accessible back
    holes inside the tool opening. Check geometry.json for all centres and depths.
  relief: The 5 mm trial relief touched the moving collar during a forward probe.
    Lower the outer shelf by 10 mm to keep the release collar clear. The rear seat
    ends 4 mm beyond the motor rear, before the neck at 5 mm.
  stops: Rear ramp starts at Z 73.5 beyond the cap bosses, spindle ramp at Z 57. Both
    rise 6 mm at 45 degrees. The rear cap bosses require the longer projection.
  verified_fit: The model cleared a 9 mm lift and slide. A 0.38 mm downward probe
    reached only Hex drive spindle and Rear housing. A 15 mm straight pull at seated
    height intersected both stops. The probe displacement is not free play.
directory: parts/oobb_part_holder_tool_cordless_side_on_10_width_4_height_84_depth_compact_dewalt_dcf85m
edge_radius_mm: 1.5
edge_reduction_mm: 1
filter: side_on
fit: &id003
  contact_probe_mm: 0.38
  excluded_stop_contacts:
  - Quick release collar
  - Knurl band 0
  - Knurl band 1
  - Knurl band 2
  - Knurl band 3
  - Trigger
  - Lower nose guard
  expected_contacts:
  - Hex drive spindle
  - Rear housing
  forward_probe_mm: 15
  insertion_lift_mm: 9
  material: PETG trial, untested
  notes: Check the actual tool, including battery and belt clip, before use. Test
    balance, retention, fasteners and load on a sample. No load rating or mechanical
    lock. Measure the short fixed spindle and rear overhang. Check for clearance around
    the moving release collar and nose guard.
  seat_drop_mm: 0
  tool_rear_x_mm: -50
head_diameter_mm: 63
height: 4
helpers: &id004
  blender: blender/studio
  three_d: three_d/side_on
hook_edge_mm: 38.650000000000006
hook_land_mm: 21
hook_width_mm: 3.75
hook_y_mm: 1.42
id: oobb_part_holder_tool_cordless_side_on_10_width_4_height_84_depth_compact_dewalt_dcf85m
id_no_class: oobb_part_holder_tool_cordless_side_on_10_width_4_height_84_depth_compact_dewalt_dcf85m
id_no_size: oobb_part_holder_tool_cordless_side_on_10_width_4_height_84_depth_compact_dewalt_dcf85m
id_no_type: oobb_part_holder_tool_cordless_side_on_10_width_4_height_84_depth_compact_dewalt_dcf85m
id_oobb: oobb_part_holder_tool_cordless_side_on_10_width_4_height_84_depth_compact_dewalt_dcf85m
kwargs:
  axis_y_mm: 10.5
  axis_z_mm: 45
  blender:
    bevel_mm: 0
    height: 900
    objects:
    - material: teal
      rotation_deg:
      - 90
      - 0
      - 0
      source: 3dpr.stl
    samples: 16
    save_scene: false
    views:
      render:
        eye:
        - 1.25
        - -1.5
        - 1.18
        helper: blender/studio
        margin: 1.13
      render_front:
        eye:
        - 0
        - -1
        - 0
        helper: blender/studio
        margin: 1.12
    width: 1000
  collar_drop_mm: 10
  corner_radius_mm: 7
  cover_diameter_mm: 14
  depth: 84
  design_basis:
    axes: Millimetres from the rear face centre. X right along the drive axis, Y up,
      Z out from the wall. Tool rear is the model rear datum. Print wall face down.
    brief: Front-loading side-on holder with two rounded retaining lips and a free
      handle. Open top.
    cover_seats: "M6 corners at X \xB167.5 and Y \xB122.5 mm. All four M6 corner bores\
      \ span the complete projection. Long corner bores have 14 mm cover seats. Leave\
      \ off a cover that hides a needed M3 hole."
    hook: The modelled spindle has radius 9 mm. Between the light at 87.3 mm and the
      release at 93 mm from the motor rear, a 3.75 mm hook spans 88.65 to 92.4 mm.
      Its seat lies 9.08 mm below the axis. This is a narrow model-based fit with
      no measured tolerance.
    outline: 149 by 59 by 84 mm. OOBB v5 pitch 15 mm less 1 mm per wall span. R7 corners,
      R1.5 exposed edges, flat back.
    pattern: Complete M6 and M3 through bores on a 7.5 mm grid. Only accessible back
      holes inside the tool opening. Check geometry.json for all centres and depths.
    relief: The 5 mm trial relief touched the moving collar during a forward probe.
      Lower the outer shelf by 10 mm to keep the release collar clear. The rear seat
      ends 4 mm beyond the motor rear, before the neck at 5 mm.
    stops: Rear ramp starts at Z 73.5 beyond the cap bosses, spindle ramp at Z 57.
      Both rise 6 mm at 45 degrees. The rear cap bosses require the longer projection.
    verified_fit: The model cleared a 9 mm lift and slide. A 0.38 mm downward probe
      reached only Hex drive spindle and Rear housing. A 15 mm straight pull at seated
      height intersected both stops. The probe displacement is not free play.
  edge_radius_mm: 1.5
  edge_reduction_mm: 1
  filter: side_on
  fit:
    contact_probe_mm: 0.38
    excluded_stop_contacts:
    - Quick release collar
    - Knurl band 0
    - Knurl band 1
    - Knurl band 2
    - Knurl band 3
    - Trigger
    - Lower nose guard
    expected_contacts:
    - Hex drive spindle
    - Rear housing
    forward_probe_mm: 15
    insertion_lift_mm: 9
    material: PETG trial, untested
    notes: Check the actual tool, including battery and belt clip, before use. Test
      balance, retention, fasteners and load on a sample. No load rating or mechanical
      lock. Measure the short fixed spindle and rear overhang. Check for clearance
      around the moving release collar and nose guard.
    seat_drop_mm: 0
    tool_rear_x_mm: -50
  head_diameter_mm: 63
  height: 4
  helpers:
    blender: blender/studio
    three_d: three_d/side_on
  hook_edge_mm: 38.650000000000006
  hook_land_mm: 21
  hook_width_mm: 3.75
  hook_y_mm: 1.42
  left_wall_x_mm: -53
  loaded_view:
    eye:
    - 1.18
    - -2.1
    - 0.78
    helper: blender/studio
    margin: 1.1
  m3_head_radius_mm: 3
  m3_radius_mm: 1.8
  m6_head_radius_mm: 5
  m6_radius_mm: 3.25
  modes:
  - 3dpr
  navigation: true
  oobb_name: holder_tool_cordless
  oomp_mode: project
  oomp_run: true
  overwrite: true
  pitch_mm: 15
  plate_mm: 6
  printed_pieces:
  - index: 1
    name: DeWalt DCF85M side-on compact impact driver holder
    plate: 1
    quantity: 1
    role: holder
    slot: 2
    source: 3dpr
  printed_role: holder
  render_blender: true
  resolution: 108
  right_wall_x_mm: 53
  roof_mm: 0
  seat_edge_mm: -46
  seat_y_mm: -18.1
  stop_land_mm: 4.5
  stop_rise_mm: 6
  style: side_on
  taxonomy_1: oobb
  taxonomy_10: compact
  taxonomy_14: dewalt
  taxonomy_15: dcf85m
  taxonomy_2: part
  taxonomy_3: holder
  taxonomy_4: tool
  taxonomy_5: cordless
  taxonomy_6: side_on
  taxonomy_7: 10_width
  taxonomy_8: 4_height
  taxonomy_9: 84_depth
  title: DeWalt DCF85M side-on compact impact driver holder
  tool_reference:
    bare_shoe_width_mm: 77
    evidence: Owner calipers give 63 mm across the motor and 77 mm across the bare
      shoe. The 100 mm head, spindle dimensions, light, rear shoulder and release
      geometry are illustrative.
    head_length_mm: 100
    height_mm: 200
    id: tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m
    measurement_tolerance_mm: null
    model_file: tool.glb
    model_sha256: bf761183cc41f8124f0f6f39cf2568d0bcf65a4b81956fb38e599658282a1d71
    model_source: parts/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m/three_d_model/working.glb
    source: https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m/working.yaml
  typ: all
  variant: Point the empty bit holder to the right, parallel to the wall. Lift 9 mm,
    slide in from the front and lower behind both 6 mm lips. Rest the fixed spindle
    on the narrow hook. Leave the release collar clear. Lift before pulling out.
  width: 10
left_wall_x_mm: -53
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/oobb_part_holder_tool_cordless_side_on_10_width_4_height_84_depth_compact_dewalt_dcf85m
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/oobb_part_holder_tool_cordless_side_on_10_width_4_height_84_depth_compact_dewalt_dcf85m
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/oobb_part_holder_tool_cordless_side_on_10_width_4_height_84_depth_compact_dewalt_dcf85m
loaded_view: &id005
  eye:
  - 1.18
  - -2.1
  - 0.78
  helper: blender/studio
  margin: 1.1
m3_head_radius_mm: 3
m3_radius_mm: 1.8
m6_head_radius_mm: 5
m6_radius_mm: 3.25
md5: f568cb18c3b909a4c95265ecde6f70ba
md5_10: f568cb18c3
md5_10_upper: F568CB18C3
md5_5: f568c
md5_5_upper: F568C
md5_6: f568cb
md5_6_alpha: 9kpu3c
md5_6_alpha_legacy: 9kpu3
md5_6_alpha_upper: 9KPU3C
md5_6_upper: F568CB
name: Oobb Part Holder Tool Cordless Side On 10 Width 4 Height 84 Depth Compact Dewalt
  Dcf85M
name_no_class: Oobb Part Holder Tool Cordless Side On 10 Width 4 Height 84 Depth Compact
  Dewalt Dcf85M
name_no_size: Oobb Part Holder Tool Cordless Side On 10 Width 4 Height 84 Depth Compact
  Dewalt Dcf85M
name_no_type: Oobb Part Holder Tool Cordless Side On 10 Width 4 Height 84 Depth Compact
  Dewalt Dcf85M
name_proper: Oobb Part Holder Tool Cordless Side On 10 Width 4 Height 84 Depth Compact
  Dewalt Dcf85M
name_space: oobb part holder tool cordless side on 10 width 4 height 84 depth compact
  dewalt dcf85m
name_upper: OOBB PART HOLDER TOOL CORDLESS SIDE ON 10 WIDTH 4 HEIGHT 84 DEPTH COMPACT
  DEWALT DCF85M
oobb_details:
  axis_y_mm: 10.5
  axis_z_mm: 45
  blender: *id001
  collar_drop_mm: 10
  corner_radius_mm: 7
  cover_diameter_mm: 14
  depth: 84
  design_basis: *id002
  edge_radius_mm: 1.5
  edge_reduction_mm: 1
  fit: *id003
  head_diameter_mm: 63
  height: 4
  helpers: *id004
  hook_edge_mm: 38.650000000000006
  hook_land_mm: 21
  hook_width_mm: 3.75
  hook_y_mm: 1.42
  left_wall_x_mm: -53
  loaded_view: *id005
  m3_head_radius_mm: 3
  m3_radius_mm: 1.8
  m6_head_radius_mm: 5
  m6_radius_mm: 3.25
  oobb_name: holder_tool_cordless
  oobb_type: holder_tool_cordless
  pitch_mm: 15
  plate_mm: 6
  printed_pieces: &id006
  - index: 1
    name: DeWalt DCF85M side-on compact impact driver holder
    plate: 1
    quantity: 1
    role: holder
    slot: 2
    source: 3dpr
  printed_role: holder
  right_wall_x_mm: 53
  roof_mm: 0
  run_scad: true
  run_solidcraft: false
  seat_edge_mm: -46
  seat_y_mm: -18.1
  stop_land_mm: 4.5
  stop_rise_mm: 6
  style: side_on
  taxonomy_1: oobb
  taxonomy_10: compact
  taxonomy_14: dewalt
  taxonomy_15: dcf85m
  taxonomy_2: part
  taxonomy_3: holder
  taxonomy_4: tool
  taxonomy_5: cordless
  taxonomy_6: side_on
  taxonomy_7: 10_width
  taxonomy_8: 4_height
  taxonomy_9: 84_depth
  title: DeWalt DCF85M side-on compact impact driver holder
  tool_reference: &id007
    bare_shoe_width_mm: 77
    evidence: Owner calipers give 63 mm across the motor and 77 mm across the bare
      shoe. The 100 mm head, spindle dimensions, light, rear shoulder and release
      geometry are illustrative.
    head_length_mm: 100
    height_mm: 200
    id: tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m
    measurement_tolerance_mm: null
    model_file: tool.glb
    model_sha256: bf761183cc41f8124f0f6f39cf2568d0bcf65a4b81956fb38e599658282a1d71
    model_source: parts/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m/three_d_model/working.glb
    source: https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m/working.yaml
  variant: Point the empty bit holder to the right, parallel to the wall. Lift 9 mm,
    slide in from the front and lower behind both 6 mm lips. Rest the fixed spindle
    on the narrow hook. Leave the release collar clear. Lift before pulling out.
  width: 10
oobb_name: holder_tool_cordless
oobb_type: holder_tool_cordless
oomp_key: oomp_oobb_part_holder_tool_cordless_side_on_10_width_4_height_84_depth_compact_dewalt_dcf85m
pitch_mm: 15
plate_mm: 6
printed_pieces: *id006
printed_role: holder
project_name: oomlout_oobb_part_holder_tool_cordless_version_5
render_blender: true
right_wall_x_mm: 53
roof_mm: 0
run_scad: true
run_solidcraft: false
seat_edge_mm: -46
seat_y_mm: -18.1
stop_land_mm: 4.5
stop_rise_mm: 6
style: side_on
taxonomy_1: oobb
taxonomy_10: compact
taxonomy_10_capital: Compact
taxonomy_10_first_letter: c
taxonomy_10_first_letter_upper: C
taxonomy_10_length_1: c
taxonomy_10_length_2: co
taxonomy_10_length_3: com
taxonomy_10_length_4: comp
taxonomy_10_length_5: compa
taxonomy_10_upper: COMPACT
taxonomy_10_upper_length_1: C
taxonomy_10_upper_length_2: CO
taxonomy_10_upper_length_3: COM
taxonomy_10_upper_length_4: COMP
taxonomy_10_upper_length_5: COMPA
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: dewalt
taxonomy_14_capital: Dewalt
taxonomy_14_first_letter: d
taxonomy_14_first_letter_upper: D
taxonomy_14_length_1: d
taxonomy_14_length_2: de
taxonomy_14_length_3: dew
taxonomy_14_length_4: dewa
taxonomy_14_length_5: dewal
taxonomy_14_upper: DEWALT
taxonomy_14_upper_length_1: D
taxonomy_14_upper_length_2: DE
taxonomy_14_upper_length_3: DEW
taxonomy_14_upper_length_4: DEWA
taxonomy_14_upper_length_5: DEWAL
taxonomy_15: dcf85m
taxonomy_15_capital: Dcf85M
taxonomy_15_first_letter: d
taxonomy_15_first_letter_upper: D
taxonomy_15_length_1: d
taxonomy_15_length_2: dc
taxonomy_15_length_3: dcf
taxonomy_15_length_4: dcf8
taxonomy_15_length_5: dcf85
taxonomy_15_upper: DCF85M
taxonomy_15_upper_length_1: D
taxonomy_15_upper_length_2: DC
taxonomy_15_upper_length_3: DCF
taxonomy_15_upper_length_4: DCF8
taxonomy_15_upper_length_5: DCF85
taxonomy_1_capital: Oobb
taxonomy_1_first_letter: o
taxonomy_1_first_letter_upper: O
taxonomy_1_length_1: o
taxonomy_1_length_2: oo
taxonomy_1_length_3: oob
taxonomy_1_length_4: oobb
taxonomy_1_length_5: oobb
taxonomy_1_upper: OOBB
taxonomy_1_upper_length_1: O
taxonomy_1_upper_length_2: OO
taxonomy_1_upper_length_3: OOB
taxonomy_1_upper_length_4: OOBB
taxonomy_1_upper_length_5: OOBB
taxonomy_2: part
taxonomy_2_capital: Part
taxonomy_2_first_letter: p
taxonomy_2_first_letter_upper: P
taxonomy_2_length_1: p
taxonomy_2_length_2: pa
taxonomy_2_length_3: par
taxonomy_2_length_4: part
taxonomy_2_length_5: part
taxonomy_2_upper: PART
taxonomy_2_upper_length_1: P
taxonomy_2_upper_length_2: PA
taxonomy_2_upper_length_3: PAR
taxonomy_2_upper_length_4: PART
taxonomy_2_upper_length_5: PART
taxonomy_3: holder
taxonomy_3_capital: Holder
taxonomy_3_first_letter: h
taxonomy_3_first_letter_upper: H
taxonomy_3_length_1: h
taxonomy_3_length_2: ho
taxonomy_3_length_3: hol
taxonomy_3_length_4: hold
taxonomy_3_length_5: holde
taxonomy_3_upper: HOLDER
taxonomy_3_upper_length_1: H
taxonomy_3_upper_length_2: HO
taxonomy_3_upper_length_3: HOL
taxonomy_3_upper_length_4: HOLD
taxonomy_3_upper_length_5: HOLDE
taxonomy_4: tool
taxonomy_4_capital: Tool
taxonomy_4_first_letter: t
taxonomy_4_first_letter_upper: T
taxonomy_4_length_1: t
taxonomy_4_length_2: to
taxonomy_4_length_3: too
taxonomy_4_length_4: tool
taxonomy_4_length_5: tool
taxonomy_4_upper: TOOL
taxonomy_4_upper_length_1: T
taxonomy_4_upper_length_2: TO
taxonomy_4_upper_length_3: TOO
taxonomy_4_upper_length_4: TOOL
taxonomy_4_upper_length_5: TOOL
taxonomy_5: cordless
taxonomy_5_capital: Cordless
taxonomy_5_first_letter: c
taxonomy_5_first_letter_upper: C
taxonomy_5_length_1: c
taxonomy_5_length_2: co
taxonomy_5_length_3: cor
taxonomy_5_length_4: cord
taxonomy_5_length_5: cordl
taxonomy_5_upper: CORDLESS
taxonomy_5_upper_length_1: C
taxonomy_5_upper_length_2: CO
taxonomy_5_upper_length_3: COR
taxonomy_5_upper_length_4: CORD
taxonomy_5_upper_length_5: CORDL
taxonomy_6: side_on
taxonomy_6_capital: Side On
taxonomy_6_first_letter: s
taxonomy_6_first_letter_upper: S
taxonomy_6_length_1: s
taxonomy_6_length_2: si
taxonomy_6_length_3: sid
taxonomy_6_length_4: side
taxonomy_6_length_5: side_
taxonomy_6_upper: SIDE_ON
taxonomy_6_upper_length_1: S
taxonomy_6_upper_length_2: SI
taxonomy_6_upper_length_3: SID
taxonomy_6_upper_length_4: SIDE
taxonomy_6_upper_length_5: SIDE_
taxonomy_7: 10_width
taxonomy_7_capital: 10 Width
taxonomy_7_first_letter: '1'
taxonomy_7_first_letter_upper: '1'
taxonomy_7_length_1: '1'
taxonomy_7_length_2: '10'
taxonomy_7_length_3: '10_'
taxonomy_7_length_4: 10_w
taxonomy_7_length_5: 10_wi
taxonomy_7_upper: 10_WIDTH
taxonomy_7_upper_length_1: '1'
taxonomy_7_upper_length_2: '10'
taxonomy_7_upper_length_3: '10_'
taxonomy_7_upper_length_4: 10_W
taxonomy_7_upper_length_5: 10_WI
taxonomy_8: 4_height
taxonomy_8_capital: 4 Height
taxonomy_8_first_letter: '4'
taxonomy_8_first_letter_upper: '4'
taxonomy_8_length_1: '4'
taxonomy_8_length_2: '4_'
taxonomy_8_length_3: 4_h
taxonomy_8_length_4: 4_he
taxonomy_8_length_5: 4_hei
taxonomy_8_upper: 4_HEIGHT
taxonomy_8_upper_length_1: '4'
taxonomy_8_upper_length_2: '4_'
taxonomy_8_upper_length_3: 4_H
taxonomy_8_upper_length_4: 4_HE
taxonomy_8_upper_length_5: 4_HEI
taxonomy_9: 84_depth
taxonomy_9_capital: 84 Depth
taxonomy_9_first_letter: '8'
taxonomy_9_first_letter_upper: '8'
taxonomy_9_length_1: '8'
taxonomy_9_length_2: '84'
taxonomy_9_length_3: '84_'
taxonomy_9_length_4: 84_d
taxonomy_9_length_5: 84_de
taxonomy_9_upper: 84_DEPTH
taxonomy_9_upper_length_1: '8'
taxonomy_9_upper_length_2: '84'
taxonomy_9_upper_length_3: '84_'
taxonomy_9_upper_length_4: 84_D
taxonomy_9_upper_length_5: 84_DE
title: DeWalt DCF85M side-on compact impact driver holder
tool_reference: *id007
url_chat: ''
variant: Point the empty bit holder to the right, parallel to the wall. Lift 9 mm,
  slide in from the front and lower behind both 6 mm lips. Rest the fixed spindle
  on the narrow hook. Leave the release collar clear. Lift before pulling out.
width: 10
```

</details>

## Assembly

1. Print one holder with the flat back on the bed.
2. Mount through the four outer M6 corners. Check the bore depths above before choosing screws.
3. Follow the loading direction in [Summary](#summary).
4. Verify fit, balance and retention with your equipment. Physical load capacity is untested.

[Together with the tool](assembly.scad) · [Exploded view](exploded.scad)

Open either standalone file in OpenSCAD. Move `separation` from 0 to 100 to see how the tool comes out. Use `3dpr.scad` for printing.
<!-- oobb-presentation:end -->
