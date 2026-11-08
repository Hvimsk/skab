# Nyt konstruktionsprincip — forslag 8. november 2026

Dette er nyere end geometrien i v0.11. CAD viser endnu selvstændige pladekasser.
Brugeren vil nu bygge stående på stedet med træstolper/lægter og plader.

Brugerens egne ord, bevaret for at undgå at låse en forkert tolkning:

> jeg tænker at skrue bjælker ind i væggen på højkant. 1 på hver side af midtervæggen. her fra tænker jeg at vi har en søjle, hvor jeg har en flad plade på. den flade plade skrue jeg så en anden bjælke på, så midterbjælken er fastgjort i gulvet, og i væggen. derfra kan jeg bare lave nogle bjælker i øvre hjørnene så jeg kan skrue loftspladen på skabet fast.

Foreløbig tolkning: lodrette væglægter på begge sider af en skilleplade,
en forreste stolpe med bund-/fodplade og tværstykker øverst, der bærer toppladen.
Placeringen af den flade plade og den anden bjælke er ikke entydig.

Principper at arbejde videre med:
- Opklodsning skal overføre vægt ned i gulvet og sætte skelettet i lod/vater.
- En stolpe skruet på en løs plade er fastgjort til pladen, ikke til gulvet.
  Gulvankring og afstivning via væg/plader er forskellige løsninger.
- Skilleplader og/eller passende tvær-/diagonalafstivning skal forhindre vrid
  og sideværts bevægelse. En topbjælke alene dokumenterer ikke stivhed.
- Toppladen kan ligge på tværstykker og fastgøres med tilgængelige beslag.
- En enkelt delt skilleplade kan erstatte dobbelte kassesider, men stolper og
  lægter skal indregnes i cykel-/skuffefrigang og lågeinddeling.
- Bevar den valgte L-formede cykellomme. Placér ikke en ny stolpe i den plads,
  der netop blev frigivet til pedalen, uden at kontrollere geometrien igen.

Ingen lægtedimension, skruedimension, antal ankre eller bæreevne er valgt.
Vægtype og underlag skal kendes først. Producentkilde om materialets betydning:
[fischer DuoPower, byggematerialer og belastningsoplysninger](https://www.fischerdanmark.dk/da/produkter/almindelige-befaestigelser/nylonplug/duopower).
Dette er ikke et produktvalg eller en anbefaling af en bestemt DuoPower-størrelse.

Næste afklaring: Er den flade plade en bundplade på gulvet, og sidder søjlen
ved skabets forkant? Derefter kan én skillevæg/stolpe/top-samling tegnes i CAD,
før resten af skelettet udbredes til alle fag.


## Seneste præcisering — erstatter de åbne tolkninger ovenfor

Brugeren ønsker en 40–50 mm sokkel, plastikkiler nedenunder og en tynd bundplade
ovenpå. Væggen er massiv mursten. [Brugerens markeringer](../references/user-frame-markup.png)
viser forreste stolper samt stykker langs skillepladens top og bund. Et bageste
stykke kan bruges til bagplademontage. Det er ikke længere nødvendigt at spørge,
om vægtypen eller hvor kilerne skal ligge.

Se [v0.12-principdetaljen](back-panel-and-plinth-v12.md). Den forklarer bagplader
skruet fra skabets inderside og understøtning under skilleplader/stolper.
Den samlede skeletmodel, fastgørelser og genkontrol af cykelplads mangler stadig.
