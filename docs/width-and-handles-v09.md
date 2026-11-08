# 65/70 cm cykelfag og afrundede trægreb — v0.9

Brugeren spørger, om et cykelfag på 65 eller 70 cm ville løse pasformen, og har
valgt lange trægreb med afrundede ender som visuel retning. Reference: brugerens
skærmbillede fra Nordiska Köks garderobeside. Der er ikke valgt et konkret beslag.

## Breddeprøven

Den uændrede, forenklede cykel fra v0.8 er prøvet i 60, 65 og 70 cm ydre fag.
Rotation i grundplan er prøvet fra -180 til 179,5 grader med skridt på 0,5 grader.
For hver vinkel findes den bedste placering mod de to sider, ryggen og det
skrå hjørne med 4 mm minimumsafstand til disse flader. Fronten testes mod
bagsiden af den lukkede låge ved y=-982, ikke kun kassekanten ved y=-980.

| Udvendig fagbredde | Mellem sideplader før beslag | Bedste vinkel | Resultat for modellen |
| --- | --- | --- | --- |
| 600 mm | 564 mm | 0°, lige ind | Ca. 11 mm overlap med lågens indvendige plan |
| 650 mm | 614 mm | 0°, lige ind | Ca. 11 mm overlap med lågens indvendige plan |
| 700 mm | 664 mm | 0°, lige ind | Ca. 11 mm overlap med lågens indvendige plan |

Med de antagne mål er dybden begrænsningen. Den bedst placerede cykelmodel
fylder omtrent 980 mm i dybden; der er 973 mm fra ryg til lågens bagside, og
der er yderligere afsat 4 mm bagved. Ekstra bredde løser derfor ikke pasformen
alene. Ved 10° mangler modellen omkring 18 mm mod lågeplanet.

Det tidligere tal på ca. 22 mm gælder v0.8's 10° placering mod kassekanten,
med en grovere søgning efter position. v0.9 bruger bedre positionssøgning og
tæller de 2 mm mellem kassekant og lågens bagside med. Cyklen er ikke skaleret.

Dette er ikke en pasformskontrol af den rigtige cykel: kun maksimal styrbredde
og saddelhøjde stammer fra brugerens måling. Resten af geometrien er antaget.
Modellen holdes lodret med hjulene over hinanden og styret i samme position;
styrdrejning, anden hældning, cykelholder, hængsler og indføring er ikke undersøgt.
Afklar faktisk dybde, før bredden eller yderligere dybde vælges endeligt.

Filer: `design_v09/check_fit.py` og `deliverables/v09/width_fit_analysis.json`.
Søgningen bruger CAD-soliders tessellerede yderpunkter og lineær optimering.

## Grebstudiet

CAD-visningen tilføjer smalle, lodrette træbøjlegreb med afrundede ender og to
afstandsstykker i samme træfarve som lågerne. Studiegrebene er 350 mm lange,
22 mm brede og 18 mm tykke med 28 mm afstand bag grebet; 240 mm mellem
afstandsstykkerne. Dimensionerne er egne forslag, ikke mål fra producenten og
ikke en godkendt boreplan. Grebene rager samlet 46 mm frem fra fronten.

Den hidtidige 60/85/65/60 cm fordeling er bevaret i grebsrenderen, som ikke
indeholder cyklen. Hverken et 65 eller 70 cm cykelfag er valgt endeligt.
Færdige trægreb kan vælges sammen med overflade og fronter, så brugeren ikke
behøver at fremstille dem selv.

Genopbyg: `python design_v09/check_fit.py` og `python design_v09/render_handles.py`.
SciPy kræves til breddesøgningen; øvrige afhængigheder er som v0.8.
