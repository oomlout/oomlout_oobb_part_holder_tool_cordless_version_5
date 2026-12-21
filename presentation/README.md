# Cordless tool workshop

[![AI-generated CAD render of six loaded holders above the bench](images/thumbnails/workshop.jpg)](images/workshop.png)

[Blender scene](scenes/workshop.blend) · [Full PNG](images/workshop.png) · [Editable layout](../config/workshop.yaml) · [Project AI guide](../README_AI.md)

The wall shows a compact side-on DCD778, a full side-on DCF85M hooked under its spindle, a compact FK-XBJ router mount and an inverted DCF787 in the full XR base holder. Two open battery forks carry DCB182 and DCB183 packs. A compact forward-facing impact cradle and a loose DCB184 sit on the maple bench.

## Edit the scene

Open the scene in Blender 5.2. Select the named empty in a numbered collection to move a holder and its tool together. The first six collections are wall stations. The next two are loose bench items. The camera opens on the workshop view. Press F12 to render.

For permanent layout changes, edit [workshop.yaml](../config/workshop.yaml). Wall coordinates are X across the wall and Z above the bench in millimetres. Bench coordinates are X and Y on the worktop. Negative Y points out of the wall. Each entry uses a full part ID. Select a reference key when a holder accepts multiple tools. Keep measurements and fit changes in the [source definitions](../config/part_details/).

```powershell
python working_workshop.py --preview
python working_workshop.py
python action_generate_readmes.py
```

The [build stage](../working_workshop.py) checks each STL against its geometry report and each GLB against its source hash. The [Blender worker](scripts/workshop.py) uses the shared studio importer, OOBB satin teal PLA, an orthographic camera and three area lights. Production meshes are in millimetres and imported glTF geometry is in metres. The saved scene contains the meshes and procedural materials. The [build manifest](workshop.json) records source and output hashes.

## Evidence and limits

The tools come from [OOMP Tools](https://github.com/oomlout/oomp_tool_version_5). The mounted models use the fit check poses. Illustrative socket heads sit at the four measured bore exits on each holder, including the short upper-right bore on the compact DCD778. They show mounting locations only. The wall, bench and hand tools are illustrative geometry. None of these objects contribute to the print files.

The preview review covered both side-on seats, the inverted base, the router, the two battery orientations on the wall and bench, and the empty cradle. The screwdriver tin was moved to clear the drill silhouette and the lighting adjusted to separate the teal plastic from the pale wall. The illustration does not establish installation spacing, fastener selection, physical fit or load capacity.
