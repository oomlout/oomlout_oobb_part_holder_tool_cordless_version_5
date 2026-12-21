# Part definitions

Keep paired `README.md` and `README_AI.md` files in the project root and generated part folders. Put the purpose, main image, AI origin and finished-file links in the short overview. Keep provenance, reproducible commands, assumptions and open checks in the AI guide. Link existing assets in `oomp_normalized/` directly when present. Run `python action_generate_readmes.py` for a documentation-only refresh and keep manual notes outside the generated markers.

Create and maintain one [source definition](config/part_details/README.md) per part in
`config/part_details/<oomp-id>/working.yaml`. Read it before starting work on that part.

- Whenever you discover or correct a part detail, update that YAML in the same task. Record dimensions, units, tolerances, hole centres, clearances, material, identifiers, references and any other inputs needed for later builds. Keep the evidence and any uncertainty with the values. Preserve unrelated fields and existing notes.
- Keep part-specific values in the definition. Pass them into reusable Python recipes, drawings, labels and helpers. Use the field names and units expected by the consumer. Check for existing `oobb_details` overrides before changing a dimension.
- Treat `parts_source/` and `parts/` as generated output. Never leave a discovery only in a generated file, a Python constant, a helper example, a research note or chat. The root `working_manual.yaml` is for older projects.
- Run `python working_oomp_populate.py` from the project root. Confirm that the new values reach `parts_source/<oomp-id>/working.yaml` and, for CAD, its `oobb_details`. Check the affected output when possible.

## Cordless holder workflow

Use the OOBB v5 base README_GUIDELINES.md and presentation/CATALOGUE_REFRESH.md for catalogue changes. Preserve notes outside the oobb-presentation markers. Link discovery choices to directories, terminal options to complete part folders and AI guides to their actual files. The README stage owns the short overview and project AI lookup, paired part and piece pages, workshop preview and plate links. Maintain the [workshop scene](presentation/) through its YAML layout and the working_workshop stage after CAD. Confirm the checked-in Blender file opens independently.

Follow the [holder schema](config/part_details/README.md#cordless-holders) and the OOBB v5 base project's PROJECT_WORKFLOW.md and PRINTED_PIECES.md. Declare each complete holder and its permanent indexed piece in `working_oomp_populate.get_parts`. Preserve separate width, height and depth taxonomy values. Require `run_scad: true` and the shared `working_scad.get_holder_tool_cordless` route. OpenSCAD owns the production STL. Keep fit checks, STEP, indexed pieces, print plates, Blender demonstrations and taxonomy navigation downstream of that build in Make All. Verify the installed files and tests after adding a definition.
