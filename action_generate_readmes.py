"""Refresh the two landing pages for each built part without running CAD tools."""
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import sys
from urllib.parse import quote

import yaml
from PIL import Image
from presentation.scripts.working_image_main import main_image_markdown
from working_navigation import discovery, metadata, relative

ROOT = Path(__file__).resolve().parent
START = "<!-- oobb-presentation:start -->"
END = "<!-- oobb-presentation:end -->"
NOTICE = "> AI-generated CAD images and instructions. Errors possible."
ORIGIN = ("This is an entirely AI-generated coding project. The source code is largely unreadable by humans, "
          "but usable generated files are included. It is published so others can use their own AI tools "
          "to understand, modify and regenerate the design.")


def prior_text(path):
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    text = text.replace("<!-- oomp:readme:start -->", START).replace("<!-- oomp:readme:end -->", END)
    if START in text or END in text:
        if text.count(START) != 1 or text.count(END) != 1 or text.index(END) < text.index(START):
            raise ValueError(f"Check README markers in {path}")
    return text


def update(path, body):
    """Only replace our generated block. Keep hand-written text outside it."""
    prior = prior_text(path)
    block = f"{START}\n{body.strip()}\n{END}"
    if START in prior or END in prior:
        text = prior.split(START)[0] + block + prior.split(END)[1]
    else:
        text = block + "\n" + ("\n" + prior if prior else "")
    if not path.exists() or text != path.read_text(encoding="utf8"):
        path.write_text(text, encoding="utf-8", newline="\n")


def links(folder, entries):
    return " · ".join(f"[{label}]({quote(name)})" for label, name in entries
                       if (folder/name).is_file() and (folder/name).stat().st_size)


def plain(value):
    return escape(" ".join(str(value).split())).replace("[", "&#91;").replace("]", "&#93;")


def part_pages(folder, source, data):
    root = folder.parents[1]
    holder = data.get("oobb_type") == "holder_tool_cordless"
    hero_shown = False
    title = plain(data.get("title") or data.get("name_proper") or folder.name.replace("_", " ").capitalize())
    norm = folder/"oomp_normalized"
    prefix = "oomp_normalized/"
    pres = prefix+"presentation/"
    cad = prefix+"oomp/"
    hero = next((p for p in (pres+"contact_sheet.png", pres+"images/pcb_studio.png",
                              pres+"images/pcb_3d_populated.png", pres+"images/pcb_isometric.png",
                              "three_d_model/render_loaded.png", "three_d_model/render.png",
                              "true.png", "3dpr.png", "working.png") if (folder/p).is_file()), None)
    human = [f"# {title}", NOTICE, "## Summary", "[AI guide](README_AI.md) · [Project overview](../../)"]
    tech = [f"# {title} · AI notes", f"Part ID `{folder.name}`",
            "[Part folder](./) · [Project workflow](../../README_AI.md)", "## Inputs"]
    if source.is_file():
        tech.append(f"Edit the [source definition](../../config/part_details/{folder.name}/working.yaml). "
                    "Preserve taxonomy, evidence and unrelated fields.")
    else:
        tech.append("Check [legacy inputs](../../working_manual.yaml) before editing this part.")
    tech.append(links(folder, [("Populated record", "../../parts_source/"+folder.name+"/working.yaml"),
                               ("Generated record", "working.yaml"), ("Output hashes", prefix+"generated.json")]))
    marker = norm/"definition.sha256"
    if source.is_file() and marker.exists() and marker.read_text().strip() != sha256(source.read_bytes()).hexdigest():
        human.append("**The source changed after generation. Rebuild before using these files.**")
        tech.append("The source hash differs from the build record. Regenerate before relying on the outputs.")
    if data.get("variant") and not holder:
        human.append(plain(data["variant"]))
    if holder and (folder/"geometry.json").is_file():
        human.extend([plain(data["variant"]), ORIGIN])
        if hero:
            human.append(f"[![AI-generated view of {title} in use]({hero})](./)")
            hero_shown = True
        nav = relative(discovery(root/"navigation_oobb"), folder)
        human.extend(["## Details", f"[Part folder](./) · [OOBB navigation]({nav}/)",
                      f"OOMP ID `{folder.name}`"])
        report = json.loads((folder/"geometry.json").read_text(encoding="utf-8"))
        w, h, d = report["size_mm"]
        counts = report["counts"]
        human.append(f"| Feature | Size or count |\n| --- | --- |\n"
                     f"| Wall face | {w:g} × {h:g} mm |\n| OOBB grid | {data['width']} × {data['height']} units |\n"
                     f"| Projection | {d:g} mm |\n| Slot | {report['slot_mm']:g} mm |\n"
                     f"| Mounting holes | {counts['m6']} M6 and {counts['m3']} M3 |")
        helper = data["helpers"]["three_d"]
        tech.extend([f"[Geometry recipe](../../helper/{helper}/reference.md) · [Production SCAD](3dpr.scad) · "
                     "[Indexed piece](part_1/) · [Print settings and validation](plates.yaml)",
                     "## Geometry and constraints", plain(data["design_basis"]["brief"])])
        for key in ("axes", "lip", "hook", "relief", "support", "shoulders", "connector"):
            if key in data["design_basis"]:
                tech.append(plain(data["design_basis"][key]))
        if data.get("cover_diameter_mm"):
            full = [hole for hole in report["holes_mm"] if hole.get("depth_mm") == d]
            large = sum(hole["size"] == "m6" for hole in full)
            human.append(f"{large} M6 and {len(full)-large} M3 bores run the full {d} mm. "
                         f"The rest pass through the {data['plate_mm']} mm back only.")
            if data.get("style") != "side_on":
                human[-1] += (f" A {data['cover_diameter_mm']} mm corner cover hides nearby M3 holes. "
                              "Leave that cover off when using those holes.")
            tech.append(plain(data["design_basis"]["cover_seats"]))
        if data.get("style") == "side_on":
            human.append(plain(data["design_basis"]["cover_seats"]))
            if data.get("hook_width_mm"):
                human.append(f"The {data['hook_width_mm']} mm hook fits a short section of the modelled spindle. "
                             "Check that the hook fits your driver and the release collar moves freely before loading it.")
            tech.append(plain(data["design_basis"]["stops"]))
        tech.append("## Rebuild and verify")
        tech.append("The indexed STL comes from the standalone OpenSCAD source. "
                    "The fit report checks that STL against the reference models. "
                    "STEP uses the same dimensions and an independent solid representation.")
        tech.append("Run `python action_make_all.py` at the repository root to repopulate the record, "
                    "rebuild the solid and regenerate the views. "
                    "[Hole centres and checks](geometry.json) use millimetres from the centre of the wall face.")
        tech.append(f'From the repository root, rebuild this design and its views with\n\n'
                    f'```powershell\npython -c "import action_make_all as a; a.main(filter=\'{folder.name}\', run_3mf=False)"\n'
                    'python working_3mf.py --slice\npython action_generate_readmes.py\n```')
        tech.append("## Reference models and fit evidence")
        ref = data.get("tool_reference", {})
        if ref.get("source"):
            tech.append(f"[OOMP Tools source]({ref['source']}) · {plain(ref.get('evidence', ''))}")
        if "fit" in report:
            fit = report["fit"]
            tech.append(f"The sweep uses a {fit['insertion_lift_mm']} mm lift and a straight slide, then lowers the tool. "
                        f"The extra contact probe reached {', '.join(fit['probe_contacts'])}. {fit['scope']}")
            if "forward_probe_mm" in fit:
                tech.append(f"Pulling the model forward {fit['forward_probe_mm']} mm at its seated height "
                            "brings the casing into both front lips. The ramps allow lift-out.")
        if "fits" in report:
            from part_details import ordered_references
            if data.get("style") == "battery_pack":
                primary = data["primary_reference"]
                ref = data["tool_references"][primary]
                rise = h/2 - data["seat_y_mm"]
                human.append(f"Designed around the {ref['capacity_ah']} Ah {primary.upper()}. "
                             f"The guides are {data['guide_width_mm']} mm apart and rise only {rise:g} mm above the ledges. "
                             f"All {len(report['fits'])} pack models below share an estimated slide profile. "
                             "These are digital fit checks. Confirm that the plastic bears on both ledges and the terminals stay clear.")
                tech.append(plain(data["design_basis"]["trial"]))
                tech.append(plain(data["design_basis"]["support_check"]))
            else:
                human.append(f"The {data['max_shoe_mm']+2*data['side_clearance_mm']:g} mm guide spacing is for "
                             f"bases measuring {data['min_shoe_mm']}–{data['max_shoe_mm']} mm across. "
                             "The shape where the grip meets the base also matters. The following fits are digital trials.")
            views = []
            for i, (key, item) in enumerate(ordered_references(data)):
                suffix = "_" + key if i else ""
                views.append((key.upper(), f"three_d_model/render_loaded{suffix}.png"))
                fit = report["fits"][key]
                url = f"https://github.com/oomlout/oomp_tool_version_5/blob/main/config/part_details/{item['id']}/working.yaml"
                tech.append(f"[{key.upper()}]({url}) · {plain(item['evidence'])} "
                            f"The model cleared a {fit['insertion_lift_mm']} mm lift and slide. "
                            f"The probe reached {', '.join(fit['probe_contacts'])} on both sides.")
            human.append(links(folder, views))
        references = data["tool_references"].values() if data.get("tool_references") else [ref]
        for item in references:
            if item.get("model_file"):
                model = item["model_file"]
                tech.append(f"[{model}](../../config/part_details/{folder.name}/{model}) · SHA-256 `{item['model_sha256']}`")
    if (norm/"oomp/interface.step").is_file():
        human.append("This model shows the board outline and headers only. Verify the mounting pattern and pinout on a sample before use.")
    if hero and not hero_shown:
        human.append(f"[![AI-generated view of {title}]({hero})]({hero})")
    if (folder/"pieces.json").is_file():
        # The OOBB environment also supplies an unrelated "components" package.
        profile_modules = str(ROOT / "components/print_profiles")
        if profile_modules not in sys.path:
            sys.path.insert(0, profile_modules)
        from print_project_readmes import render_part_print_summary
        human.append("## Parts")
        human.append("[Complete print](3dpr.stl) · [OpenSCAD](3dpr.scad) · [Indexed piece records](pieces.json)")
        for piece in json.loads((folder/"pieces.json").read_bytes()):
            leaf = piece["folder"]
            alpha = piece["links"]["a"]
            human.append(f'[<img src="{leaf}/3dpr.png" alt="{title}" width="240">]({leaf}/)\n\n'
                         f'Plate {piece["plate"]} · 1 × [{plain(piece["name"])}]({leaf}/) · '
                         f'[{alpha.removeprefix("https://")}]({alpha}) · '
                         f'[STL]({leaf}/3dpr.stl) · [OpenSCAD]({leaf}/3dpr.scad)')
            from working_printed_pieces import piece_readme
            piece_readme(folder/leaf, piece)
        human.append(render_part_print_summary(folder, folder, folder.parents[1]))
    for group in (
        [("Print A4", pres+"board_reference.pdf"), ("Full reference", pres+"contact_sheet.pdf"),
         ("Dimensions", pres+"images/dimensions_a4.pdf"), ("Pin map", pres+"pinout.csv"),
         ("Components", pres+"bom.csv")],
        [("Bare STEP", cad+"bare.step"), ("Header STEP", cad+"interface.step"),
         ("KiCad project", cad+"working.kicad_pro"), ("PCB", cad+"working.kicad_pcb"),
         ("Schematic", cad+"working.kicad_sch"), ("Package notes", prefix+"README.md")],
        [("STEP", "true.step"), ("STL", "3dpr.stl"), ("OpenSCAD", "3dpr.scad"), ("Drawing", "working.svg")],
        [("Print STEP", "3dpr.step"), ("Empty cradle", "three_d_model/render.png"),
         ("Front view", "three_d_model/render_front.png"), ("OOMP label", "label_oomp.svg")],
    ):
        if holder and group[0][0] == "STEP":
            continue
        human.append(links(folder, group))
    if holder:
        human.extend([metadata(folder), "## Assembly",
                      "1. Print one holder with the flat back on the bed.\n"
                      "2. Mount through the four outer M6 corners. Check the bore depths above before choosing screws.\n"
                      "3. Follow the loading direction in [Summary](#summary).\n"
                      "4. Verify fit, balance and retention with your equipment. Physical load capacity is untested."])
        if (folder/"assembly.scad").is_file():
            human.append(links(folder, [("Together with the tool", "assembly.scad"),
                                        ("Exploded view", "exploded.scad")]))
            selectors = (" Choose a model with `reference`." if data.get("tool_references") else "")
            human.append("Open either standalone file in OpenSCAD. Move `separation` from 0 to 100 "
                         "to see how the tool comes out." + selectors + " Use `3dpr.scad` for printing.")
            tech.append("Rebuild both views with `python working_assembly.py` after a SCAD build. "
                        "The embedded holder is the print source. The reference meshes use the tested GLB transforms.")
    if norm.is_dir():
        tech.extend(["## Source and build",
                     links(folder, [("Manifest", prefix+"original/source_manifest.yaml"),
                                    ("Original PCB", prefix+"original/working.kicad_pcb"),
                                    ("Converted PCB", prefix+"original_converted/working.kicad_pcb"),
                                    ("OOMP project", cad+"working.kicad_pro"),
                                    ("Matches", cad+"matches.json"), ("Footprint table", cad+"fp-lib-table"),
                                    ("Library licence", cad+"libraries/LICENSE.md")])])
        manifest = norm/"original/source_manifest.yaml"
        if manifest.is_file():
            record = yaml.safe_load(manifest.read_bytes()) or {}
            if record.get("origin"):
                tech.append("Source origin — "+plain(record["origin"])+". "+plain(record.get("scope","")))
        if (folder.parents[1]/"action_generate_breakout.py").is_file():
            tech.append(f"Rebuild from the repository root with `py -3.12 action_generate_breakout.py {folder.name}`.")
        tech.append("## Evidence and checks")
        for key in ("identity_evidence","geometry_evidence","coordinate_system"):
            if data.get(key):
                tech.append(plain(data[key]))
        for group, keys in (("interface", ("numbering","orientation","row_order")),
                            ("electronics", ("placement_assumption","matching_notes","unknowns"))):
            details = data.get(group) or {}
            tech.append(" ".join(plain(details[k]) for k in keys if details.get(k)))
        tech.append(links(folder, [("Pin numbers and local pads", pres+"pinout.csv"),
                                   ("Component evidence", pres+"bom.csv"),
                                   ("Board checks", cad+"working.kicad.drc"),
                                   ("Electrical checks", cad+"working.kicad.erc")]))
        pending = [key for key in ("board_revision","measurements","component_review","connections",
                                    "continuity_review","pinout_review","schematic_review","verification")
                   if key in data and not data[key]]
        if pending:
            tech.append("Still open in the source record — " + ", ".join(f"`{k}`" for k in pending) + ".")
    elif holder:
        tech.extend(["## Open checks", plain(data["fit"]["notes"]),
                     f"Material proposal — {plain(data['fit']['material'])}. The supplied 3MF uses the shared PLA profile. "
                     "Record measurements and print results in the source definition."])
    else:
        tech.append("Check dimensions, units and CAD options in the definition. Record measured values and assumptions separately.")
    for name, sections in [("README.md", human), ("README_AI.md", tech)]:
        update(folder/name, "\n\n".join(s for s in sections if s))
    return title, hero


def thumbnail(source, destination, size):
    destination.parent.mkdir(exist_ok=True, parents=True)
    with Image.open(source) as image:
        image.thumbnail(size, Image.Resampling.LANCZOS)
        image.convert("RGB").save(destination, quality=92, optimize=True)


def landing_page(root, entries):
    profile_modules = str(ROOT / "components/print_profiles")
    if profile_modules not in sys.path:
        sys.path.insert(0, profile_modules)
    from print_project_readmes import catalogue_readme
    body = ["# OOBB cordless tool holders", NOTICE, "## Summary",
            "These single-piece wall holders store DeWalt cordless drills, impact drivers and XR batteries "
            "alongside the GGEEBOOD FK-XBJ trim router. Choose a full or compact cradle, then print it from "
            "the supplied STL or 3MF. Each design also includes STEP and editable OpenSCAD files.",
            "The [OOBB project](https://github.com/oomlout/oomlout_oobb_version_5) supplies the mounting grid. "
            "The tool and battery models come from [OOMP Tools](https://github.com/oomlout/oomp_tool_version_5)."]
    workshop = root / "presentation/images/workshop.png"
    photo = main_image_markdown(root=root, alt="Workshop photo of the cordless tool holders")
    if photo:
        body.append(photo)
    if workshop.is_file():
        preview = root / "presentation/images/thumbnails/workshop.jpg"
        thumbnail(workshop, preview, (960, 600))
        if not photo:
            body.append("[![AI-generated CAD render of loaded tool and battery holders above a workbench]"
                        "(presentation/images/thumbnails/workshop.jpg)](presentation/images/workshop.png)")
        body.append(links(root, [("Full workshop render", "presentation/images/workshop.png"),
                                 ("Editable Blender scene", "presentation/scenes/workshop.blend"),
                                 ("Scene layout", "config/workshop.yaml")]))
    body.extend([ORIGIN, "## Details"])
    nav = discovery(root / "navigation_oobb")
    if (nav/"README.md").is_file():
        body.append(f"**[Browse {len(entries)} holders by mounting style]({relative(nav, root)}/)** · "
                    "[AI guide and rebuild commands](README_AI.md) · [Source definitions](config/part_details/)")
    body.extend(["Width and height use 15 mm OOBB units. Subtract 1 mm from each overall span for the "
                 "finished wall face. Depth is the projection from the wall in millimetres.",
                 "## Parts",
                 "Choose **side on** to keep the DCD778 chuck or DCF85M bit holder parallel to the wall. "
                 "Choose **back to wall** for a DCF85M pointing out into the room.",
                 "**Battery base** supports a bare XR tool upside down or the router upright by its empty shoe. "
                 "**Battery pack** supports a loose XR pack with its contacts down."])
    if entries:
        selection = yaml.safe_load((root / "config/workshop.yaml").read_bytes()) if (root / "config/workshop.yaml").exists() else {}
        example = next((item["part"] for item in selection.get("wall", [])), None)
        folder, title, hero = next((entry for entry in entries if entry[0].name == example), entries[0])
        rel = relative(folder, root) + "/"
        if hero and hero.startswith("three_d_model/") and (folder/hero).is_file():
            thumb = folder / "three_d_model/thumbnail.jpg"
            thumbnail(folder/hero, thumb, (420, 420))
            body.append(f"[![AI-generated CAD view of {title}]({rel}three_d_model/thumbnail.jpg)]({rel})")
        body.append(f"[{title}]({rel})")
    else:
        body.append("No parts have been generated yet.")
    if (root/"output/main/plates.yaml").is_file():
        output = root / "output/main"
        index = yaml.safe_load((output/"plates.yaml").read_bytes())
        volumes = []
        for volume in index["files"]:
            plates = volume["plates"]
            first, last = plates[0]["catalogue_plate"], plates[-1]["catalogue_plate"]
            volumes.append((f"Plates {first}–{last}", "output/main/"+volume["file"]))
        guide = output / "README.md"
        old = guide.read_text(encoding="utf8") if guide.is_file() else ""
        new = catalogue_readme(index, folder=output, repo_root=root, existing=old)
        if old != new:
            guide.write_text(new, encoding="utf8", newline="\n")
        body.extend(["## 3D Print", "[Print project folder](output/main/) · [Plate guide](output/main/README.md) · "
                     + links(root, volumes)])
    body.extend(["## Assembly", "Print one holder with the flat back on the bed. The supplied 3MF projects use PLA. "
                 "Mount through the four M6 corners. The compact side-on DCD778 needs a short screw through its "
                 "6 mm back at the upper right to clear the chuck.",
                 "Open the **Together** or **Exploded** SCAD view in a part folder to see how the tool comes out. "
                 "Move `separation` from 0 to 100. Physical fit, balance, retention and load capacity remain untested."])
    return "\n\n".join(body)


def generate(root=ROOT, only=None, refresh_navigation=True):
    entries = []
    sources = []
    for path in sorted((root/"parts").glob("*/working.yaml")):
        folder = path.parent
        source = root/"config/part_details"/folder.name/"working.yaml"
        if not source.is_file() and not (folder/"oomp_normalized").is_dir():
            continue
        data = yaml.safe_load((source if source.is_file() else path).read_bytes())
        sources.append((folder, source, data))
    # Refuse malformed markers before changing any published page.
    landing = root / "README.md"
    prior_text(landing)
    prior_text(root/"README_AI.md")
    for folder, _, _ in sources:
        for page in [folder/"README.md", folder/"README_AI.md", *folder.glob("part_*/README*.md")]:
            prior_text(page)
    if refresh_navigation and any(d.get("oobb_type") == "holder_tool_cordless" for _, _, d in sources):
        import working_navigation
        working_navigation.main(root=root, filter=only or "")
    for folder, source, data in sources:
        if only is None or folder.name == only:
            title, hero = part_pages(folder, source, data)
        else:
            title = plain(data.get("title") or folder.name.replace("_"," "))
            hero = ("three_d_model/render_loaded.png" if data.get("oobb_type") == "holder_tool_cordless"
                    else "oomp_normalized/presentation/contact_sheet.png")
        if (folder/"README.md").is_file():
            entries.append((folder, title, hero))
    if landing.exists() or (root / "config/workshop.yaml").exists():
        update(landing, landing_page(root, entries))
    if (root/"config/workshop.yaml").is_file():
        rows = ["## Design lookup", "", "Start with the AI guide for the affected holder. Each guide links its definition, "
                "checked models, generation commands and physical tests still needed.", "",
                "| Design and AI guide | Source | Digital checks |", "| --- | --- | --- |"]
        for folder, title, _ in entries:
            prefix = relative(folder, root)
            name = title.replace("|", "&#124;")
            rows.append(f"| [{name}]({prefix}/README_AI.md) | [YAML](config/part_details/{folder.name}/working.yaml) "
                        f"| [Fit report]({prefix}/geometry.json) |")
        update(root/"README_AI.md", "\n".join(rows))


if __name__ == "__main__":
    generate()
