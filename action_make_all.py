"""Build the holder catalogue and any additional project-base part types."""
from pathlib import Path

from part_details import load_definitions

def main(**kwargs):
    kwargs["run_oomp_populate"] = True

    kwargs["run_oomp"] = True
    kwargs.setdefault("run_3mf", True)

    kwargs["run_action"] = True
    #kwargs["run_action"] = False

    kwargs["run_scad"] = True
    # True: native recipe; False: off; "working_scad": share SCAD definitions.
    kwargs.setdefault("run_solidcraft", "working_scad")

    kwargs["run_svg"] = True
    kwargs.setdefault("render_blender", True)

    kwargs["generate_stl"] = True

    # Rebuild native CAD and all selected exports from the recipe every run.
    kwargs["export_extras"] = kwargs.get("export_extras", True)  # STEP and PNG previews.
    kwargs["export_stl"] = kwargs.get("export_stl", True)
    kwargs["verify_solidcraft"] = kwargs.get("verify_solidcraft", False)

    # Holders use the normal SCAD route and have no extra SVG/legacy actions.
    definitions = load_definitions(Path.cwd())
    if definitions and all(p.get("oobb_type") == "holder_tool_cordless" for p in definitions):
        kwargs.update(run_solidcraft=False, run_action=False, run_svg=False)

    import working
    working.run(**kwargs)
    if kwargs["render_blender"] and kwargs.get("render_workshop", True):
        import working_workshop
        working_workshop.main(**kwargs)
    from helper._framework.discovery import ROOT
    from helper._framework.documentation import generate_documentation
    generate_documentation(ROOT)
    from action_generate_readmes import generate
    generate(ROOT, refresh_navigation=False)

if __name__ == '__main__':
    kwargs = {}
    main(**kwargs)
