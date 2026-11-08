# Skab — samlet overdragelse til næste agent

Opdateret 8. november 2026. Dette er en opsummering af projektets beslutninger,
mål, antagelser og åbne spørgsmål; ikke en ordret kopi af hele chatten.
Læs denne fil først. Brugerens nyere beskeder har altid forrang.

## 1. Aktuel status og næste opgave

**Nyeste korrektion, efter v0.12:** Brugeren ønsker slankere væglægter og vil
flytte/undvære stolpen ved forkanten, så de bageste fastgørelser kan skjules af
bagpladen. [Læs præciseringen](docs/rear-fixings-refinement.md). Dette er nyere
end principskitsen nedenfor og endnu ikke indtegnet. Arbejd mod bærende
pladeskillevægge understøttet af soklen og forbundet ved bagkant/top/bund;
regn ikke en tynd beklædningsplade som erstatning for frontstolpens funktion.
Bagpladen skjuler forbindelser bag sig, men ikke automatisk sine egne skruer.


Repo: **Hvimsk/skab**, branch **main**. Brugeren har udtrykkeligt tilladt, at
projektets kode, tegninger, noter og øvrigt materiale lægges her.

**Seneste samlede skabsgeometri er v0.11**, med større cykellomme bag naboen.
**Nyeste konstruktionsdetalje er construction_v12**: et isoleret principudsnit
med sokkel, stolper, top-/bundstykker og bagplade på lægter, monteret indefra.
Det er IKKE hele skabet ombygget til skelet, og cykelpasformen er ikke genberegnet.

Brugeren har nu præciseret:
- Soklen ønskes 40–50 mm høj, med plastikkiler UNDER soklen mod gulvet.
- Ovenpå ønskes en tynd krydsfinérplade som skabets bund. Tykkelse er ikke valgt.
- Væggen er ifølge brugeren MASSIVE MURSTEN. Gulvopbygningen er stadig ukendt.
- Røde markeringer viser stolper foran og stykker langs skillepladers top/bund.
  Se `references/user-frame-markup.png`; billedet er en konstruktionsreference,
  ikke en ny fordeling eller orientering af garderoben.
- Et bageste lodret stykke overvejes især som fastgørelse for bagplader.

Næste opgave er at udbrede skelettet til den accepterede geometri, fastlægge
bærende understøtning og forbindelser og genkontrollere cykel og låger.
En tynd bundplade kan ikke regnes som bærende hen over frie spænd under stolper.
Sokkelrammen og opklodsningen skal stå under de bærende dele.

Bagpladeforslaget er skruer fra INDERSIDEN ind i lægter ved bagvæggen. Alle
lægter skal have forsider i samme plan; pladekanter og samlinger understøttes.
Den blå lægte i detaljen er vist 30 mm dyb og bagpladen 9 mm; dette er
illustrationsmål, ikke en godkendt konstruktion. Et 30 mm fremrykket bagpanel
kan bruge cyklens frigang: tilføj ikke denne dybde til v0.11 uden ny kontrol.
Vist bund er 18 mm og sokkel 45 mm plus 8 mm symbolsk opklodsning. Ingen af
illustrationens fastgørelsesdimensioner er en indkøbs-/skrueplan.

Læs [konstruktionsnoten](docs/frame-construction-proposal.md) og
[bagplade/sokkel-noten](docs/back-panel-and-plinth-v12.md).

## 2. Formål og brugerpræferencer

- En indbygget opbevaringsvæg i en klassisk toværelses københavnerlejlighed.
- Varmt, inviterende og moderne udtryk. Brugeren er åben for mørke vægge og
  en hyggelig hulestemning med flere strategisk placerede lyskilder.
- Billig, praktisk konstruktion; krydsfinér indvendigt er fint. Brugeren vil
  gerne lave noget selv og eventuelt købe opskæring eller montage udefra.
- Brugeren er usikker på egen evne til at give rå krydsfinér en flot finish.
  Foretrækker nu en egetræsoverflade/finér eller lignende til fronter, gerne
  færdigbehandlet og med færdige kanter. Ingen konkret plade eller finish er købt.
- Inspiration fra Nordiska Kök og tidligere omtalt bolig i Nyhavn. Det præcise
  Nyhavn-projekt er ikke sikkert identificeret her; opfind ikke en reference.
- Én helhøj låge pr. lukket fag. IKKE to halve låger pr. fag.
- Lange, slanke trægreb med afrundede ender som i brugerens Nordiska Kök-foto.
- Ønsker versioneret CAD og iterative ændringer, ikke kun dekorative AI-billeder.

## 3. Mål og koordinater

Alle CAD-mål er i millimeter. X går fra venstre mod højre langs skabet.
Bagvæggen er y=0, skabsfronten vender mod negativ Y, gulvet er z=0.

| Forhold | Aktuel værdi | Status |
| --- | ---: | --- |
| Samlet længde langs væggen | ca. 2700 | Brugerens omtrentlige mål; erstatter tidlige 4–5 m |
| Loftshøjde | 2550 | Oplyst af bruger |
| Vinkelret ud fra bagvæg til gammel dørs inderkarm | ca. 900 | Bruger har bekræftet vinkelret måleretning |
| Til gammel dørs ydre karmkant | ca. 1000 | Arbejdsdybde, endelig opmåling mangler |
| Til lukket skabslåges yderside | 1000 | Valgt CAD-arbejdsmål, ekskl. greb |
| Kassedybde i v0.11 | 980 | 2 mm afstand + 18 mm låge giver 1000 |
| Kassehøjde i v0.11 | 2300 | Valgt af hensyn til tidligere rejsemetode; ikke nyt krav til skelet |
| Sider/top/bund i kassestudiet | 18 | Foreløbigt materiale |
| Bagplader | 9 | Foreløbigt materiale |
| Højre baghjørnes afskæring | 280 langs bagvæg × 340 ud fra væg | Brugeren har tilsluttet sig denne tolkning |

Afskæringen er lokal i HØJRE BAGHJØRNE; resten af højre side er lige.
Den må ikke spejlvendes eller behandles som en hel skrå sidevæg.

Fag fra venstre: **600 garderobe / 750 opbevaring / 700 opbevaring / 650 cykel**.
I kassestudiet er dette udvendige bredder og der er dobbelte 18 mm sider
(36 mm samlet) ved almindelige modulskel. Det er ikke et krav til skeletmodellen:
én delt skilleplade kan undersøges, men lægter/stolper optager også plads.

## 4. Entré og garderobe — orientering må ikke forbyttes

Den eksisterende dør står skråt ind i rummet. Den ønskes fjernet/flyttet, så
området ved den gamle skrå dør bliver en separat entrégarderobe.
Selve dørflytningen er ikke projekteret eller vurderet i dette CAD-projekt.

Garderoben er til VENSTRE og åbner mod entréen fra siden (negativ X), vinkelret
på de store skabslåger mod rummet. De 600 mm langs skabsvæggen er garderobens
dybde for bøjlerne. Jakkerne skal hænge med ærmet ud mod åbningen, så de kan
vælges uden at række gennem en række jakker foran hinanden. Bøjlestangen løber
langs Y. Mod rummet er der en fast træskærm, ingen låge og intet greb.

To skrå skohylder med stopkant er ønsket. CAD bruger foreløbigt 15° hældning.
Garderobens øvrige højder og detaljer er forslag, ikke endeligt opmålt inventar.

## 5. Cykel og den accepterede lomme

Cyklen skal stå på højkant med FORHJULET OPAD i højre fag, skråt drejet i plan.
Brugerfoto viser en mørk cykel med racerstyr. Præcis model er ikke bekræftet i
projektet; brug ikke en model fra anden hukommelse som bevis på dimensioner.

Bekræftede aktuelle mål:
- 1020 mm maksimal DYBDE i oprejst stilling, begrænset af sadlen.
- 460 mm maksimal styrbredde.
- Pedalen går 160 mm ud fra stellet.

Pedalmålet er fortolket fra stellets YDERSIDE til pedalens yderkant pr. side.
CAD antager en halv stelbredde på 25 mm og modellerer derfor 370 mm samlet
pedalspænd. Den samlede bredde er en beregnet antagelse, ikke et opmålt mål.
Tidlige 500 mm styrbredde og 980 mm saddelmål er forældede.

Den accepterede løsning:
- Cykelfront 650 mm bred, stadig 1000 mm dyb til lukket låge.
- Cykelkassen bliver bredere bag naboskabet: i v0.11 låner den **250 mm**
  til venstre bag naboen og bliver 900 mm bred bagtil.
- Nabofaget på 700 mm er nu **500 mm dybt** (v0.10 var 600 mm).
- V0.11 giver 100 mm ekstra lommedybde og 50 mm ekstra lommebredde over v0.10.
- Returpladens indvendige flade ligger ved y=-462 mod tidligere -362.
- Vinkel 33° og placering fra v0.10 er bevaret for at kunne sammenligne.
- Tre låger i alt samt den faste garderobeskærm.

Andre cykelmål er illustrative: hjuldiameter 710, akselafstand 1040, dæk45,
styrhøjde 930, krankstilling og pedalernes øvrige form. Den ældre generator
kalder parameteren `saddle_top_above_ground_mm`; i v0.10+ bruges den til at
kalibrere oprejst dybde 1020, IKKE som et påstået nyt mål på kørehøjden.

V0.11-kontrol: gyldige solider, ingen B-rep-overlap mellem den stille cykel
og skabspladerne inkl. lukkede låger. Nærmeste pedal har ca. 91,72 mm til den
trinvise skillevæg i den viste krankstilling (før 35,46 mm med samme pedalmodel).
Dette er ikke minimumsafstand til alle dele af skabet. Hele krankrotationen,
ophæng, hængsler og indførings-/udtagningsbevægelsen er IKKE verificeret.
En virkelig cykelprøve med tape og pap er foreslået, men ikke udført/bekræftet.

Tidligere alternativer B (850 bredt cykelfag) og C (1080 dybt fag) er arkiverede
studier. Brugeren har valgt lommeprincippet A; genåbn ikke valget uden grund.

## 6. Fronter, top og fremtidige skuffer

Topinddækning ønskes malet samme farve som væggen for at skjule samlinger og
afstanden til loftet. Det er en finishdel; den gør ikke i sig selv skelettet stift.
I v0.11 er topinddækningen ca. 250 mm høj, men det følger den tidligere kassehøjde.

Trægrebsstudiet er eget forslag inspireret af Nordiska Kök, ikke producentmål:
350 mm langt, 22 mm bredt, 18 mm tykt, afstand til front 28 mm og to stolper
med 240 mm centerafstand. Ingen endelig boring/produkt valgt.

Brugeren spurgte til skuffer senere. Ja til mulighed for indvendige træskuffer
bag de hele låger. Der er IKKE tilføjet skuffer eller skuffeskinner i CAD.
Valg af hængsler/afstandslister skal tillade udtræk forbi åbne låger. Hylder i
mulige skuffezoner bør planlægges aftagelige; ikke alle bærende dele kan fjernes.

Konkrete kilder og priser, kontrolleret 8. november 2026, i
[skuffenoten](docs/pedals-and-future-drawers-v11.md):
- Häfele Matrix Runner 450 mm, 432.21.974: 107,75 kr. inkl. moms/sæt,
  sidemontage, fuldudtræk uden soft-close.
- Blum MOVENTO 450 mm hos Carl Ras: 628,75 kr. inkl. moms/sæt, koblinger og soft-close.
- Træbutikken: færdigsamlede 15 mm birkekasser på mål, fire sider og bund,
  ubehandlede. Ikke automatisk klargjort til skjulte skinner.
Priser kan ændres. Vælg skinner før kassens præcise mål. 400–450 mm er kandidater
til naboens 500 mm kasse; indbygningsmål og frigang ved lågen skal kontrolleres.

## 7. Filer og reproduktion

- `construction_v12/build.py`: isoleret samlingsdetalje, ikke fuldt skab.
- `deliverables/construction_v12/`: CAD-billede, STEP-ZIP og detaljestatus.
- `references/user-frame-markup.png`: brugerens uændrede markeringer.
- `docs/back-panel-and-plinth-v12.md`: seneste forklaring og målenes status.


- `design_v11/parameters.json`: nyeste layoutændring og målstatus.
- `design_v11/build.py`: seneste CAD-generator, genbruger v0.10/v0.8/v0.7.
- `deliverables/v11/validation.json`: præcise kontroller og begrænsninger.
- `deliverables/v11/Cabinet_STEP_v11.zip`: seneste komplette CAD med cykel.
- `deliverables/v11/Pedal_Clearance_Plan_v11.png`: før/efter i plan.
- `deliverables/v11/Bicycle_Pocket_v11.png`: CAD-snit, flere plader skjult.
- `deliverables/v10/Cabinet_One_Door_Per_Bay_v10.png`: frontudtrykket med tre
  låger. Lommen bagtil er siden ændret, frontudtrykket bevaret.
- `docs/surfaces-v08.md`, `docs/inspiration.md`: overflader og virkelige referencer.
- Øvrige `docs/` og tidligere `design_vXX/` er historik. Ældre mål må ikke
  overskrive seneste mål, selv om gamle kommentarer kalder dem bekræftede.

Normal reproduktion:
```sh
python -m pip install -r requirements.txt
python design_v11/build.py
```
CadQuery 2.7, VTK >=9.5, numpy/scipy og Pillow. VTK headless kræver EGL/OpenGL.
DejaVu Sans-fontstier forventes under `/usr/share/fonts/truetype/dejavu/`.
V0.11 bruger resultatfilen fra v0.10 som input til den bevarede cykelplacering.

I den aktuelle, midlertidige session ligger projektet på
`/workspace/scratch/22003a7de2fd/cabinet_v01`. VTK 9.5 blev installeret separat;
kommandoen som fungerede var:
```sh
PYTHONPATH=/workspace/scratch/22003a7de2fd/render_runtime python design_v11/build.py
```
Disse lokale stier er ikke garanteret i næste session. Klon/hent repoet da.
En DISPLAY-advarsel fra VTK kan forekomme selv ved fungerende EGL-rendering.
PNG-filer er efterprøvet ved fuld dekodning. Bevar denne kontrol ved nye renders.

`.step` er ignoreret af git; ZIP-eksporterne versioneres. Alle historiske
generatorer skal bevares, da nyere versioner importerer dem.

## 8. Git-historik og arbejdsgang

Brug almindeligt git, når autentifikation findes. I den aktuelle session
blev GitHub-pluginets blob/tree/commit/update_ref brugt, da lokal git ikke
havde remote/autentifikation. Lokale og remote commits har derfor forskellige
SHA'er, men samme træ. Seneste geometrirevision før denne dokumentopdatering:
- Remote main: `8267f6f1aa03bb300cc1923c63e1c37f5e2ccbfd`.
- Local v0.11: `5529edcdd2d41d93bbe766939fa3408890301010`.
- Fælles tree: `0076e92e961eb4ffb8f97752ba9874c532c2e97d`.

Disse er historiske holdepunkter; læs altid den aktuelle branch før en push.
Ved plugin-push: opret blobs/tree/commit, og flyt ref med `expected_sha` og
`force:false`. Kontrollér remote tree mod lokalt `git write-tree`. Brugerens
repo er det varige projekt; undgå at gemme konkurrerende kopier andre steder.

Oprindelig v0.1–v0.6-historik ligger også som Git-bundle under `archive/`.

## 9. Hvad der endnu ikke er afklaret

- Samlinger mellem stolper, bund/topstykker, skilleplader og sokkel.
- Gulvopbygning og eventuelt behov for gulvankring. Væggen er nu oplyst som
  massiv mursten; ankrenes type, antal og dimension er ikke valgt.
- Skelettets dimensioner, afstivning, samlinger og skillepladers tykkelse.
- Faktisk loft/fald/ujævnt gulv, installationer og endelig rumopmåling.
- Dørflytning og præcis åbning/svingbane ved entréen.
- Hængsler, lågevægt/stabilitet og plads til fremtidige skuffer.
- Cykelholder og indføringsbane; ny kontrol med lægter/stolper er nødvendig.
- Endelig finish, leverandør, skæreliste, samlingsdetaljer og pris.

Ingen version er en produktionsklar eller statisk dimensioneret byggetegning.
