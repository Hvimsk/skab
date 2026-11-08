# Cykel i højre fag — v0.8

Brugeren bad om renders med sin cykel. Den synlige sorte cykel med racerstyr på
rumbilledet er brugt som visuel reference. Der er ikke anvendt en verificeret
producentmodel eller udledt skjulte mål fra fotografiet.

## Målegrundlag

| Egenskab | I modellen | Status |
| --- | ---: | --- |
| Styrets ydre bredde | 500 mm | Brugerens oplyste maksimum |
| Saddeltop over gulv i normal kørestilling | 980 mm | Brugerens omtrentlige mål |
| Hjulenes ydre diameter | 710 mm | Antaget |
| Dækbredde | 45 mm | Antaget |
| Akselafstand | 1040 mm | Antaget |
| Samlet pedalbredde | 360 mm | Antaget |
| Øvrig stel-, saddel- og styrform | Forenklet | Antaget efter fotoets generelle cykeltype |
| Vinkel i grundplan | 10° | Vist arbejdsforsøg, ikke valgt montagevinkel |

Cyklen rejses matematisk omkring bagakslen: baghjulet er nederst, forhjulet
øverst. Modellen flyttes derefter ind i faget uden at skalere cyklen ned.
Placering med 20° blev undersøgt, men den antagne model bliver for bred til
60 cm faget. Ved 10° er aftrykket fra alle højder cirka 551 × 987 mm.

## Resultat og begrænsning

Det ydre fag er 600 mm bredt, med 564 mm mellem de to 18 mm sideplader før
beslag. Den normale frie dybde til kassefronten er 971 mm bag en 9 mm ryg;
den lokale skrå afskæring reducerer baghjørnet yderligere.

Modellen placeres med fri afstand til sider, ryg og den skrå flade. Den rager
**ca. 22 mm frem foran kassefronten**. Det er markeret rødt i planbilledet.
Dermed viser v0.8 ikke en cykel, som er verificeret at kunne lukkes inde i skabet.
Den øverste række med lukkede fronter er alene et overfladestudie uden cyklen.

Tallene beskriver den antagne CAD-model, ikke den faktiske cykel. Hjul, stel,
styrplacering, saddel, pedaler og eventuelle tasker skal opmåles før valg af
fagbredde/dybde. Indføringsbane, hængsler, holder og afstand til holder er ikke
modelleret eller verificeret. En statisk placering ville heller ikke i sig selv
bevise, at cyklen kan føres gennem åbningen.

Nærbilledet skjuler top, højre side, skrå side og låger for at gøre cyklen synlig;
de er ikke fjernet fra konstruktionsforslaget. Cykelholderen skal designes
separat med en egnet bærende fastgørelse.

Generatoren validerer alle CAD-solider. Placeringen undersøges mod kasseplanerne
med tessellerede punkter; det er en skematisk kontrol og ikke en præcis tolerance-
eller bevægelsesanalyse. `deliverables/v08/validation.json` registrerer resultatet.
