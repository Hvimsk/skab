# Skab — 270 cm opbevaringsvæg

Parametrisk CadQuery-projekt med sidevendt entrégarderobe og en oprejst cykel
længst til højre. **Aktuel revision: v0.10.** Ingen af alternativerne er endeligt valgt.

Nyeste cykelmål: **102 cm maksimal dybde, når cyklen står på højkant, og 46 cm
styrbredde**. Fronten har nu **én hel låge pr. lukket fag**: tre låger samt
entrégarderobens faste skærm. Mål og lågeinddeling fra v0.8/v0.9 er historiske.

![Tre cykelløsninger i plan](deliverables/v10/Bicycle_Options_Plan_v10.png)

![Én låge pr. fag](deliverables/v10/Cabinet_One_Door_Per_Bay_v10.png)

## Tre muligheder

| Forslag | Fordeling, cm | Cykeldybde | Ændring |
| --- | --- | ---: | --- |
| A | 60 / 75 / 70 / 65 | 100 cm | Cykelfaget låner 20 cm bredde bag et 60 cm dybt naboskab. |
| B | 60 / 70 / 55 / 85 | 100 cm | Bredere cykelfag og større drejevinkel. |
| C | 60 / 75 / 70 / 65 | 108 cm | Cykelfaget flytter 8 cm frem i rummet. |

Alle bredder og dybder er udvendige, dybder til lukket låge uden greb.
A undersøger en plan front med en lille cykellåge. B og C har enklere kasser.
Den samme forenklede cykelmodel passer statisk i alle tre; en virkelig cykel,
ophæng, hængsler og bevægelsen ind og ud er endnu ikke afprøvet.

## Se og rediger

- [Principper, konstruktion og kontrollernes begrænsninger](docs/bicycle-solutions-v10.md)
- [Snit gennem den L-formede cykelkasse](deliverables/v10/Bicycle_Pocket_Cutaway_v10.png)
- [Alle tre CAD-modeller, STEP i ZIP](deliverables/v10/Cabinet_Bicycle_Options_STEP_v10.zip)
- [Mål og alternativer](design_v10/parameters.json)
- [CAD-generator](design_v10/build.py)
- [Pladsberegninger og kontrol af solider](deliverables/v10/fit_analysis.json)
- [Overflader og færdige fronter uden egen lakering](docs/surfaces-v08.md)
- [Virkelige projekter til inspiration](docs/inspiration.md)

## Genskab modellen

```sh
python -m pip install -r requirements.txt
python design_v10/build.py
```

Det giver tre CAD-assemblies, en STEP-ZIP, tre billeder og beregninger i
`deliverables/v10/`. Soliderne er CadQuery-geometri; billederne er VTK-renders
og planprojektioner af samme geometri. Farver og træstruktur er illustrative.
VTK kræver et fungerende OpenGL/EGL-miljø. DejaVu Sans forventes under
`/usr/share/fonts/truetype/dejavu/`.

## Fælles konstruktion

2700 mm samlet bredde, 2300 mm kasser, 2550 mm loft, 18 mm sider, 36 mm ved
almindelige dobbelte modulskel og 9 mm bagplader. Kassedybden er som udgangspunkt
980 mm, 1000 mm til lågefront; C afviger lokalt ved cyklen. Højre baghjørne
skæres af 280 mm langs bagvæggen og 340 mm ud fra den.

Kasserne samles på gulvet og rejses hver for sig. Låger, løse hylder og
vægmalt topinddækning monteres bagefter. A's L-form kræver ekstra detaljer ved
returpladen; ingen revision er en produktionsklar skæreliste.

## Tidligere studier

- [v0.9: trægreb og tidligere cykelmål](docs/width-and-handles-v09.md)
- [v0.8: eg, mørk eg og valnød](deliverables/v08/Surface_Comparison_v08.png)
- [v0.7: tidligere fagfordelinger](deliverables/v07/Layout_Comparison_v07.png)
- [Tidlige revisionsnoter](docs/design-history.md)

De oprindelige v0.1–v0.6-commits er importeret kronologisk i GitHub. Det
oprindelige Git-arkiv med tags ligger også i
[`archive/original-history-v01-v06.bundle`](archive/original-history-v01-v06.bundle).
Tidligere mål og valg er bevaret som historik; **v0.10 har forrang**.
