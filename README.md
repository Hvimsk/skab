# Skab — 270 cm opbevaringsvæg

**Ny agent: læs [HANDOFF.md](HANDOFF.md) først.** Den samler mål, valg,
antagelser, åbne spørgsmål og instruktioner til at genskabe CAD.

**Seneste præcisering:** Slankere væglægter og forbindelser bagtil, skjult af
bagpladen; den forreste stolpe ønskes fjernet. [Se den nye retning](docs/rear-fixings-refinement.md).
Dette er endnu ikke ændret i CAD-principskitsen.

**Konstruktionsbaggrund:** Brugeren foreslår et træskelet bygget
stående på stedet. [Se forslaget og afklaringerne](docs/frame-construction-proposal.md).
Det nye [CAD-principudsnit](deliverables/construction_v12/Back_Panel_Construction_v12.png)
viser sokkel, stolper og bagplademontage indefra. [Detaljenoter](docs/back-panel-and-plinth-v12.md).
Hele skabet nedenfor er stadig v0.11; skelettet er endnu ikke indarbejdet i cykelmodellen.

Parametrisk CadQuery-projekt med sidevendt entrégarderobe og en oprejst cykel
længst til højre. **Aktuel revision: v0.11.** Løsningen med cykellomme bag naboskabet er valgt.

Nyeste cykelmål: **102 cm maksimal dybde, når cyklen står på højkant, og 46 cm
styrbredde**. Fronten har nu **én hel låge pr. lukket fag**: tre låger samt
entrégarderobens faste skærm. Mål og lågeinddeling fra v0.8/v0.9 er historiske.


Nabokassen er nu **50 cm dyb i stedet for 60 cm**, så cykellommen får 10 cm
mere plads i dybden, og lommen er udvidet 5 cm til siden bag naboskabet.
Brugerens 16 cm pedaludhæng fra stellets side er
indarbejdet med en foreløbig stelbredde; fronten og cyklens placering er bevaret.

![Mere plads ved pedalen](deliverables/v11/Pedal_Clearance_Plan_v11.png)

- [v0.11: CAD-model, STEP i ZIP](deliverables/v11/Cabinet_STEP_v11.zip)
- [Snit gennem den større cykellomme](deliverables/v11/Bicycle_Pocket_v11.png)
- [Mål og antagelser](design_v11/parameters.json)
- [CAD-generator v0.11](design_v11/build.py)
- [Kontrol af pedalafstand og kollisioner](deliverables/v11/validation.json)
- [Ændringen og køb af skinner/trækasser til senere skuffer](docs/pedals-and-future-drawers-v11.md)

Skuffer er endnu ikke indbygget. Muligheden for indvendige skuffer bag de hele
låger skal med i valget af hængsler og hyldemontering. Statisk modelpasform er
kontrolleret; indføringsbane, ophæng og hele pedalrotationen er ikke verificeret.

![Tre cykelløsninger i plan](deliverables/v10/Bicycle_Options_Plan_v10.png)

![Én låge pr. fag](deliverables/v10/Cabinet_One_Door_Per_Bay_v10.png)

## Tidligere sammenligning i v0.10

| Forslag | Fordeling, cm | Cykeldybde | Ændring |
| --- | --- | ---: | --- |
| A (v0.10) | 60 / 75 / 70 / 65 | 100 cm | Cykelfaget låner 20 cm bredde bag naboen; nabodybden er nu ændret til 50 cm i v0.11. |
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

`python construction_v12/build.py` genskaber det isolerede samlingsprincip.


```sh
python -m pip install -r requirements.txt
python design_v11/build.py
```

Det giver den valgte CAD-assembly, en STEP-ZIP, to billeder og kontrolresultater i
`deliverables/v11/`. `python design_v10/build.py` genskaber sammenligningen. Soliderne er CadQuery-geometri; billederne er VTK-renders
og planprojektioner af samme geometri. Farver og træstruktur er illustrative.
VTK kræver et fungerende OpenGL/EGL-miljø. DejaVu Sans forventes under
`/usr/share/fonts/truetype/dejavu/`.

## Konstruktion i den eksisterende v0.11-model

2700 mm samlet bredde, 2300 mm kasser, 2550 mm loft, 18 mm sider, 36 mm ved
almindelige dobbelte modulskel og 9 mm bagplader. Kassedybden er som udgangspunkt
980 mm, 1000 mm til lågefront; C afviger lokalt ved cyklen. Højre baghjørne
skæres af 280 mm langs bagvæggen og 340 mm ud fra den.

Den tidligere plan var at samle kasserne på gulvet og rejse dem hver for sig.
Det nye skeletforslag ovenfor erstatter denne retning, men er endnu ikke modelleret. Låger, løse hylder og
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
Tidligere mål og valg er bevaret som historik; **v0.11 har forrang**.
