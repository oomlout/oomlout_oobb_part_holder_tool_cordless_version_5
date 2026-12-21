"""Generate OOBB directory navigation and byte-identical print leaves."""
from collections import defaultdict
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import os
import re
import shutil
from urllib.parse import quote

import yaml
from part_details import TAXONOMY, definition_id, load_definitions


def natural(token):
    chunks = re.split(r"(\d+(?:d\d+)?)", token)
    return tuple(Decimal(s.replace("d", ".")) if i % 2 else s for i, s in enumerate(chunks))


def relative(target, start):
    return quote(Path(os.path.relpath(target, start)).as_posix())


def discovery(base):
    """Skip the common prefix and go straight to a singleton design."""
    node = base
    while node.is_dir():
        record = node / "oomp_id.txt"
        if record.is_file():
            return base.parent / "parts" / record.read_text(encoding="utf8").strip()
        children = [p for p in node.iterdir() if p.is_dir()]
        if len(children) != 1:
            break
        node = children[0]
    return node


def metadata(folder):
    content = (folder / "working.yaml").read_text(encoding="utf8").rstrip()
    tick = chr(96)
    fence = tick * max([3] + [len(m)+1 for m in re.findall(r"`+", content)])
    return f"<details>\n<summary>Full OOMP metadata</summary>\n\n{fence}yaml\n{content}\n{fence}\n\n</details>"


def write(path, body):
    content = (body.rstrip()+"\n").encode("utf8")
    if not path.exists() or path.read_bytes() != content:
        path.write_bytes(content)


def main(**kwargs):
    root = Path(kwargs.get("root", Path.cwd()))
    base = root / "navigation_oobb"
    base.mkdir(exist_ok=True)
    branches = defaultdict(set)
    branches[base] = set()
    leaves, samples = {}, defaultdict(list)
    selected = kwargs.get("filter") or ""
    for source in load_definitions(root):
        if source.get("oobb_type") != "holder_tool_cordless":
            continue
        part_id = definition_id(source)
        folder = root / "parts" / part_id
        stl = folder / "3dpr.stl"
        if not stl.is_file() and selected not in part_id:
            continue
        record = yaml.safe_load((folder / "working.yaml").read_bytes())
        tokens = [str(record[key]) for key in TAXONOMY if record.get(key)]
        if "_".join(tokens) != part_id or any(not re.fullmatch("[a-z0-9_]+", t) for t in tokens):
            raise ValueError(f"Invalid taxonomy path for {part_id}")
        report = json.loads((folder / "geometry.json").read_bytes())
        if sha256(stl.read_bytes()).hexdigest() != report["stl_sha256"]:
            raise ValueError(f"Check the production STL for {part_id}")
        leaf = base
        for token in tokens:
            branches[leaf].add(token)
            leaf /= token
            samples[leaf].append(record["title"])
        leaves[leaf] = folder
        leaf.mkdir(exist_ok=True, parents=True)
        copy = leaf / stl.name
        if not copy.exists() or sha256(copy.read_bytes()).hexdigest() != report["stl_sha256"]:
            shutil.copyfile(stl, copy)
        write(leaf / "oomp_id.txt", part_id)
        rel = relative(folder, leaf)
        title = record["title"]
        w,h,d = report["size_mm"]
        body = [f"# {title}", "[Up](../) · " + f"[Part folder]({rel}/) · [AI guide]({rel}/README_AI.md) · [STL](3dpr.stl)",
                record["variant"], f"Wall face {w:g} × {h:g} mm · Projection {d:g} mm",
                f"OOMP ID `{part_id}`"]
        view = "three_d_model/render_loaded.png"
        if (folder/view).is_file():
            body.append(f"[![AI-generated view of {title}]({rel}/{view})]({rel}/)")
        body.append(metadata(folder))
        write(leaf / "README.md", "\n\n".join(body))
    for directory, options in branches.items():
        name = "OOBB cordless tool holders" if directory == base else directory.name.replace("_", " ").capitalize()
        rows = [f"# {name}", "", "[Up](../) · " + f"[Project AI guide]({relative(root/'README_AI.md', directory)})", ""]
        if not options:
            rows.append("No printable designs yet.")
        for token in sorted(options, key=lambda t: (natural(t), t)):
            child = directory / token
            label = token.replace("_", " ")
            titles = samples[child]
            description = titles[0] if len(titles) == 1 else f"{len(titles)} designs"
            target = relative(leaves.get(child, child), directory)
            rows.append(f"- [{label}]({target}/) · {description}")
        write(directory / "README.md", "\n".join(rows))


if __name__ == "__main__":
    main()
