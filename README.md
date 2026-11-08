# Current revision: v0.4 — floor-assembled boxes

Start with output/v04/Cabinet_Render_v04.png, Cabinet_Inside_v04.png and
Cabinet_Raising_v04.png. These are rendered from CAD solids, not generated imagery.
Cabinet_v04.step preserves separate named parts. Sources: design_v04/build.py and
parameters.json. Python requires CadQuery, VTK (9.5 with EGL for headless rendering)
and Pillow. Example: python design_v04/build.py. DejaVu fonts are used at Linux paths.

2300 mm boxes, no separate plinth, 980 mm carcasses with 2 mm gap and 18 mm doors
(total depth 1000 mm). Ceiling 2550 mm; painted upper infill fitted after raising.
Adjacent boxes use separate 18 mm sides (36 mm total). Open wardrobe is west-facing,
fronts face south (-Y); view reflects this updated coordinate convention.

Assemble and brace each bare box lying on its back, raise separately, level and
secure before fitting shelves, doors and infill. Bare rectangular box peak is
2500.08 mm (49.92 mm theoretical clearance); at full 1000 mm depth peak is
2507.99 mm (42.01 mm clearance). This assumes a level floor and flat ceiling;
packing, feet, protrusions and irregularities reduce clearance. Each module,
including the wardrobe and tapered end, needs its own handling check. No lift
weights, screws, hinges, load ratings or production machining are approved.
Door clearances and final floor packing also remain to be resolved.

Ceiling height and perpendicular offsets (900/1000 mm to inner/outer door trim)
are user measurements. The 4500 mm overall width, 800 mm modules, 1000 mm alcove,
and 600 mm angled-end setback are still illustrative. Colours are a design study,
not a finish sample. Earlier construction PDFs and renders below are historical.

Git tag v0.4 records this revision; history.bundle preserves all versions.

---

# Aktuel revision: konstruktionseksempler v0.3

Start med `output/Cabinet_Construction.pdf` (6 sider). Den viser:
- A: selvstændige skabskasser, samlet og adskilt, på en fælles oprettet sokkel.
- B: fælles skillevægge som alternativ med færre plader.
- Forboret skruesamling og hylde på bærelister som konstruktionsprincipper.
- Garderoben med adgang fra entréen i venstre/vestlige ende, bøjlestang på tværs
  og to skrå skohylder med stopkant.
- Den skrå højre ende og en leverancebeskrivelse til værksted/montør.

## CAD og genopbygning

`construction/parameters.json` og `construction/build_construction.py` er de
aktuelle parametriske konstruktionseksempler. Installér Python-pakkerne i
`requirements.txt`, Inkscape (på PATH) og DejaVu Sans-skrifterne. Scriptet bruger
Linux-fontstien `/usr/share/fonts/truetype/dejavu/`; tilpas den ved andre systemer.
Kør fra projektmappen: `python construction/build_construction.py`.

STEP-filer med separate navngivne dele ligger i `output/construction/`.
`Cabinet_Construction_v03.step` viser helheden; de øvrige filer viser hver sit
samleprincip. STEP kan importeres i almindelige CAD-programmer, mens ændringer
med versionshistorik foretages i Python/JSON-kilderne. SVG/PNG er afledte visninger.
Den korrekte orienteringsplan fra v0.2 ligger i `output/Cabinet_Layout.png`.

## Eksempelmål, ikke produktionsgrundlag

Rummet er endnu ikke opmålt. De viste mål er kun til at forklare konstruktionen.
Modulet er 800 mm bredt med 982 mm korpusdybde, 1980 mm hovedkasse, 400 mm
overskab og 90 mm sokkel. Garderobens og den skrå endes mål er også antagelser.
CSV-filen er en oversigt over eksempelgeometri, IKKE en godkendt skæreliste.

Der er ikke specificeret eller verificeret boreplan, konkrete beslag/skruer,
hyldelast/nedbøjning, lågestabilitet, vægfastgørelse, dørfrigang eller præcis
materialeopbygning. Før bestilling skal målene og detaljerne færdiggøres med
værkstedet; der er ikke tegnet en udførelsesplan for flytning af lejlighedens dør.

## Versionshistorik

Git-tag v0.3 indeholder konstruktionseksemplerne; v0.1 og v0.2 er bevaret.
`history.bundle` indeholder den transportable Git-historik. Genskab den med
`git clone history.bundle cabinet`, og regenerér output med scripts, eller
kopiér de medfølgende outputfiler ind i klonen. Der er ingen GitHub-remote.

---

# Historical orientation study v0.2

The current design intent is shown by `revisions/layout_v02.py` and its JSON
parameters. Run that script to regenerate the corrected schematic plan.
The wardrobe is accessed from the entrance hall on the WEST end of the cabinet.
Shoes and jackets are on the cabinet end partition, facing west. The main
cupboard doors face SOUTH into the large room. The right-hand end follows a
sloping wall. Its precise geometry and both doorway positions remain unmeasured.

**The v0.1 3D model, STEP and booklet below are historical and superseded in
orientation. They are retained only for history; use the v0.3 construction model above.** They must not be treated
as the current arrangement. No door-opening angle or door size is verified.
The new plan deliberately has no dimension callouts; its numerical parameters
only lay out the explanatory drawing and do not represent measured dimensions.

The Git history preserves v0.1 and v0.2; the archive includes a portable bundle.

---

## Historical v0.1 notes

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
