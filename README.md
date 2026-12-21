<!-- oobb-presentation:start -->
# OOBB cordless tool holders

> AI-generated CAD images and instructions. Errors possible.

## Summary

These single-piece wall holders store DeWalt cordless drills, impact drivers and XR batteries alongside the GGEEBOOD FK-XBJ trim router. Choose a full or compact cradle, then print it from the supplied STL or 3MF. Each design also includes STEP and editable OpenSCAD files.

The [OOBB project](https://github.com/oomlout/oomlout_oobb_version_5) supplies the mounting grid. The tool and battery models come from [OOMP Tools](https://github.com/oomlout/oomp_tool_version_5).

[![AI-generated CAD render of loaded tool and battery holders above a workbench](presentation/images/thumbnails/workshop.jpg)](presentation/images/workshop.png)

[Full workshop render](presentation/images/workshop.png) · [Editable Blender scene](presentation/scenes/workshop.blend) · [Scene layout](config/workshop.yaml)

This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

## Details

**[Browse 11 holders by mounting style](navigation_oobb/oobb/part/holder/tool/cordless/)** · [AI guide and rebuild commands](README_AI.md) · [Source definitions](config/part_details/)

Width and height use 15 mm OOBB units. Subtract 1 mm from each overall span for the finished wall face. Depth is the projection from the wall in millimetres.

## Parts

Choose **side on** to keep the DCD778 chuck or DCF85M bit holder parallel to the wall. Choose **back to wall** for a DCF85M pointing out into the room.

**Battery base** supports a bare XR tool upside down or the router upright by its empty shoe. **Battery pack** supports a loose XR pack with its contacts down.

[![AI-generated CAD view of DeWalt DCD778 side-on compact combi drill holder](parts/oobb_part_holder_tool_cordless_side_on_10_width_3_height_75_depth_compact_dewalt_dcd778/three_d_model/thumbnail.jpg)](parts/oobb_part_holder_tool_cordless_side_on_10_width_3_height_75_depth_compact_dewalt_dcd778/)

[DeWalt DCD778 side-on compact combi drill holder](parts/oobb_part_holder_tool_cordless_side_on_10_width_3_height_75_depth_compact_dewalt_dcd778/)

## 3D Print

[Print project folder](output/main/) · [Plate guide](output/main/README.md) · [Plates 1–9](output/main/working.3mf) · [Plates 10–11](output/main/working_2.3mf)

## Assembly

Print one holder with the flat back on the bed. The supplied 3MF projects use PLA. Mount through the four M6 corners. The compact side-on DCD778 needs a short screw through its 6 mm back at the upper right to clear the chuck.

Open the **Together** or **Exploded** SCAD view in a part folder to see how the tool comes out. Move `separation` from 0 to 100. Physical fit, balance, retention and load capacity remain untested.
<!-- oobb-presentation:end -->
