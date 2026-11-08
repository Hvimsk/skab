# Sokkel og bagplader — CAD-princip, 8. november 2026

Brugeren har præciseret 4–5 cm sokkel med plastikkiler under, en tynd
krydsfinérbund ovenpå og væg af massive mursten. Røde markeringer viser
forreste stolper samt vandrette stykker langs skillepladens top og bund.

![Brugerens markeringer](../references/user-frame-markup.png)

## Bagplader, der kan monteres fra forsiden

1. Montér lægter på bagvæggen og ret deres forsider ind i samme plan.
   De eksisterende væglægter kan indgå, hvis deres placering passer.
2. Sørg for støtte ved bagpladens kanter og ved eventuelle pladesamlinger.
   Supplér med vandrette stykker eller mellemstøtter efter behov.
3. Placér bagpladen mod lægterne, og skru fra skabets inderside gennem pladen
   ind i træet. Skruehoveder kan placeres diskret; pladen kan senere afmonteres.
4. Gør det mens fagene er åbne, før hylder og låger. Tilrettelæg rækkefølgen,
   så store plader kan komme på plads før stolper/topstykker spærrer åbningen;
   del eventuelt bagplader med understøttet samling.

9 mm krydsfinér er vist som et arbejdsforslag, ikke valgt endelig tykkelse.
Bagpladen kan bruges som en ren indvendig overflade. Der er ikke beregnet
afstivende virkning eller bæreevne for den viste befæstigelse.
Vægankre bærer forbindelsen til murværket; træskruerne i bagpladen gør noget andet.

Man kan også vælge malet mur som skabets bagside, hvis en lukket plade ikke
er nødvendig for finish, adskillelse eller konstruktion. Så bortfalder netop
bagpladens monteringslægter, men ikke nødvendige vægankre/afstivninger.

## Sokkel og bund

- 40–50 mm rammehøjde er brugerens forslag. Kiler/opklodsning og bundpladen
  kommer oveni. Samlet højde varierer med gulvets fald; den er ikke opmålt.
- Opklodsningen ligger UNDER rammen. Placér understøtning under stolper,
  skilleplader og andre lastpunkter, samt efter behov under soklens spænd.
- En tynd plade kan være beklædning over en understøttet ramme. Den må ikke
  uden dimensionering være det, der bærer stolper hen over et frit spænd.
- Den viste 18 mm bund er et illustrativt udgangspunkt. Pladetykkelse,
  understøtningsafstand og hylde-/bundlast er endnu ikke valgt.
- Brug passende opklodsningsprodukter og følg producentens fastholdelse og
  krav til overlap/understøtning. Detaljens mørke klodser viser placering;
  de er ikke en færdig tegning af et bestemt kilesystem.

Knudsen Kilens [vejledning](https://knudsenkilen.dk/images/pdf/dk/opklodsningshoejder.pdf)
beskriver fuld understøtning af strøen ved opklodsningen og fastholdelse af
opklodsningen til strøen. Det er en producentreference, ikke en dimensionering
af netop denne sokkel.

## Murvæg og modelstatus

Massive mursten er brugeroplyst. Pudstykkelse, stenens tilstand, gulv og
installationer er ikke opmålt. Fastgørelse skal have passende forankring i
murværket, med lægter og eventuelt puds indregnet i skruelængden. Der er ikke
valgt bestemt dybel, skruelængde eller antal ankre.
[fischers materiale-/montageoplysninger](https://www.fischerdanmark.dk/da/produkter/almindelige-befaestigelser/nylonplug/duopower).

`construction_v12/build.py` viser et kort principmodul på 700 × 500 mm og
ca. 900 mm højde. Det er ikke skabets nye mål. Stolper 45 mm, lægter 30 mm
dybe, sokkel 45 mm, opklodsning 8 mm og bund 18 mm er illustrationsmål.
Skruerne viser monteringsretningen; de er ikke en skrueplan. Soliderne er
gyldige, men samlingsbeslag/ankre og statik er ikke projekteret.

Hele skabet er fortsat v0.11. En bagplade på 30 mm lægter tager mere plads
end den tidligere 9 mm bagplade direkte ved bagvæggen. Stolper, sokkel og
bagpladeforskydning skal indarbejdes og cykelpladsen kontrolleres igen, før
detaljen bruges som en byggetegning. Den tidligere pedalafstand på 91,72 mm
gælder kun v0.11, ikke en endnu ubygget samlet skeletmodel.
