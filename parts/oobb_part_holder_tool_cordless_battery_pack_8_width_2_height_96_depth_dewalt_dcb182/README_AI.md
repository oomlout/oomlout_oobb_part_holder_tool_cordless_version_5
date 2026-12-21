<!-- oobb-presentation:start -->
# DeWalt XR battery holder, contacts down · AI notes

Part ID `oobb_part_holder_tool_cordless_battery_pack_8_width_2_height_96_depth_dewalt_dcb182`

[Part folder](./) · [Project workflow](../../README_AI.md)

## Inputs

Edit the [source definition](../../config/part_details/oobb_part_holder_tool_cordless_battery_pack_8_width_2_height_96_depth_dewalt_dcb182/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/oobb_part_holder_tool_cordless_battery_pack_8_width_2_height_96_depth_dewalt_dcb182/working.yaml) · [Generated record](working.yaml)

[Geometry recipe](../../helper/three_d/battery_pack/reference.md) · [Production SCAD](3dpr.scad) · [Indexed piece](part_1/) · [Print settings and validation](plates.yaml)

## Geometry and constraints

Open-top holder for loose DeWalt XR batteries, connector down. Use only a short section of the sides so pack height is unrestricted. The user&#x27;s 4 Ah dc8182 matches the workshop DCB182 Type 2 in OOMP Tools.

Reference case is 115 by 80 by 68 mm. The shallow sides rise 10.5 mm above the shoulders. The outer ledges support wide shoulders and a second land 2.25 mm lower supports the margins of the common plastic deck. Pack height is free above. The 88 mm opening leaves 1 mm each side of the widest 86 mm reference.

OOMP Tools battery_pack/slide.py estimates a 60 mm plastic deck, 52 mm flange, 56 mm release hood and centred terminal block. The 54.4 mm open slot widens at the wall to 59 mm for the hood. No mating contacts, rail lock or preload. Keep the pack centred.

Four full-depth M6 mounts at X ±52.5 and Y ±7.5 mm. The 14 mm cover lands can hide adjacent M3 bores. Allow for wall engagement in addition to the 96 mm reach.

## Rebuild and verify

The indexed STL comes from the standalone OpenSCAD source. The fit report checks that STL against the reference models. STEP uses the same dimensions and an independent solid representation.

Run `python action_make_all.py` at the repository root to repopulate the record, rebuild the solid and regenerate the views. [Hole centres and checks](geometry.json) use millimetres from the centre of the wall face.

From the repository root, rebuild this design and its views with

```powershell
python -c "import action_make_all as a; a.main(filter='oobb_part_holder_tool_cordless_battery_pack_8_width_2_height_96_depth_dewalt_dcb182', run_3mf=False)"
python working_3mf.py --slice
python action_generate_readmes.py
```

## Reference models and fit evidence

A 2 mm step left the DCB182 supported on the deck alone. The 2.25 mm step brings the outer guards and deck into contact together. The DCB184 also seats 0.25 mm lower on its rim and deck. The narrow DCBP034 relies on the deck margins alone. Do not assume a universal physical fit.

The contact probe on both sides extends across the geometric length midpoint for all twelve models. The longest packs have a midpoint 79 mm from the wall and modelled bearing out to about 95 mm. This does not locate the mass centre or establish resistance to tipping.

[DCB182](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_battery_pack_18_volt_dewalt_xr_4_amp_hour_dewalt_dcb182/working.yaml) · DCB182 Type 2. The 115 × 80 × 68 mm reference envelope uses published dimensions. The shoulder, slide and latch are photo estimates. No mating or electrical function is modelled. The model cleared a 25 mm lift and slide. The probe reached Deck, Guard -1, Guard 1 on both sides.

[DCB181](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_battery_pack_18_volt_dewalt_xr_1_5_amp_hour_dewalt_dcb181/working.yaml) · Type 1 reference without gauge; manufacturer lists 110 x 45 mm, retailer approximates width 80 mm. Shoulder, slide, release, badge and underside are visual estimates. No specimen was measured. The model cleared a 25 mm lift and slide. The probe reached Shoulder on both sides.

[DCB183](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_battery_pack_18_volt_dewalt_xr_2_amp_hour_dewalt_dcb183/working.yaml) · 115 x 80 x 48 mm manufacturer nominal envelope; compact profile, 29 mm shoulder, rails, latch, gauge and underside are visual estimates. Revision and fit are unverified. The model cleared a 25 mm lift and slide. The probe reached Shoulder on both sides.

[DCB184](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_battery_pack_18_volt_dewalt_xr_5_amp_hour_dewalt_dcb184/working.yaml) · Reference envelope 115 x 80 x 68 mm is a manufacturer listing; shoulder, slide, latch, gauge and case details are estimates. Product images show multiple cosmetic generations; revision is unconfirmed. No mating function is modelled. The model cleared a 25 mm lift and slide. The probe reached Deck, Upper rim -1, Upper rim 1 on both sides.

[DCB185](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_battery_pack_18_volt_dewalt_xr_1_3_amp_hour_dewalt_dcb185/working.yaml) · Assumed Type 1 without gauge. Manufacturer lists 110 x 45 mm; width 80 mm is an inherited estimate. Retailer gives 48 mm height. Type, shoulder, slide, release and underside are unverified. The model cleared a 25 mm lift and slide. The probe reached Shoulder on both sides.

[DCB187](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_battery_pack_18_volt_dewalt_xr_3_amp_hour_dewalt_dcb187/working.yaml) · Manufacturer nominal 132 x 84 x 57 mm, with conflicting retailer data. Mid-height case, 38 mm shoulder, rails, latch, gauge and underside estimated; no physical specimen. The model cleared a 25 mm lift and slide. The probe reached Shoulder on both sides.

[DCB546](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_battery_pack_18_54_volt_dewalt_xr_flexvolt_6_amp_hour_dewalt_dcb546/working.yaml) · DeWalt regional listing 123 × 82 × 91 mm; datasheet 125 × 85 × 90 mm. Shoulder and interface details estimated. The model cleared a 25 mm lift and slide. The probe reached Shoulder on both sides.

[DCB547](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_battery_pack_18_54_volt_dewalt_xr_flexvolt_9_amp_hour_dewalt_dcb547/working.yaml) · DeWalt listing 138 × 86 × 98 mm; datasheet 138 × 87 × 97 mm, older sheet 125 × 85 × 90 mm. Interface and shoulder estimated. The model cleared a 25 mm lift and slide. The probe reached Shoulder on both sides.

[DCB548](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_battery_pack_18_54_volt_dewalt_xr_flexvolt_12_amp_hour_dewalt_dcb548/working.yaml) · DeWalt listing 138 × 86 × 98 mm; datasheet 138 × 87 × 97 mm and alternate 145 × 85 × 95 mm. Interface and shoulder estimated. The model cleared a 25 mm lift and slide. The probe reached Shoulder on both sides.

[DCBP034](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_battery_pack_18_volt_dewalt_xr_1_7_amp_hour_powerstack_dewalt_dcbp034/working.yaml) · DeWalt nominal 107 x 65 x 57 mm; conflicting sheets list 105 x 65 x 50 or 47 mm. POWERSTACK shoulder 38 mm and slide, gauge, underside and release are estimates without a physical specimen. The model cleared a 25 mm lift and slide. The probe reached Deck on both sides.

[DCBP318](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_battery_pack_18_volt_dewalt_xr_3_5_amp_hour_powerstack_dewalt_dcbp318/working.yaml) · 120 x 77 x 55 mm retailer approximation, conflicting XJ 119 x 76.9 x 49 mm. Shoulder and all interface details estimated. The model cleared a 25 mm lift and slide. The probe reached Shoulder on both sides.

[DCBP518](https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/tool_battery_pack_18_volt_dewalt_xr_5_amp_hour_powerstack_dewalt_dcbp518/working.yaml) · DeWalt regional listing 132 × 85 × 64 mm; brochure 131.4 × 83.4 × 56 mm. Shoulder and interface details estimated. The model cleared a 25 mm lift and slide. The probe reached Shoulder on both sides.

[dcb181.glb](../../config/part_details/oobb_part_holder_tool_cordless_battery_pack_8_width_2_height_96_depth_dewalt_dcb182/dcb181.glb) · SHA-256 `bf60f57f2ac805875a254744ae250b296e8f871bb89d3b027e7774a96230f6c2`

[dcb182.glb](../../config/part_details/oobb_part_holder_tool_cordless_battery_pack_8_width_2_height_96_depth_dewalt_dcb182/dcb182.glb) · SHA-256 `acba8b353bb20326c8569801525d64e987e0e2b3260eca1b020c3d5fac5e163e`

[dcb183.glb](../../config/part_details/oobb_part_holder_tool_cordless_battery_pack_8_width_2_height_96_depth_dewalt_dcb182/dcb183.glb) · SHA-256 `9b28c8b6b0eb9e019945f60484618979fd8864eff1a5bf7c11c5a59a7c92e3c4`

[dcb184.glb](../../config/part_details/oobb_part_holder_tool_cordless_battery_pack_8_width_2_height_96_depth_dewalt_dcb182/dcb184.glb) · SHA-256 `9b9a63b7da77cdedd6d9d81ba53cb3c460e0adbc39bc3fe7f7baac5211a7b458`

[dcb185.glb](../../config/part_details/oobb_part_holder_tool_cordless_battery_pack_8_width_2_height_96_depth_dewalt_dcb182/dcb185.glb) · SHA-256 `5479f348fe11dbf4a95f5cb6721f5be27f937973decfe19efb596f64431eaeef`

[dcb187.glb](../../config/part_details/oobb_part_holder_tool_cordless_battery_pack_8_width_2_height_96_depth_dewalt_dcb182/dcb187.glb) · SHA-256 `529d43ec261c37f7c66eebeb2c24e22997af07d7f30f17955abe9db5ab46fa7a`

[dcb546.glb](../../config/part_details/oobb_part_holder_tool_cordless_battery_pack_8_width_2_height_96_depth_dewalt_dcb182/dcb546.glb) · SHA-256 `56977a96b224a9e5fda8650e528b3abe67c2fa48164b42a89cf4d2efa719779a`

[dcb547.glb](../../config/part_details/oobb_part_holder_tool_cordless_battery_pack_8_width_2_height_96_depth_dewalt_dcb182/dcb547.glb) · SHA-256 `dd5706e1ede755310149469eff179d91c179bd7476322d059843409b536c42dd`

[dcb548.glb](../../config/part_details/oobb_part_holder_tool_cordless_battery_pack_8_width_2_height_96_depth_dewalt_dcb182/dcb548.glb) · SHA-256 `9b4b0577bda1820d1f8224c07d1968a30b12d7624b041a4eebbfa6d81eb71e9e`

[dcbp034.glb](../../config/part_details/oobb_part_holder_tool_cordless_battery_pack_8_width_2_height_96_depth_dewalt_dcb182/dcbp034.glb) · SHA-256 `1490aaa9e7b91bec993656614cc58b0ddeb168654f4c5a7a4c16c8a7894a55d7`

[dcbp318.glb](../../config/part_details/oobb_part_holder_tool_cordless_battery_pack_8_width_2_height_96_depth_dewalt_dcb182/dcbp318.glb) · SHA-256 `ab537e5ad07c645dc7fd12b9707210a2b06e4263a64bdbbbaffad33fad25a513`

[dcbp518.glb](../../config/part_details/oobb_part_holder_tool_cordless_battery_pack_8_width_2_height_96_depth_dewalt_dcb182/dcbp518.glb) · SHA-256 `7a83a60589edd716bfac55b7f396229386d08e6c36671887363f25c07c88a97e`

Rebuild both views with `python working_assembly.py` after a SCAD build. The embedded holder is the print source. The reference meshes use the tested GLB transforms.

## Open checks

Measure the plastic deck and release hood before use. Confirm both sides bear on plastic, the connector stays clear, and the pack is stable. Use the outer corner mounts to keep screw heads out of the battery path. No latch or load rating.

Material proposal — PETG trial, untested. The supplied 3MF uses the shared PLA profile. Record measurements and print results in the source definition.
<!-- oobb-presentation:end -->
