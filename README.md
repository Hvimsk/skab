# Skab — 270 cm opbevaringsvæg

Parametrisk CadQuery-projekt til et indbygget krydsfinérskab med sidevendt
entrégarderobe og en oprejst cykel længst til højre. **Aktuel revision: v0.9.**
Ingen af de tre fordelinger eller en bestemt front er endeligt valgt.

v0.9 undersøger 65 og 70 cm cykelfag: med den uændrede cykelmodel er dybden
stadig begrænsningen. Lange trægreb med afrundede ender er tilføjet som nyt
visuelt studie efter brugerens reference. [Se resultat og forudsætninger](docs/width-and-handles-v09.md).

![Afrundede trægreb](deliverables/v09/Handles_Study_v09.png)

![Tre overflader og cykelstudie](deliverables/v08/Surface_Comparison_v08.png)

v0.8 undersøger natur-eg, mørk eg og valnød på v0.7's forslag A. En sort cykel
med racerstyr er modelleret efter brugerens foto som en **forenklet illustration**.
Kun styrets maksimale bredde på 500 mm og saddelhøjden på 980 mm er brugerens mål.
Øvrige cykelmål er antaget. Ved den viste vinkel på 10° rager modellen ca. 22 mm
ud over kassefronten. **Lågernes lukning og den faktiske cykels pasform er derfor
ikke verificeret.** De lukkede overfladestudier indeholder ikke cyklen.

## Se og rediger

- [Nærbillede af cyklen i et snit gennem højre fag](deliverables/v08/Bike_Closeup_v08.png)
- [Plan med cyklens foreløbige aftryk og fremspring](deliverables/v08/Bike_Plan_v08.png)
- [CAD med cykel, STEP i ZIP](deliverables/v08/Cabinet_Bicycle_STEP_v08.zip)
- [Overflader og færdige fronter uden egen lakering](docs/surfaces-v08.md)
- [Cykelmodellens antagelser og begrænsninger](docs/bicycle-v08.md)
- [v0.8-parametre: materialestudier og cykel](design_v08/parameters.json)
- [v0.7: tre fagfordelinger](deliverables/v07/Layout_Comparison_v07.png)
- [Målsatte planforslag](deliverables/v07/Plan_Comparison_v07.png)
- [Tre STEP-modeller i én ZIP](deliverables/v07/Cabinet_STEP_v07.zip)
- [Parametre: fagbredder, mål og alternativer](design_v07/parameters.json)
- [CAD-generator](design_v07/build.py)
- [Virkelige projekter til inspiration](docs/inspiration.md)
- [Mål, antagelser og næste opmåling](docs/design-decisions.md)
- [Tidligere revisionsnoter](docs/design-history.md)

## Fagfordelinger

Udvendige mål i cm, fra venstre mod højre. Garderobens åbning vender til venstre
mod entréen; den vises med en fast skærm mod rummet.

| Forslag | Garderobe | Opbevaring 1 | Opbevaring 2 | Cykel | I alt | Cykel: mellem sideplader før beslag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 60 | 85 | 65 | 60 | 270 | 56,4 |
| B | 60 | 100 | 50 | 60 | 270 | 56,4 |
| C | 60 | 80 | 65 | 65 | 270 | 61,4 |

A er første forslag til videre afprøvning. B undersøger en tydeligere forskel
mellem et bredt og et smalt fag. C giver cyklen 5 cm ekstra. Et bredt fag får to
låger; B's 50 cm fag får én. Cykelfaget har to låger uden en midterstolpe.

Den bekræftede maksimale styrbredde er 50 cm. Det er ikke nok til at fastlægge
cyklens samlede oprejste fodaftryk eller indføringsbane. En skrå placering kan
udnytte hjørneformen, men drejer også cyklens dybde ind i fagets bredde. Derfor er
cyklen i v0.8 indtegnet som et pladsstudie med tydelige antagelser.

## Byg modellen

```sh
python -m pip install -r requirements.txt
python design_v08/build.py
```

Det giver CAD med cykel som STEP og ZIP, seks materiale-renders, nærbillede,
plan, sammenligning og `validation.json` i `deliverables/v08/`.
`python design_v07/build.py` genskaber de tre tidligere fagfordelinger.
Renders bruger VTK; ved headless Linux kræves et fungerende EGL/OpenGL-miljø.
DejaVu Sans-skrifttyper forventes under `/usr/share/fonts/truetype/dejavu/`.
På andre systemer kan fontstierne ændres i CAD-generatoren og render-filen.

Alle CAD-solider valideres før eksport. Billederne kommer fra de samme solider;
træstruktur og farver er illustrative. Smalle lågefuger har en fin kantstreg
for at være læselige i sammenligningen. Planbilledet er en skematisk plan med de
samme parametre, ikke en bore- eller samlingstegning.

## Status for konstruktionen

2700 mm samlet bredde, 2300 mm kasser, 2550 mm loft, 980 mm kassedybde og
1000 mm til lågefront. 18 mm sider, 36 mm ved dobbelte modulskel, 9 mm bagplader.
De bare kasser samles på gulvet og rejses hver for sig. Låger, løse hylder og
topinddækning monteres bagefter. Topinddækningen males i vægfarven.

Højre baghjørne er en lokal afskæring på cirka 280 mm langs bagvæggen og 340 mm
ud fra den. Resten af højre side er lige. Alle nye alternativer følger dette.

Designstudie, ikke produktionsklar skæreliste. Endelig opmåling, hængsler,
åbningsmekanisme, løftehåndtering, fastgørelser, frontstabilitet og hyldelast er
ikke dimensioneret. Især B's brede hylder kræver vurdering af spænd og belastning.
Cykelholderen skal have en egnet bærende fastgørelse, ikke kun den 9 mm bagplade.

## Versionshistorik

De oprindelige syv kildekode-commits fra v0.1–v0.6 er importeret kronologisk i
GitHub-historikken. Commitbeskederne angiver de oprindelige SHA'er; GitHubs SHA'er
er nye. Det oprindelige Git-arkiv med tags er også bevaret i
[`archive/original-history-v01-v06.bundle`](archive/original-history-v01-v06.bundle).
Det kan åbnes separat med `git clone archive/original-history-v01-v06.bundle skab-history`.

De tidlige modeller har større bredde og en anden hjørnegeometri; v0.7 har
forrang. Nye ændringer samles fremover i dette repository.
