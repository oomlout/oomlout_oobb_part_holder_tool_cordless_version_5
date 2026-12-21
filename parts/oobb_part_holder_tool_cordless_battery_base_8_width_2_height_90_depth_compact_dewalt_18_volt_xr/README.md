<!-- oobb-presentation:start -->
# DeWalt 18 V XR compact open base holder

> AI-generated CAD images and instructions. Errors possible.

## Summary

[AI guide](README_AI.md) · [Project overview](../../)

Remove the battery and turn the tool upside down with the bit facing out. Slide the base in from the front and lower it onto the sloping shelves. The longer bases extend past the mouth. Lift slightly to remove.

This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

[![AI-generated view of DeWalt 18 V XR compact open base holder in use](three_d_model/render_loaded.png)](./)

## Details

[Part folder](./) · [OOBB navigation](../../navigation_oobb/oobb/part/holder/tool/cordless/)

OOMP ID `oobb_part_holder_tool_cordless_battery_base_8_width_2_height_90_depth_compact_dewalt_18_volt_xr`

| Feature | Size or count |
| --- | --- |
| Wall face | 119 × 29 mm |
| OOBB grid | 8 × 2 units |
| Projection | 90 mm |
| Slot | 50 mm |
| Mounting holes | 12 M6 and 25 M3 |

6 M6 and 12 M3 bores run the full 90 mm. The rest pass through the 6 mm back only. A 14 mm corner cover hides nearby M3 holes. Leave that cover off when using those holes.

The 80 mm guide spacing is for bases measuring 67–77 mm across. The shape where the grip meets the base also matters. The following fits are digital trials.

[DCD778](three_d_model/render_loaded.png) · [DCF787](three_d_model/render_loaded_dcf787.png) · [DCF85M](three_d_model/render_loaded_dcf85m.png)

## Parts

[Complete print](3dpr.stl) · [OpenSCAD](3dpr.scad) · [Indexed piece records](pieces.json)

[<img src="part_1/3dpr.png" alt="DeWalt 18 V XR compact open base holder" width="240">](part_1/)

Plate 1 · 1 × [DeWalt 18 V XR compact open base holder](part_1/) · [oom.lt/a/6lsm5i_1](https://oom.lt/a/6lsm5i_1) · [STL](part_1/3dpr.stl) · [OpenSCAD](part_1/3dpr.scad)

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | DeWalt 18 V XR compact open base holder | 1 | Print one holder with the flat wall face on the bed. |

[Plate details (YAML)](plates.yaml)

[Print STEP](3dpr.step) · [Empty cradle](three_d_model/render.png) · [Front view](three_d_model/render_front.png) · [OOMP label](label_oomp.svg)

<details>
<summary>Full OOMP metadata</summary>

```yaml
bip_39_2_word_array:
- power
- extend
bip_39_2_word_no_space: powerextend
bip_39_2_word_space: power extend
bip_39_2_word_underscore: power_extend
bip_39_3_word_array:
- power
- extend
- garage
bip_39_3_word_no_space: powerextendgarage
bip_39_3_word_space: power extend garage
bip_39_3_word_underscore: power_extend_garage
bip_39_4_word_array:
- power
- extend
- garage
- process
bip_39_4_word_no_space: powerextendgarageprocess
bip_39_4_word_space: power extend garage process
bip_39_4_word_underscore: power_extend_garage_process
bip_39_full_array:
- power
- extend
- garage
- process
- real
- tower
- rural
- man
- elite
- congress
- describe
- remember
bip_39_full_no_space: powerextendgarageprocessrealtowerruralmanelitecongressdescriberemember
bip_39_full_space: power extend garage process real tower rural man elite congress
    describe remember
bip_39_full_underscore: power_extend_garage_process_real_tower_rural_man_elite_congress_describe_remember
blender: &id001
    bevel_mm: 0
    height: 900
    objects:
    -   material: teal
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
            - 1
            - -1.5
            - 1.1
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
corner_radius_mm: 7
cover_diameter_mm: 14
depth: 90
design_basis: &id002
    axes: X across the wall, Y up and Z out. Compared with the full sleeve, raise
        both the seat and model datums 13 mm relative to the new centre.
    brief: User requested one holder for a variety of cordless DeWalt tools, supporting
        the exterior of the inverted battery base with the battery slot free.
    cover_seats: "Four full-depth M6 bores at X \xB152.5 and Y \xB17.5 mm with 14\
        \ mm cover seats. Allow for wall engagement beyond 90 mm. Covers may hide\
        \ adjacent M3 holes."
    evidence: OOMP Tools parameters.width_mm and shoe_length_mm plus bounds of the
        supplied three_d_model/working.glb meshes. Shoe widths from owner calipers
        for both impacts. DCD778 proportions and all shoe contours are illustrative.
    measurement_tolerance_mm: null
    outline: OOBB v5 8 by 2, 119 by 29 mm. Open top. R7 corners, R1.5 exposed edges
        and flat wall face. Print with Z up.
    pattern: OOBB v5 variables.json osp, osp_minus and hole_radius_m6_3dpr / hole_radius_m3_3dpr.
        Use every complete axial bore on the 7.5 mm lattice, preferring M6 on the
        15 mm grid. Check against all cavity and rim faces. Retain accessible back
        holes.
    revision: Compact version with both shelves retained and a clear top. Do not fit
        a battery to the inverted tool.
    shoulders: The 50 mm opening clears the modelled grips up to 42 mm and the 48
        mm DCF787 upper shoe insert. It leaves 8.5 mm of nominal overlap on each side
        of a centred 67 mm base before taper and edge rounds. Check actual bearing
        width.
    sleeve: The 80 mm guide gap and 50 mm throat retain the original 2 degree forward
        rise and 9 mm transverse rise. The long shoes overhang the 90 mm support,
        so a fixed stop would interfere. No positive catch.
    verified_layout: The 90 mm projection has 6 M6 and 12 M3 full-length bores, plus
        6 M6 and 13 M3 through the 6 mm back only.
directory: parts/oobb_part_holder_tool_cordless_battery_base_8_width_2_height_90_depth_compact_dewalt_18_volt_xr
edge_radius_mm: 1.5
edge_reduction_mm: 1
filter: side_on
fit: &id003
    contact_probe_mm: 0.4
    insertion_lift_mm: 6
    material: PETG trial, untested
    model_basis: GLB negative X is upright height and negative Z points to the bit.
        Roll 180 degrees about the bit axis. Tool rear is the Z coordinate of the
        motor rear datum. Shoe datum heights refer to level shelves. Pitch each model
        with the seat about its back edge.
    notes: Bare tools only. Check belt hook clearance, shoulder contact, balance of
        long tools and retention before use. The models omit working battery rails.
        No load rating or battery compatibility claim.
height: 2
helpers: &id004
    blender: blender/studio
    three_d: three_d/battery_base
id: oobb_part_holder_tool_cordless_battery_base_8_width_2_height_90_depth_compact_dewalt_18_volt_xr
id_no_class: oobb_part_holder_tool_cordless_battery_base_8_width_2_height_90_depth_compact_dewalt_18_volt_xr
id_no_size: oobb_part_holder_tool_cordless_battery_base_8_width_2_height_90_depth_compact_dewalt_18_volt_xr
id_no_type: oobb_part_holder_tool_cordless_battery_base_8_width_2_height_90_depth_compact_dewalt_18_volt_xr
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/oobb_part_holder_tool_cordless_battery_base_8_width_2_height_90_depth_compact_dewalt_18_volt_xr
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/oobb_part_holder_tool_cordless_battery_base_8_width_2_height_90_depth_compact_dewalt_18_volt_xr
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/oobb_part_holder_tool_cordless_battery_base_8_width_2_height_90_depth_compact_dewalt_18_volt_xr
loaded_view: &id005
    eye:
    - 1.3
    - -1.05
    - 0.62
    helper: blender/studio
    margin: 1.12
m3_head_radius_mm: 3
m3_radius_mm: 1.8
m6_head_radius_mm: 5
m6_radius_mm: 3.25
max_shoe_mm: 77
md5: a94a1d7dd5cb2fcc6f64364805e0ee5a
md5_10: a94a1d7dd5
md5_10_upper: A94A1D7DD5
md5_5: a94a1
md5_5_upper: A94A1
md5_6: a94a1d
md5_6_alpha: 6lsm5i
md5_6_alpha_legacy: 6lsm5
md5_6_alpha_upper: 6LSM5I
md5_6_upper: A94A1D
min_shoe_mm: 67
name: Oobb Part Holder Tool Cordless Battery Base 8 Width 2 Height 90 Depth Compact
    Dewalt 18 Volt Xr
name_no_class: Oobb Part Holder Tool Cordless Battery Base 8 Width 2 Height 90 Depth
    Compact Dewalt 18 Volt Xr
name_no_size: Oobb Part Holder Tool Cordless Battery Base 8 Width 2 Height 90 Depth
    Compact Dewalt 18 Volt Xr
name_no_type: Oobb Part Holder Tool Cordless Battery Base 8 Width 2 Height 90 Depth
    Compact Dewalt 18 Volt Xr
name_proper: Oobb Part Holder Tool Cordless Battery Base 8 Width 2 Height 90 Depth
    Compact Dewalt 18 Volt Xr
name_space: oobb part holder tool cordless battery base 8 width 2 height 90 depth
    compact dewalt 18 volt xr
name_upper: OOBB PART HOLDER TOOL CORDLESS BATTERY BASE 8 WIDTH 2 HEIGHT 90 DEPTH
    COMPACT DEWALT 18 VOLT XR
oobb_details:
    blender: *id001
    corner_radius_mm: 7
    cover_diameter_mm: 14
    depth: 90
    design_basis: *id002
    edge_radius_mm: 1.5
    edge_reduction_mm: 1
    fit: *id003
    height: 2
    helpers: *id004
    loaded_view: *id005
    m3_head_radius_mm: 3
    m3_radius_mm: 1.8
    m6_head_radius_mm: 5
    m6_radius_mm: 3.25
    max_shoe_mm: 77
    min_shoe_mm: 67
    oobb_name: holder_tool_cordless
    oobb_type: holder_tool_cordless
    pitch_mm: 15
    plate_mm: 6
    printed_pieces: &id006
    -   index: 1
        name: DeWalt 18 V XR compact open base holder
        plate: 1
        quantity: 1
        role: holder
        slot: 2
        source: 3dpr
    printed_role: holder
    roof_mm: 0
    run_scad: true
    run_solidcraft: false
    seat_pitch_deg: 2
    seat_rise_mm: 9
    seat_y_mm: -5
    side_clearance_mm: 1.5
    slot_mm: 50
    stop_land_mm: 0
    stop_rise_mm: 0
    style: battery_base
    taxonomy_1: oobb
    taxonomy_10: compact
    taxonomy_14: dewalt
    taxonomy_15: 18_volt_xr
    taxonomy_2: part
    taxonomy_3: holder
    taxonomy_4: tool
    taxonomy_5: cordless
    taxonomy_6: battery_base
    taxonomy_7: 8_width
    taxonomy_8: 2_height
    taxonomy_9: 90_depth
    title: DeWalt 18 V XR compact open base holder
    tool_references: &id007
        dcd778:
            evidence: DCD778 combi drill. Both width and length of the battery base
                are illustrative.
            expected_contacts:
            - Foot surround
            id: tool_drill_hammer_18_volt_dewalt_xr_dewalt_dcd778
            model_file: dcd778.glb
            model_sha256: ad8ff923203a6b5ec5bcffe3d02597f3f84326802b05fa715f5b1b58875e3e13
            shoe_datum_y_mm: 30.43
            shoe_length_mm: 94
            tool_rear_mm: 8
            width_mm: 68
        dcf787:
            evidence: DCF787 Type 1. Measured bare width, estimated shoe length and
                transition to the grip.
            expected_contacts:
            - Foot surround
            id: tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf787
            model_file: dcf787.glb
            model_sha256: e649132666ef2ca091cfc436c372b9c40b1596762ddee85546dd1d65d4f10ea5
            shoe_datum_y_mm: 30.5
            shoe_length_mm: 89
            tool_rear_mm: 10
            width_mm: 67
        dcf85m:
            evidence: DCF85M. Measured bare width. Allow for an estimated rear tab
                reaching 4 mm behind the head.
            expected_contacts:
            - Foot surround
            id: tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m
            model_file: dcf85m.glb
            model_sha256: bf761183cc41f8124f0f6f39cf2568d0bcf65a4b81956fb38e599658282a1d71
            shoe_datum_y_mm: 32.63
            shoe_length_mm: 90
            tool_rear_mm: 16
            width_mm: 77
    variant: Remove the battery and turn the tool upside down with the bit facing
        out. Slide the base in from the front and lower it onto the sloping shelves.
        The longer bases extend past the mouth. Lift slightly to remove.
    width: 8
oobb_name: holder_tool_cordless
oobb_type: holder_tool_cordless
oomp_key: oomp_oobb_part_holder_tool_cordless_battery_base_8_width_2_height_90_depth_compact_dewalt_18_volt_xr
pitch_mm: 15
plate_mm: 6
printed_pieces: *id006
printed_role: holder
render_blender: true
roof_mm: 0
run_scad: true
run_solidcraft: false
seat_pitch_deg: 2
seat_rise_mm: 9
seat_y_mm: -5
side_clearance_mm: 1.5
slot_mm: 50
stop_land_mm: 0
stop_rise_mm: 0
style: battery_base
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
taxonomy_15: 18_volt_xr
taxonomy_15_capital: 18 Volt Xr
taxonomy_15_first_letter: '1'
taxonomy_15_first_letter_upper: '1'
taxonomy_15_length_1: '1'
taxonomy_15_length_2: '18'
taxonomy_15_length_3: '18_'
taxonomy_15_length_4: 18_v
taxonomy_15_length_5: 18_vo
taxonomy_15_upper: 18_VOLT_XR
taxonomy_15_upper_length_1: '1'
taxonomy_15_upper_length_2: '18'
taxonomy_15_upper_length_3: '18_'
taxonomy_15_upper_length_4: 18_V
taxonomy_15_upper_length_5: 18_VO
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
taxonomy_6: battery_base
taxonomy_6_capital: Battery Base
taxonomy_6_first_letter: b
taxonomy_6_first_letter_upper: B
taxonomy_6_length_1: b
taxonomy_6_length_2: ba
taxonomy_6_length_3: bat
taxonomy_6_length_4: batt
taxonomy_6_length_5: batte
taxonomy_6_upper: BATTERY_BASE
taxonomy_6_upper_length_1: B
taxonomy_6_upper_length_2: BA
taxonomy_6_upper_length_3: BAT
taxonomy_6_upper_length_4: BATT
taxonomy_6_upper_length_5: BATTE
taxonomy_7: 8_width
taxonomy_7_capital: 8 Width
taxonomy_7_first_letter: '8'
taxonomy_7_first_letter_upper: '8'
taxonomy_7_length_1: '8'
taxonomy_7_length_2: '8_'
taxonomy_7_length_3: 8_w
taxonomy_7_length_4: 8_wi
taxonomy_7_length_5: 8_wid
taxonomy_7_upper: 8_WIDTH
taxonomy_7_upper_length_1: '8'
taxonomy_7_upper_length_2: '8_'
taxonomy_7_upper_length_3: 8_W
taxonomy_7_upper_length_4: 8_WI
taxonomy_7_upper_length_5: 8_WID
taxonomy_8: 2_height
taxonomy_8_capital: 2 Height
taxonomy_8_first_letter: '2'
taxonomy_8_first_letter_upper: '2'
taxonomy_8_length_1: '2'
taxonomy_8_length_2: '2_'
taxonomy_8_length_3: 2_h
taxonomy_8_length_4: 2_he
taxonomy_8_length_5: 2_hei
taxonomy_8_upper: 2_HEIGHT
taxonomy_8_upper_length_1: '2'
taxonomy_8_upper_length_2: '2_'
taxonomy_8_upper_length_3: 2_H
taxonomy_8_upper_length_4: 2_HE
taxonomy_8_upper_length_5: 2_HEI
taxonomy_9: 90_depth
taxonomy_9_capital: 90 Depth
taxonomy_9_first_letter: '9'
taxonomy_9_first_letter_upper: '9'
taxonomy_9_length_1: '9'
taxonomy_9_length_2: '90'
taxonomy_9_length_3: '90_'
taxonomy_9_length_4: 90_d
taxonomy_9_length_5: 90_de
taxonomy_9_upper: 90_DEPTH
taxonomy_9_upper_length_1: '9'
taxonomy_9_upper_length_2: '90'
taxonomy_9_upper_length_3: '90_'
taxonomy_9_upper_length_4: 90_D
taxonomy_9_upper_length_5: 90_DE
title: DeWalt 18 V XR compact open base holder
tool_references: *id007
url_chat: ''
variant: Remove the battery and turn the tool upside down with the bit facing out.
    Slide the base in from the front and lower it onto the sloping shelves. The longer
    bases extend past the mouth. Lift slightly to remove.
width: 8
```

</details>

## Assembly

1. Print one holder with the flat back on the bed.
2. Mount through the four outer M6 corners. Check the bore depths above before choosing screws.
3. Follow the loading direction in [Summary](#summary).
4. Verify fit, balance and retention with your equipment. Physical load capacity is untested.

[Together with the tool](assembly.scad) · [Exploded view](exploded.scad)

Open either standalone file in OpenSCAD. Move `separation` from 0 to 100 to see how the tool comes out. Choose a model with `reference`. Use `3dpr.scad` for printing.
<!-- oobb-presentation:end -->
