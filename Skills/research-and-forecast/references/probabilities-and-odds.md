# Sandsynligheder, resultatbud og odds

## Indhold

- [Vælg et ærligt sandsynlighedsgrundlag](#vælg-et-ærligt-sandsynlighedsgrundlag)
- [Kontroller prognosernes sammenhæng](#kontroller-prognosernes-sammenhæng)
- [Definer og aflæs odds korrekt](#definer-og-aflæs-odds-korrekt)
- [Vurder pris og usikkerhed samlet](#vurder-pris-og-usikkerhed-samlet)
- [Håndter afhængigheder og evaluering](#håndter-afhængigheder-og-evaluering)

## Vælg et ærligt sandsynlighedsgrundlag

Vælg mellem et fagligt skøn, en dokumenteret model eller et marked som udgangspunkt,
og sig kort hvilken tilgang der er anvendt. Et skøn kan være nyttigt, når det
synliggør relative vurderinger og forudsætninger. Brug afrundede procenter eller
intervaller, når datagrundlaget er groft; vælg den præcision, der kan forsvares.

Gør grundlaget for selve tallet efterprøveligt: et dateret og defineret marked,
en faktisk model eller sammenlignelige observationer med en forklaret vurdering
af modstand og øvrige vilkår. Et par resultater og en plausibel fortælling kan
underbygge en kvalitativ hældning, mens en finmasket procentfordeling og beregnet
prisfordel kan kræve et stærkere grundlag. Mærkatet »fagligt skøn« løser ikke det
informationsproblem. Vis en indikativ fordeling kun på et forsvarligt grundlag,
og tilpas også efterfølgende prisberegninger til usikkerheden.

Etabler et rimeligt grundniveau, før aktuelle forhold flytter vurderingen. Lad
betydningen af ny evidens afhænge af dens styrke, aktualitet og mekanisme. Bevar
en klar retning for justeringen uden at opfinde en universel regel som »en skade
koster fem procentpoint«. Vurder også, om oplysningen allerede ligger i grundlaget.

Ved markedsbaseret udgangspunkt: fjern marginen med en forklaret metode, og oplys
afhængigheden af markedet. En egen konklusion, som hovedsageligt gentager markedet,
giver ikke et uafhængigt belæg for en fordel mod samme marked. Se markedsafvigelser
som anledning til at undersøge overset information, tidsforskelle og antagelser.

Ved en faktisk statistisk model: oplys input, periode, metode og relevante
antagelser. En enkel målmodel kan hjælpe med at gøre resultat- og hændelsesbud
indbyrdes konsistente. Dens kvalitet afhænger af estimeringen af målforventningerne
og antagelser om fx uafhængighed, kampforløb og variation. Gennemsnit fra få
landskampe giver ikke automatisk en pålidelig model. Kald kun en model testet eller
kalibreret, når der findes en faktisk, tidsmæssigt korrekt evaluering.

Hvis tilstrækkeligt grundlag mangler: giv en kvalitativ hovedvurdering, et interval
eller tydeligt betingede scenarier. Datamanglen bør påvirke sikkerhed og præcision,
mens opgaven stadig besvares så langt, belæggene rækker.

## Kontroller prognosernes sammenhæng

Ved en fuldstændig udfaldsfordeling: brug gensidigt udelukkende udfald, der dækker
hele det definerede udfaldsrum, og kontroller at sandsynlighederne summerer til
100 %. Fordel eventuel afrundingsrest, så tabellen er entydig. Tre separate
usikkerhedsintervaller behøver ikke tilsammen danne en enkelt fordeling; forklar
derfor, hvad intervallerne betyder, hvis de bruges.

Skeln mellem den samlede sejrssandsynlighed og ét bestemt resultat. Et hold kan
have størst chance for sejr, samtidig med at 1–1 er det mest sandsynlige enkelte
resultat, fordi sejrschancen fordeler sig på mange forskellige cifre.

Kald et manuelt resultatbud et plausibelt hovedscenarie. Brug betegnelsen »mest
sandsynlige præcise resultat« kun, når en faktisk fordeling underbygger den.
Oplys gerne et nærliggende alternativ, hvis det viser den afgørende usikkerhed.

Kontroller at resultatbud, målforventning og kampforklaring hænger sammen. Et
hovedscenarie på 2–1 og et bud på under 2,5 mål kræver en forklaring af fordelingen;
et mekanisk krav om, at ét scenarie skal opfylde alle markedsbud, er heller ikke
korrekt. Forklar reel nuance, og ret tilfældige modsætninger.

Ved egentlige tal for hændelser: kontroller også kendte relationer. Sandsynligheden
for begge hold scorer kan fx ikke overstige sandsynligheden for mindst to mål,
og en fælleshændelse kan ikke være mere sandsynlig end nogen af sine bestanddele.
Brug beregning, når den findes; hold talomfanget håndterbart uden beregningsværktøj.

For en spiller: skeln mellem ubetinget scoringschance og chance givet start eller
et bestemt antal minutter. Et bud betinget af 80 minutters spil er ikke direkte
sammenligneligt med et marked, hvor spilleren blot skal deltage. Afklar relevante
afregningsvilkår for indskiftning og udeblivelse, hvis der gives en prisvurdering.

## Definer og aflæs odds korrekt

Registrer marked, linje, afregningsperiode, udbyder eller aggregator, observationstid
og decimalodds. Bekræft at sammenlignede priser vedrører samme kamp og vilkår.
Aggregatorsider kan blande tidspunkter, bookmakers, kampstartstider og markeder;
bevar kilde og tidsstempel, og oplys når den viste pris ikke er verificeret direkte.

For almindelige markeder med to udfald eller 1/X/2 og uden refundering:

- Rå implicit sandsynlighed ved decimalodds O: q = 1 / O.
- Samlet rå sandsynlighed: S = summen af q for alle udfald i samme marked.
- En enkel proportional fjernelse af margin: p_i = q_i / S.

Brug et sammenhængende sæt priser fra samme udbyder og tidspunkt til denne
beregning. »Bedste odds« fra forskellige udbydere danner ikke én bookmakers margin.
Kald den proportionale normalisering en tilnærmelse; andre marginfordelinger kan
give andre sandsynligheder, især ved store forskelle mellem favoritter og outsidere.

Kontroller markedets afregning særskilt ved handicap, draw-no-bet, refusion og
delvise gevinster/tab. Den simple binære prisformel skal erstattes af den korrekte
udbetalingsfordeling, når et udfald kan give andet end fuld gevinst eller fuldt tab.

## Vurder pris og usikkerhed samlet

For en binær hændelse uden refundering og med sandsynlighed p:

- Eget skøns fair decimalodds: 1 / p.
- Forventet nettoresultat pr. indsatsenhed ved pris O: p × O − 1.
- Break-even-sandsynlighed: 1 / O.

Disse regneregler oversætter et estimat til en pris. Estimatets troværdighed,
markedsvilkår og eventuelle omkostninger afgør, hvor meningsfuld sammenligningen er.
En høj træfsandsynlighed og en attraktiv pris er to særskilte vurderinger.

Afprøv om en prisfordel består under rimelige alternative antagelser. Hvis et skøn
på 58 % sammenholdes med odds 1,80, er det beregnede forventede nettoresultat 4,4 %.
Ved 55 % bliver det −1 %. Beskriv i det tilfælde følsomheden frem for at kalde den
beregnede forskel dokumenteret værdi. Tallene her er et regneeksempel.

Brug større tilbageholdenhed med stærke value-konklusioner, når input bygger på
små stikprøver, ukendte opstillinger eller et uprøvet skøn. Forklar et stort brud
med markedet gennem konkret evidens og antagelser. Opfind hverken tilgængelige odds
eller en fordel, når en aktuel pris eller et forsvarligt estimat mangler.

## Håndter afhængigheder og evaluering

For fælleshændelser gælder P(A og B) = P(A) × P(B givet A). Multiplikation af de
to ubetingede sandsynligheder er kun gyldig ved uafhængighed. Holdsejr og holdets
angriber som målscorer deler ofte samme kampforløb; det samme kan gælde mål og
hjørnespark eller flere kampe med fælles turneringsscenarier.

Hvis den betingede sandsynlighed mangler, beskriv afhængigheden kvalitativt og
undlad en påstået præcis kombinationschance. Ved spilleren som starter, indskifter
eller fraværende kan scenarier vægtes med hver deres sandsynlighed og scoringschance,
når begge dele er begrundet. Vægtede scenarier er kun så gode som deres input.

Ved gentagen evaluering: bevar tidspunkt, input, oprindelige bud, markedspriser og
faktiske udfald. Sammenlign med en passende baseline ved samme informationsfrist.
Vurder kalibrering over grupper af prognoser, og brug eventuelt Brier-score eller
log loss med klart angivet konvention. Vurder prisresultater særskilt fra evnen til
at forudsige udfald. Efterrationalisering af enkelte træffere kan ikke dokumentere
hverken kalibrering eller vedvarende økonomisk fordel.
