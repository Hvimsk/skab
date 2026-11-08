# v0.10 — én låge pr. fag og tre muligheder for cyklen

Brugerens nye mål er **1020 mm maksimal dybde i oprejst stilling**, begrænset
af sadlen, og **460 mm maksimal styrbredde**. Disse erstatter tidligere mål
i de nye studier. Cyklen er fortsat en forenklet model: hjuldiameter 710 mm,
akselafstand 1040 mm, pedaler 360 mm bredt og styrets højde er antaget.
Det gamle generatornavn `saddle_top_above_ground_mm` bruges internt til at
kalibrere den oprejste dybde; 1020 mm omtales ikke som en ny målt kørehøjde.

Et 1000 mm dybt skab har her 973 mm fra bagpladens inderside til den lukkede
låges inderside: 1000 − 9 mm bagplade − 18 mm låge. Derfor kan 1020 mm ikke
stå lige ind. Det smallere styr gør en skrå placering mere lovende, men
drejningen bruger mere bredde. 650 og 700 mm er udvendige fagbredder;
fri bredde mellem 18 mm sider er henholdsvis 614 og 664 mm før beslag.

## Tre muligheder

| Studie | Fagbredder fra venstre, mm | Cykelfagets dybde til låge | Princip |
| --- | --- | ---: | --- |
| A, lomme bag naboen | 600 / 750 / 700 / 650 | 1000 mm | Cykelkassen er 650 mm foran og 850 mm bagtil. |
| B, bredere fag | 600 / 700 / 550 / 850 | 1000 mm | En bredere kasse giver plads til større drejevinkel. |
| C, dybere fag | 600 / 750 / 700 / 650 | 1080 mm | Kun cykelfagets låge og kasse flytter frem. |

A er det mest interessante næste pladsforsøg, hvis en plan front og en lille
cykellåge prioriteres. Nabofagets kasse er 600 mm dyb, med bagkant 380 mm fra
bagvæggen. Cykelkassen får en 200 mm bred udvidelse ind bag naboen. Dens egen
18 mm tværplade ligger bag nabokassen, så der ikke er overlappende plader.
Den frie lomme har en indvendig kant ved 362 mm fra bagvæggen.

Den L-formede cykelkasse og den almindelige, kortere nabokasse er stadig
separate kasser. De kan principielt samles på gulvet og rejses enkeltvis;
L-kassen kræver L-formet top og bund samt en ekstra lodret returplade.
Samlinger og afstivning er endnu ikke detailprojekteret. B og C er enklere
kasseformer. Ingen mulighed er endeligt valgt.

## Fronter

Alle tre muligheder har **tre hele låger**, én pr. lukket skabsfag. Den
sidevendte entrégarderobe har fortsat en fast skærm mod rummet, uden greb.
Der er altså fire store træflader set forfra, men kun tre låger.
Lange, afrundede trægreb følger brugerens reference. Eg-farven er illustrativ.
Lågernes endelige tykkelse, vægt, stabilitet og hængsler er ikke valgt;
særligt B's 85 cm brede låge kræver en konkret leverandørs dimensionering.

## Hvad der faktisk er kontrolleret

- Samme uændrede 1020/460-cykelmodel bruges i alle tre alternativer.
- Den faktiske skrå bagvæg på 280 × 340 mm indgår, ikke kun en rektangulær kasse.
- Placeringen kontrolleres mod lukkede låger, sider, bagplade og returpladen.
- Alle CAD-solider er gyldige. B-rep-intersektioner kontrolleres mellem cykel
  og skabsdele, også dér hvor den konkave L-form gør en simpel bounding box
  utilstrækkelig. Resultaterne ligger i `deliverables/v10/fit_analysis.json`.
- Det lukkede render indeholder også cyklen bag lågen.
- Vinklerne 33°, 35° og 13,5° er modelplaceringer, ikke opmålte montagevinkler.

Der er **ikke** verificeret pasform på den virkelige cykel. Den stillestående
model indeholder ikke cykelholder, hængsler eller en indførings-/udtagningsbane.
Målene giver et godt grundlag for valg af princip, ikke for en endelig skæreliste.
Et almindeligt 70 cm fag på 100 cm dybde er i modellen helt på grænsen og
har ingen brugbar montage- eller betjeningstolerance.

Det næste praktiske forsøg bør være A: markér skabets indvendige grænser på
gulvet og efterlign returpladen med pap. Stil den faktiske cykel på højkant,
drej den, og prøv både slutpositionen og bevægelsen ind og ud gennem en åbning
på cirka 61,4 cm før beslag. En hjælper kan holde cyklen under forsøget.

## Ophæng som separat del af løsningen

En smal hjulholder/fastgørelse eller en løsning der kan dreje kan undersøges,
når den virkelige cykelposition er bestemt. Eksempelvis viser
[Steadyrack](https://eu.steadyrack.com/products/classic-road-bike-rack)
oprejst opbevaring med drejning. Det produkt er **ikke** indtegnet, valgt eller
bekræftet kompatibelt med skabet. Beslagets egen dybde og drejebane skal med,
og en holder ophæver ikke problemet med cyklens stillestående aftryk.
[Producentens monteringsvejledning](https://eu.steadyrack.com/pages/installation)
beskriver individuel placering og bærende montering. Kontrolleret 8. november 2026.
