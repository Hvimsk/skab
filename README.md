# Entrance cabinet - concept v0.1

First design study based on the user's two room sketches and clarified intent:
- Relocate the angled entrance to the left wall below the cabinet.
- Keep an open jacket/shoe alcove at the entrance, separate from closed cupboards.
- Let the entrance door swing towards/into that alcove; no cupboard fronts there.
- Use plywood and repeatable modules suitable for cut-panel assembly and DIY work.

## Provisional dimensions (millimetres)
4500 overall width, 2500 ceiling height, 1000 depth; 1000-wide open alcove and
four 875-wide cupboard modules. 18 mm plywood is a modelling assumption,
not a verified material specification. All parameters live in parameters.json.

The illustrated 850 mm entrance leaf and 120-degree swing are a proposed
arrangement only. Actual opening, hinge position, frame stops, door thickness,
handle and clothing projection must be measured before checking clearance.
No doorway relocation construction work is specified by this model.

## Rebuild
Install Python dependencies from requirements.txt, then run `python build.py`.
Outputs include a STEP assembly, model-based preview, floor plan, elevation,
and a two-page PDF. The JSON parts export is geometry data, NOT a cutting list.

The model uses x left-to-right, y from the back wall into the room, z upwards.
The preview uses flat colours rather than photorealistic wood textures.
Hooks and handles in the elevation are symbols, not manufactured hardware.

## Version control
The source is a local Git repository with a v0.1 commit and tag. `history.bundle`
is a portable backup; restore it with `git clone history.bundle cabinet`.
Subsequent revisions should modify parameters/source and commit after review.
There is no GitHub remote yet.

## Next revision
Confirm measured wall width and ceiling height, proposed door opening and hinge
position, preferred alcove width, and storage requirements for each module.
Then resolve wall fitting allowances, levelling, module assembly/access, panel
material/grade, finish, hinges, door stability, shelving loads and fixing method.

This is a layout model. It is not fabrication-ready and is not dimensioned for
cutting, drilling, joinery, wall anchoring or ordering hardware.
