# Current revision: v0.6 — corrected corner and reserved bicycle bay

Latest: output/v06/Cabinet_Bike_Bay_v06.png, Cabinet_Plan_v06.png and
Cabinet_v06.step. The corner is now a LOCAL rear-right cut: 280 mm along the
rear wall and 340 mm perpendicular outward, confirmed approximately by the user.
It no longer slopes across the full cabinet depth. Source: design_v06/build.py
and parameters.json; same rendering dependencies as v0.5.

The right-hand 700 mm outer bay is reserved for an upright bicycle, front wheel
up. Intermediate shelves are removed, with no centre door mullion. Nominal clear
width away from fittings is 664 mm and maximum carcass depth inside the 9 mm back
is 971 mm; the corner chamfer further reduces the rear space. No bicycle or rack
has been modelled yet. The supplied 980 mm saddle height is insufficient to prove
fit or the insertion/rotation path. Need actual upright bicycle height, maximum
projection/depth and handlebar/pedal width; then choose bay width and holder.
Any holder needs an appropriately designed load path to the wall/reinforcement,
not merely the thin back panel. Hinges, door opening and floor protection remain
unresolved. This remains a design study, not an order-ready cutting/drilling plan.

All four front concepts remain alternatives in v0.5. Plain A is used only as the
neutral v0.6 STEP facade, not a user-selected finish. Side-access wardrobe remains
600 mm outer length, 2700 mm total, 2300 mm box height, 2550 mm ceiling. Floor
assembly and separate painted head infill are unchanged. Tag v0.6 records revision.

---

# Current revision: v0.5 — 270 cm cabinet and four front studies

The latest comparison is output/v05/Cabinet_Front_Options_v05.png. Individual
renders Front_A_v05.png through Front_D_v05.png and the open view are alongside
four named STEP assemblies. Sources: design_v05/build.py, parameters.json and
render_functions.py. Run python design_v05/build.py with CadQuery, VTK 9.5
(headless EGL), NumPy and Pillow; DejaVu fonts are referenced at Linux paths.

User corrections: 2700 mm TOTAL length; wardrobe occupies a maximum 600 mm of
that length and opens west, perpendicular to the main fronts. It has 582 mm clear
from its open edge to its end panel. The 1000 mm overall cabinet depth is measured
perpendicular to the rear wall and is a different dimension. Coat rail runs along
that depth; illustrative 440 mm hangers demonstrate sleeve-out orientation.
Confirm clearance with actual hangers and bulky coats before ordering.

The remaining 2100 mm comprises three 700 mm boxes with six nominal 350 mm doors.
The last box follows the previous unmeasured right-wall taper (600 mm setback).
This taper is an illustrative placeholder, not an established room measurement.
2300 mm box height, 2550 mm ceiling, painted infill afterwards, and floor assembly
are retained. No separate plinth. 980 mm carcasses + 2 mm gap + 18 mm front depth
= 1000 mm to the door face; handles project farther and are fitted after raising.

A: plain wood doors. B: two-field framed appearance. C: olive-painted doors with
wood handles. D: wooden slats over a dark backing. These are APPEARANCE STUDIES:
the door layer thicknesses, fastening, stabilisation, hinge support and weights
are not approved production specifications. Wood grain is a procedural render
texture, not a sample of a chosen species or finish. Wardrobe screen remains wood
in every variant. Doors and that screen are hidden in the open view only.

All CAD solids are validated on export. Render camera and lighting are identical
across variants. Tag v0.5 and history.bundle preserve the design history. Earlier
versions below, especially their larger overall width, are superseded.

---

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
