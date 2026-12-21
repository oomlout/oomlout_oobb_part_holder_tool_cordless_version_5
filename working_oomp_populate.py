from pathlib import Path

import working_cad
from oomp_populate_helper import build_oomp_id, write_extras
from part_details import TAXONOMY, definition_id, load_definitions


def get_parts(**kwargs):
    """Declare one complete holder and its permanent print instance per definition."""
    source = kwargs["source"]
    width = kwargs.get("width", source["width"])
    height = kwargs.get("height", source["height"])
    depth = kwargs.get("depth", source["depth"])
    slot = kwargs.get("slot", 2)
    pieces = []
    pieces.append({
        "index": 1, "role": source["printed_role"], "name": source["title"],
        "source": "3dpr", "quantity": 1, "slot": slot, "plate": 1,
    })
    ddict_parts = []
    ddict_parts.append({
        **source,
        "taxonomy_1": "oobb", "taxonomy_2": "part", "taxonomy_3": "holder",
        "taxonomy_4": "tool", "taxonomy_5": "cordless", "taxonomy_6": source["style"],
        "taxonomy_7": f"{width}_width", "taxonomy_8": f"{height}_height",
        "taxonomy_9": f"{str(depth).replace('.', 'd')}_depth",
        "width": width, "height": height, "depth": depth,
        "oobb_type": "holder_tool_cordless", "oobb_name": "holder_tool_cordless",
        "run_scad": True, "run_solidcraft": False, "printed_pieces": pieces,
    })
    return ddict_parts


def main(**kwargs):
    parts = []
    for source in load_definitions(Path.cwd()):
        details = source.get("oobb_details", {})
        if not isinstance(details, dict):
            raise ValueError("oobb_details must be a mapping")
        if source.get("oobb_type") != "holder_tool_cordless":
            if (definition_id(source).startswith("oobb_part_holder_tool_cordless_")
                    or details.get("oobb_type") == "holder_tool_cordless"):
                raise ValueError("Set oobb_type: holder_tool_cordless on the source definition")
            parts.append(source)
            continue
        for record in get_parts(source=source):
            expected = build_oomp_id(dict(record))
            if expected != definition_id(source) or any(
                source.get(key) != record.get(key) or details.get(key, record.get(key)) != record.get(key)
                for key in TAXONOMY
            ):
                raise ValueError(f"Use the holder taxonomy and folder {expected}")
            for key in ("width", "height", "depth", "style", "run_scad", "run_solidcraft",
                        "oobb_type", "oobb_name", "printed_pieces"):
                if any(key in layer and layer[key] != record[key] for layer in (source, details)):
                    raise ValueError(f"{expected}: conflicting {key} in definition")
            parts.append(record)
    import working_oomp_populate_extra_detail
    working_oomp_populate_extra_detail.main(extras=parts)

    for part in parts:
        try:
            details = part.get("oobb_details", {})
            if not isinstance(details, dict):
                raise ValueError("oobb_details must be a mapping")
            if "oobb_type" in part or "oobb_type" in details:
                # Pass every project field through, including measurements added after intake.
                fields = {key: value for key, value in part.items() if key != "oobb_details"}
                details = {"run_scad": True, "run_solidcraft": False, **fields, **details}
                part["oobb_details"] = details
            working_cad.validate(details)
        except ValueError as exc:
            raise ValueError(f"{build_oomp_id(dict(part))}: {exc}") from exc

    write_extras(parts)


if __name__ == "__main__":
    main()
