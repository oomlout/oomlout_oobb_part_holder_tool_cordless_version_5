<!-- oobb-presentation:start -->
# DeWalt DCF85M wraparound motor cradle

> AI-generated CAD images and instructions. Errors possible.

## Summary

[AI guide](README_AI.md) · [Project overview](../../)

With the bit facing out, raise the driver 9 mm above its resting position, slide in from the front and lower the motor behind the two rounded lips. Lift before pulling out. The handle and battery hang free.

This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

[![AI-generated view of DeWalt DCF85M wraparound motor cradle in use](three_d_model/render_loaded.png)](./)

## Details

[Part folder](./) · [OOBB navigation](../../navigation_oobb/oobb/part/holder/tool/cordless/)

OOMP ID `oobb_part_holder_tool_cordless_back_to_wall_6_width_6_height_90_depth_dewalt_dcf85m`

| Feature | Size or count |
| --- | --- |
| Wall face | 89 × 89 mm |
| OOBB grid | 6 × 6 units |
| Projection | 90 mm |
| Slot | 45 mm |
| Mounting holes | 22 M6 and 64 M3 |

8 M6 and 18 M3 bores run the full 90 mm. The rest pass through the 6 mm back only. A 14 mm corner cover hides nearby M3 holes. Leave that cover off when using those holes.

## Parts

[Complete print](3dpr.stl) · [OpenSCAD](3dpr.scad) · [Indexed piece records](pieces.json)

[<img src="part_1/3dpr.png" alt="DeWalt DCF85M wraparound motor cradle" width="240">](part_1/)

Plate 1 · 1 × [DeWalt DCF85M wraparound motor cradle](part_1/) · [oom.lt/a/581dlm_1](https://oom.lt/a/581dlm_1) · [STL](part_1/3dpr.stl) · [OpenSCAD](part_1/3dpr.scad)

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | DeWalt DCF85M wraparound motor cradle | 1 | Print one holder with the flat wall face on the bed. |

[Plate details (YAML)](plates.yaml)

[Print STEP](3dpr.step) · [Empty cradle](three_d_model/render.png) · [Front view](three_d_model/render_front.png) · [OOMP label](label_oomp.svg)

<details>
<summary>Full OOMP metadata</summary>

```yaml
axis_y_mm: -5.6
bip_39_2_word_array:
- magic
- used
bip_39_2_word_no_space: magicused
bip_39_2_word_space: magic used
bip_39_2_word_underscore: magic_used
bip_39_3_word_array:
- magic
- used
- knife
bip_39_3_word_no_space: magicusedknife
bip_39_3_word_space: magic used knife
bip_39_3_word_underscore: magic_used_knife
bip_39_4_word_array:
- magic
- used
- knife
- rough
bip_39_4_word_no_space: magicusedkniferough
bip_39_4_word_space: magic used knife rough
bip_39_4_word_underscore: magic_used_knife_rough
bip_39_full_array:
- magic
- used
- knife
- rough
- such
- mutual
- inmate
- spy
- slow
- nice
- brass
- shed
bip_39_full_no_space: magicusedkniferoughsuchmutualinmatespyslownicebrassshed
bip_39_full_space: magic used knife rough such mutual inmate spy slow nice brass shed
bip_39_full_underscore: magic_used_knife_rough_such_mutual_inmate_spy_slow_nice_brass_shed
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
            - -1.65
            - 1.05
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
    axes: Millimetres from wall face centre. X across, Y up, Z out toward the bit.
        Print with Z up.
    brief: User originally specified front insertion, 75 mm overall projection, R7
        plate corners, R1.5 exposed edges, flat wall face and four M6 bores through
        the full extension.
    cover_seats: "Four full-depth M6 bores at X \xB137.5 and Y \xB137.5 mm with 14\
        \ mm cover seats. Covers can hide adjacent M3 holes. Allow for wall engagement\
        \ beyond the 90 mm holder."
    cradle: Added radial envelope for the modelled cap bosses and badge backing. The
        smaller tip radius raises the seat toward the mouth. Trial dimensions and
        head radii are design choices.
    lip: User requested a front catch. Both lower arcs ramp up 4 mm from Z 78 to 82
        with an 8 mm land ending at Z 90. The estimated hammer case narrows beyond
        Z 73.5. Check actual contact and lift clearance. The lip resists sliding but
        does not lock.
    outline: OOBB v5 6 by 6, 89 by 89 mm. Each span equals the grid count times 15
        mm less 1 mm. The four outermost holes are full-depth M6, centred 7 mm from
        each edge. The R1.5 front round stops at each 14 mm flat cover seat.
    pattern: OOBB version 5 variables.json osp, osp_minus and hole_radius_m6_3dpr
        / hole_radius_m3_3dpr. Use every complete axial bore on the 7.5 mm lattice,
        preferring M6 on the 15 mm grid. Check against all cavity and rim faces, including
        the taper near the wall.
    profile: The original 75 mm projection now reaches 90 mm. The lower seat keeps
        the original taper, from a 35.85 mm radius at Z 6 to 33.172 mm at Z 90. The
        roof crown stays level with 3.05 mm of material above it, giving extra clearance
        at the mouth.
    revision: User requested a more robust continuous wrap above and around the motor,
        four full-depth corner holes with at least 14 mm flat seats and no projecting
        side or bottom mounting rows. Keep the handle slot below.
    verified_fit: A 9 mm lift cleared the opening in the OOMP model. A 12 mm forward
        probe at seated height reached both front ramps with the motor shell, hammer
        case and badge backing. This probe distance is not the free travel before
        contact. Check the real tool.
    verified_layout: The 90 mm projection has 8 M6 and 18 M3 full-length bores, plus
        14 M6 and 46 M3 through the 6 mm back only.
directory: parts/oobb_part_holder_tool_cordless_back_to_wall_6_width_6_height_90_depth_dewalt_dcf85m
edge_radius_mm: 1.5
edge_reduction_mm: 1
filter: side_on
fit: &id003
    contact_probe_mm: 0.3
    expected_contacts:
    - Cap boss 1 -1
    - Cap boss 1 1
    - Badge backing
    forward_probe_mm: 12
    insertion_lift_mm: 9
    material: PETG trial, untested
    model_basis: The local OOMP GLB uses negative X for height and negative Z toward
        the bit. The motor axis is half a head diameter below the crown. A trial drop
        of 0.14 mm brings both ends close to contact. Probe further down only to identify
        bearing surfaces.
    notes: The OOMP model omits the battery and clip. Check rear projection of the
        fitted pack, grip and switch clearance, rail contact and retention with the
        actual driver. No load rating or printer compensation beyond OOBB bore allowances.
    seat_drop_mm: 0.14
    tool_rear_mm: 12.5
head_diameter_mm: 63
height: 6
helpers: &id004
    blender: blender/studio
    three_d: three_d/motor_sleeve
id: oobb_part_holder_tool_cordless_back_to_wall_6_width_6_height_90_depth_dewalt_dcf85m
id_no_class: oobb_part_holder_tool_cordless_back_to_wall_6_width_6_height_90_depth_dewalt_dcf85m
id_no_size: oobb_part_holder_tool_cordless_back_to_wall_6_width_6_height_90_depth_dewalt_dcf85m
id_no_type: oobb_part_holder_tool_cordless_back_to_wall_6_width_6_height_90_depth_dewalt_dcf85m
lift_room_mm: 11.2
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/oobb_part_holder_tool_cordless_back_to_wall_6_width_6_height_90_depth_dewalt_dcf85m
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/oobb_part_holder_tool_cordless_back_to_wall_6_width_6_height_90_depth_dewalt_dcf85m
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/oobb_part_holder_tool_cordless_back_to_wall_6_width_6_height_90_depth_dewalt_dcf85m
loaded_view: &id005
    eye:
    - 1
    - -1.25
    - 0.48
    helper: blender/studio
    margin: 1.1
m3_head_radius_mm: 3
m3_radius_mm: 1.8
m6_head_radius_mm: 5
m6_radius_mm: 3.25
md5: 85ddf9eede2d87245d169acc32ac6ce2
md5_10: 85ddf9eede
md5_10_upper: 85DDF9EEDE
md5_5: 85ddf
md5_5_upper: 85DDF
md5_6: 85ddf9
md5_6_alpha: 581dlm
md5_6_alpha_legacy: 581dl
md5_6_alpha_upper: 581DLM
md5_6_upper: 85DDF9
name: Oobb Part Holder Tool Cordless Back To Wall 6 Width 6 Height 90 Depth Dewalt
    Dcf85M
name_no_class: Oobb Part Holder Tool Cordless Back To Wall 6 Width 6 Height 90 Depth
    Dewalt Dcf85M
name_no_size: Oobb Part Holder Tool Cordless Back To Wall 6 Width 6 Height 90 Depth
    Dewalt Dcf85M
name_no_type: Oobb Part Holder Tool Cordless Back To Wall 6 Width 6 Height 90 Depth
    Dewalt Dcf85M
name_proper: Oobb Part Holder Tool Cordless Back To Wall 6 Width 6 Height 90 Depth
    Dewalt Dcf85M
name_space: oobb part holder tool cordless back to wall 6 width 6 height 90 depth
    dewalt dcf85m
name_upper: OOBB PART HOLDER TOOL CORDLESS BACK TO WALL 6 WIDTH 6 HEIGHT 90 DEPTH
    DEWALT DCF85M
neck_clearance_mm: 2
neck_width_mm: 41
oobb_details:
    axis_y_mm: -5.6
    blender: *id001
    corner_radius_mm: 7
    cover_diameter_mm: 14
    depth: 90
    design_basis: *id002
    edge_radius_mm: 1.5
    edge_reduction_mm: 1
    fit: *id003
    head_diameter_mm: 63
    height: 6
    helpers: *id004
    lift_room_mm: 11.2
    loaded_view: *id005
    m3_head_radius_mm: 3
    m3_radius_mm: 1.8
    m6_head_radius_mm: 5
    m6_radius_mm: 3.25
    neck_clearance_mm: 2
    neck_width_mm: 41
    oobb_name: holder_tool_cordless
    oobb_type: holder_tool_cordless
    open_top: false
    pitch_mm: 15
    plate_mm: 6
    printed_pieces: &id006
    -   index: 1
        name: DeWalt DCF85M wraparound motor cradle
        plate: 1
        quantity: 1
        role: holder
        slot: 2
        source: 3dpr
    printed_role: holder
    root_allowance_mm: 4.35
    run_scad: true
    run_solidcraft: false
    sleeve_style: wraparound
    stop_land_mm: 8
    stop_rise_mm: 4
    style: back_to_wall
    taxonomy_1: oobb
    taxonomy_14: dewalt
    taxonomy_15: dcf85m
    taxonomy_2: part
    taxonomy_3: holder
    taxonomy_4: tool
    taxonomy_5: cordless
    taxonomy_6: back_to_wall
    taxonomy_7: 6_width
    taxonomy_8: 6_height
    taxonomy_9: 90_depth
    tip_allowance_mm: 1.672
    title: DeWalt DCF85M wraparound motor cradle
    tool_reference: &id007
        bare_shoe_width_mm: 77
        evidence: OOMP Tools records caliper widths of 63 mm at the motor and 77 mm
            at the bare base. The body length is nominal. Height, rear tab, motor
            end and the neck and switch widths from the compact helper are estimates.
        head_length_mm: 100
        height_mm: 200
        id: tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m
        kit: DCF85MM1T-GB
        measurement_tolerance_mm: null
        model_file: tool.glb
        model_sha256: bf761183cc41f8124f0f6f39cf2568d0bcf65a4b81956fb38e599658282a1d71
        model_source: parts/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m/three_d_model/working.glb
        motor_end_mm: 62
        rear_overhang_mm: 4
        source: https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m/working.yaml
        switch_width_mm: 39
    variant: With the bit facing out, raise the driver 9 mm above its resting position,
        slide in from the front and lower the motor behind the two rounded lips. Lift
        before pulling out. The handle and battery hang free.
    width: 6
oobb_name: holder_tool_cordless
oobb_type: holder_tool_cordless
oomp_key: oomp_oobb_part_holder_tool_cordless_back_to_wall_6_width_6_height_90_depth_dewalt_dcf85m
open_top: false
pitch_mm: 15
plate_mm: 6
printed_pieces: *id006
printed_role: holder
render_blender: true
root_allowance_mm: 4.35
run_scad: true
run_solidcraft: false
sleeve_style: wraparound
stop_land_mm: 8
stop_rise_mm: 4
style: back_to_wall
taxonomy_1: oobb
taxonomy_10: ''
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
taxonomy_6: back_to_wall
taxonomy_6_capital: Back To Wall
taxonomy_6_first_letter: b
taxonomy_6_first_letter_upper: B
taxonomy_6_length_1: b
taxonomy_6_length_2: ba
taxonomy_6_length_3: bac
taxonomy_6_length_4: back
taxonomy_6_length_5: back_
taxonomy_6_upper: BACK_TO_WALL
taxonomy_6_upper_length_1: B
taxonomy_6_upper_length_2: BA
taxonomy_6_upper_length_3: BAC
taxonomy_6_upper_length_4: BACK
taxonomy_6_upper_length_5: BACK_
taxonomy_7: 6_width
taxonomy_7_capital: 6 Width
taxonomy_7_first_letter: '6'
taxonomy_7_first_letter_upper: '6'
taxonomy_7_length_1: '6'
taxonomy_7_length_2: '6_'
taxonomy_7_length_3: 6_w
taxonomy_7_length_4: 6_wi
taxonomy_7_length_5: 6_wid
taxonomy_7_upper: 6_WIDTH
taxonomy_7_upper_length_1: '6'
taxonomy_7_upper_length_2: '6_'
taxonomy_7_upper_length_3: 6_W
taxonomy_7_upper_length_4: 6_WI
taxonomy_7_upper_length_5: 6_WID
taxonomy_8: 6_height
taxonomy_8_capital: 6 Height
taxonomy_8_first_letter: '6'
taxonomy_8_first_letter_upper: '6'
taxonomy_8_length_1: '6'
taxonomy_8_length_2: '6_'
taxonomy_8_length_3: 6_h
taxonomy_8_length_4: 6_he
taxonomy_8_length_5: 6_hei
taxonomy_8_upper: 6_HEIGHT
taxonomy_8_upper_length_1: '6'
taxonomy_8_upper_length_2: '6_'
taxonomy_8_upper_length_3: 6_H
taxonomy_8_upper_length_4: 6_HE
taxonomy_8_upper_length_5: 6_HEI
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
tip_allowance_mm: 1.672
title: DeWalt DCF85M wraparound motor cradle
tool_reference: *id007
url_chat: ''
variant: With the bit facing out, raise the driver 9 mm above its resting position,
    slide in from the front and lower the motor behind the two rounded lips. Lift
    before pulling out. The handle and battery hang free.
width: 6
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
