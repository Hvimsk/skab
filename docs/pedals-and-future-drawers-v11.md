# v0.11 — mere plads til pedalen og mulighed for skuffer senere

Brugeren har valgt princippet med cykellommen bag naboskabet. Frontfordelingen
er 600 / 750 / 700 / 650 mm, med tre hele låger og garderobens faste skærm.

## Cykellommen

Nabokassen umiddelbart til venstre for cyklen ændres fra **600 til 500 mm dybde**.
Dermed flyttes cykelkassens returplade 100 mm frem mod fronten. Den indvendige
kant flytter fra y=-362 til y=-462. Lommen udvides desuden fra 200 til 250 mm
ind bag naboskabet, så den bageste sideplade også kommer længere fra pedalen.
Cykelfaget er stadig 650 mm foran og 1000 mm dybt til den lukkede låge;
bagtil bliver det nu 900 mm bredt. Frontfordelingen er uændret.

Brugerens pedalmål er **160 mm ud fra stellet**. Vi fortolker det som afstanden
fra stellets yderside til pedalens yderkant. En foreløbig halv stelbredde på
25 mm giver en konservativ modelleret pedalbredde på 370 mm i alt.
370 mm er en beregnet modelantagelse, ikke et nyt opmålt mål fra brugeren.
Vi har ikke blot halveret eller indsnævret den gamle pedalmodel på 360 mm.

Cyklen beholder placeringen og vinklen 33° fra v0.10, så før/efter-sammenligningen
viser virkningen af den flyttede skilleplade. Begge planvisninger bruger den
samme nye pedalmodel. Den præcise afstand mellem pedaler og den trinvise
skillevæg samt kontrol for kollisioner med skabets solider findes i
`deliverables/v11/validation.json`.

Kontrollen gælder den viste, stillestående cykel og krankstilling. Den fulde
pedalrotation, cykelholder, hængsler, den faktiske cykel og bevægelsen gennem
åbningen er endnu ikke kontrolleret. Den ekstra plads er et bevidst supplement
til den oprindelige tætte indpasning, ikke en dokumentation af fri indføring.

## Skuffer senere

En træskuffe består normalt af fire sider og en bund. Den kan monteres på
løse skuffeskinner; en løs hylde kan også blive til et udtræk med et egnet
hyldeudtræk eller passende sidestykker/montagebeslag. Skinner skal monteres
i den retning, deres producent foreskriver.

Til egne trækasser er sidemonterede kugleudtræk det enkle udgangspunkt.
Den ene skinnehalvdel sidder på skabets side, den anden på skuffekassen.
Undermonterede, skjulte skinner som Blum MOVENTO giver soft-close og
justeringsmuligheder, men kassen skal laves efter systemets specifikke krav
til bundplacering, udskæringer, huller og koblinger.

Konkrete eksempler kontrolleret 8. november 2026, inkl. moms og ekskl. fragt:

| Mulighed | Eksempel | Pris og status |
| --- | --- | --- |
| Sidemontage, fuldudtræk | [Häfele Matrix Runner 450 mm, 432.21.974](https://beslagsmanden.dk/kugleudtraek/4984-kugleudtraek-matrix-runner-45-kg-fuldudtraek.html) | 107,75 kr. pr. sæt med to skinner; denne model er uden soft-close. |
| Skjulte skinner, soft-close | [Blum MOVENTO 450 mm hos Carl Ras](https://www.carl-ras.dk/skuffeudtraek-movento-t-traeskuffe/?product=44000108%2F44000111) | 503 kr. ekskl. moms = 628,75 kr. inkl. moms pr. sæt, inkl. koblinger. |
| Færdigsamlet kasse på mål | [Træbutikken, birkekrydsfinér 15 mm](https://www.traebutikken.dk/shop/traekasse-krydsfiner-birk-46461p.html) | Fire sider og fast bund, limet/stiftet, ubehandlet. Pris afhænger af mål. Ikke en færdig MOVENTO-skuffe. |

Producentkilder:
- [Häfeles databladsudsnit, med 432.21.974](https://s3.amazonaws.com/s3-absupply-net/pdf/hafele/432-21-984cat-8120.pdf).
- [Blum MOVENTO](https://www.blum.com/dk/da/products/runnersystems/movento/overview/).
- [Blum: indvendige skuffer og hængsler, som frigør åbningen](https://www.blum.com/us/en/products/cabinet-applications/space-tower/assembly/).

Vi skal vælge skinnerne **før** vi bestiller kassernes bredde: skinneplads,
eventuelle afstandslister og lågens åbning skal trækkes fra skabets indvendige
bredde. En almindelig kasse passer ikke automatisk på skjulte skinner.

Det 700 mm brede nabofag har 664 mm mellem siderne og cirka 491 mm indvendig
kassedybde. 400–450 mm skinner er mulige udgangspunkter; den endelige løsning
afhænger også af indrykning bag lågen og producentens indbygningsmål.
500 mm skinner skal ikke vælges til denne 500 mm dybe kasse uden mere plads.

Skufferne kan sidde inde bag de nuværende hele låger. Vælg hængsler/afstandslister,
så skufferne kan komme forbi en åben låge, og planlæg aftagelige hylder i de
zoner, hvor skuffer måske ønskes. Skuffer, skinner og borehuller er **ikke**
tilføjet til CAD nu; det er en mulighed for senere ombygning.
