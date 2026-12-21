"""Refresh the two landing pages for each built part without running CAD tools."""
from hashlib import sha256
from html import escape
import json
from pathlib import Path
from urllib.parse import quote

import yaml

ROOT = Path(__file__).resolve().parent
START = "<!-- oomp:readme:start -->"
END = "<!-- oomp:readme:end -->"
NOTICE = "AI-generated reference, made primarily for reuse with AI tools. Check the details against the physical part."


def update(path, body):
    """Only replace our generated block. Keep hand-written text outside it."""
    prior = path.read_text(encoding="utf-8") if path.exists() else ""
    block = f"{START}\n{body.strip()}\n{END}"
    if START in prior or END in prior:
        if prior.count(START) != 1 or prior.count(END) != 1 or prior.index(END) < prior.index(START):
            raise ValueError(f"Check README markers in {path}")
        text = prior.split(START)[0] + block + prior.split(END)[1]
    else:
        text = (prior.rstrip() + "\n\n" if prior else "") + block + "\n"
    if text != prior:
        path.write_text(text, encoding="utf-8")


def links(folder, entries):
    return " · ".join(f"[{label}]({quote(name)})" for label, name in entries
                       if (folder/name).is_file() and (folder/name).stat().st_size)


def plain(value):
    return escape(" ".join(str(value).split())).replace("[", "&#91;").replace("]", "&#93;")


def part_pages(folder, source, data):
    title = plain(data.get("title") or data.get("name_proper") or folder.name.replace("_", " ").capitalize())
    norm = folder/"oomp_normalized"
    prefix = "oomp_normalized/"
    pres = prefix+"presentation/"
    cad = prefix+"oomp/"
    hero = next((p for p in (pres+"contact_sheet.png", pres+"images/pcb_studio.png",
                              pres+"images/pcb_3d_populated.png", pres+"images/pcb_isometric.png",
                              "three_d_model/render_loaded.png", "three_d_model/render.png",
                              "true.png", "3dpr.png", "working.png") if (folder/p).is_file()), None)
    human = [f"# {title}", NOTICE, "[AI notes](README_AI.md) · [Project overview](../../README.md)"]
    tech = [f"# {title} · AI notes", f"Part ID `{folder.name}`",
            "[Part overview](README.md) · [Project workflow](../../README_AI.md)"]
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
    if data.get("variant"):
        human.append(plain(data["variant"]))
    if data.get("oobb_type") == "holder_tool_cordless" and (folder/"geometry.json").is_file():
        report = json.loads((folder/"geometry.json").read_text(encoding="utf-8"))
        w, h, d = report["size_mm"]
        counts = report["counts"]
        human.append(f"The wall face measures {w:g} × {h:g} mm on the {data['width']} × {data['height']} OOBB grid. "
                     f"The cradle projects {d} mm from the wall and has a {report['slot_mm']:g} mm slot. "
                     f"The grid has {counts['m6']} M6 and {counts['m3']} M3 holes.")
        if data.get("cover_diameter_mm"):
            full = [hole for hole in report["holes_mm"] if hole.get("depth_mm") == d]
            large = sum(hole["size"] == "m6" for hole in full)
            human.append(f"{large} M6 and {len(full)-large} M3 bores run the full {d} mm. "
                         f"The rest pass through the {data['plate_mm']} mm back only. "
                         f"A {data['cover_diameter_mm']} mm corner cover hides nearby M3 holes. "
                         "Leave that cover off when using those holes.")
            tech.append(plain(data["design_basis"]["cover_seats"]))
        human.append("Print with the flat back on the bed. Use the four outer M6 corners for mounting. "
                     "Check the fit and retention with your own " +
                     ("battery" if data.get("style") == "battery_pack" else "tool") + " before relying on the holder.")
        tech.append("Run `python action_make_all.py` at the repository root to repopulate the record, "
                    "rebuild the solid and regenerate the views. "
                    "[Hole centres and checks](geometry.json) use millimetres from the centre of the wall face.")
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
        tech.append(plain(data.get("fit", {}).get("notes", "")))
    if (norm/"oomp/interface.step").is_file():
        human.append("This model shows the board outline and headers only. Verify the mounting pattern and pinout on a sample before use.")
    if hero:
        human.append(f"[![AI-generated view of {title}]({hero})]({hero})")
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
        human.append(links(folder, group))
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
    else:
        tech.append("Check dimensions, units and CAD options in the definition. Record measured values and assumptions separately.")
    for name, sections in [("README.md", human), ("README_AI.md", tech)]:
        update(folder/name, "\n\n".join(s for s in sections if s))
    return title, hero


def generate(root=ROOT, only=None):
    entries = []
    for path in sorted((root/"parts").glob("*/working.yaml")):
        folder = path.parent
        source = root/"config/part_details"/folder.name/"working.yaml"
        if not source.is_file() and not (folder/"oomp_normalized").is_dir():
            continue
        data = yaml.safe_load((source if source.is_file() else path).read_bytes())
        if only is None or folder.name == only:
            title, hero = part_pages(folder, source, data)
        else:
            title = plain(data.get("title") or folder.name.replace("_"," "))
            hero = "oomp_normalized/presentation/contact_sheet.png"
        if (folder/"README.md").is_file():
            entries.append((folder, title, hero))
    landing = root/"README.md"
    if landing.is_file() and START in landing.read_text(encoding="utf-8"):
        overview = []
        for folder, title, hero in entries:
            rel = "parts/"+quote(folder.name)+"/"
            line = f"[{title}]({rel}README.md)"
            for label, name in (("STL", "3dpr.stl"), ("STEP", "3dpr.step"), ("Empty cradle", "three_d_model/render.png")):
                if (folder/name).is_file():
                    line += f" · [{label}]({rel}{name})"
            if (folder/"oomp_normalized/presentation/board_reference.pdf").is_file():
                line += f" · [Print A4]({rel}oomp_normalized/presentation/board_reference.pdf)"
            overview.append(line)
            if hero and (folder/hero).is_file():
                overview.append(f"[![AI-generated view of {title}]({rel}{hero})]({rel}README.md)")
        update(landing, "\n\n".join(overview) or "No parts have been generated yet.")


if __name__ == "__main__":
    generate()
