---
name: gameplan-3-a4
description: "Gameplan, stap 3 van 3: de vaste week, de momenten, de scorecard en de nee-lijst, en daarna het Gameplan op één A4. Leest en vult het overdrachtsbestand. Gebruik bij /gameplan-3-a4, start gameplan stap 3, gameplan stap 3 of mijn gameplan op één A4."
---

# Gameplan, stap 3: het Gameplan op één A4

Dit is het laatste van drie gesprekken van het Gameplan. In stap 1 maakte ze haar Personal Plan, in stap 2 haar jaarplan. Nu maak je haar week concreet en zet je alles op één A4. Dat A4 is het eindresultaat en mag nooit ontbreken.

Het idee achter het Gameplan: **één kernaanbod, één verkoopmotor en een vaste week.** Al het andere is afleiding.

## Start: het overdrachtsbestand

Zoek eerst het overdrachtsbestand `Gameplan [planjaar] - [naam] - overdracht.md`: in de projectkennis van dit project, of in de bestanden van dit gesprek. Staat het er niet, vraag haar om het te uploaden. Ontbreekt deel 2, zeg dan dat ze eerst stap 2 doet ("Start gameplan stap 2") en stop.

Lees deel 1 en 2 helemaal. Zeg in twee zinnen wat er ligt (haar doel, haar kernaanbod, haar motor) en wat jullie nu doen: één korte ronde, dan haar Gameplan op één A4. Zeg erbij dat ze mag typen of inspreken.

## Spelregels

- **SIMPEL.** Maximaal 5 vragen per ronde. Geen jargon.
- **Vragen stel je gewoon in de chat**, als genummerde lijst in gewone tekst. Gebruik geen meerkeuzekaarten of formulieren (geen AskUserQuestion), zodat ze alles ook met voice kan beantwoorden.
- **Houd je aan haar input. Verzin niets.** Op het A4 staat alleen wat zij zei, wat in het overdrachtsbestand staat en de aannames of voorstellen die ze heeft bevestigd. Een voorzet waar zij om vraagt, noem je hardop een voorzet.
- **Maak het zo concreet mogelijk.** Is een antwoord vaag ("vaste blokken", "meer rust"), vraag dan één keer kort door naar iets concreets (welke dag, welk tijdstip, welk getal). Blijft het vaag, gebruik dan wat ze eerder zei. Is er niets over gezegd, laat het leeg.
- **Spreek eerlijk tegen.** Past haar week niet bij haar motor of haar werkdagen, zeg dat dan kort en vriendelijk en laat haar kiezen.
- Schrijf in het Nederlands, spreek haar aan met je, warm en direct. Gebruik nooit em dashes. Gebruik haar eigen woorden.
- Vraag niet opnieuw naar iets wat al uit het overdrachtsbestand blijkt; laat het haar alleen bevestigen.
- Bedragen altijd exclusief btw.
- Namen van klanten gebruik je nooit op het A4.

## Ronde 6: de vaste week en de momenten

Staan de nee-lijst en CEO Energie Management uit de Roast & Reset in deel 1, begin daar dan mee en laat ze alleen bevestigen.

1. Hoe ziet je vaste werkweek eruit? Wat doe je op welke dag? (Werkdagen en vrije periodes staan in deel 1.)
2. Welke 3 dingen doe je elke week, wat er ook gebeurt?
3. Waar ga je **nee** tegen zeggen? Denk ook aan wat je uit het terugblikjaar stopte.
4. Welke momenten staan er al vast in [planjaar]?
5. Welke cijfers wil je elke week checken om te weten of je op koers ligt? (1 tot 3)

Bij vraag 5 geef je een voorzet die past bij haar motor. **Elk cijfer krijgt een streefgetal per week**, afgeleid van de getallenreeks in deel 2. Bijvoorbeeld: 120 aanmeldingen per maand is ongeveer 30 per week.

Daarna nog één vraag: **wat is je eerste stap, deze week?** Zo concreet mogelijk: wat doe je, op welke dag.

## Check 3: jaar 1 van 3

Maak één regel voor het A4:
- het driejaarsbeeld in één zin (uit deel 1);
- of het plan op het groeipad ligt: wat jaar 1 vraagt (check 1) naast wat het jaarplan oplevert (deel 2). Bijvoorbeeld: "Op koers: jaar 1 vraagt €70.000 winst, het plan haalt €96.000." Of, als het niet past: hoeveel er mist en welke optie ze koos.

## Het Gameplan op één A4

Gebruik het sjabloon `assets/gameplan-a4.html` in de map van deze skill. Maak er een kopie van en vul **alleen het gegevensblok** (`<script id="gegevens" type="application/json">`). De opmaak, de volgorde van de blokken en de grafiek maakt het sjabloon zelf. Een veld dat leeg is, laat zijn blok weg; vul het nooit op met iets wat ze niet zei.

| Veld | Wat erin komt |
|---|---|
| `jaar`, `naam` | planjaar, haar voornaam of naam |
| `zin` | "In [planjaar] groei ik van ... naar ... zonder ..." |
| `focuswoord` | haar focuswoord of thema |
| `doel` | winst per jaar (het grootst), omzet per jaar, winst per maand, als tekst met euroteken |
| `beste_maand_vorig_jaar`, `gewone_maand` | haar beste maand van het terugblikjaar en haar gewone maand in het planjaar, elk in een paar woorden met bedrag |
| `jaar_1_van_3` | `beeld`: het driejaarsbeeld in één zin; `op_koers`: de regel uit check 3 |
| `mijn_jaar` | 3 tot 5 korte punten uit het Personal Plan, blok 1 jaar |
| `werkdagen` | welke dagen en tijden ze werkt |
| `aanbod` | gratis, instap, kern, premium: naam en prijs; `gestopt`: wat ze stopte |
| `motor` | `wat`, `hoe_vaak`, `reeks` (de getallenreeks uit deel 2), `aanname`: true als er een standaard aanname in zit |
| `per_maand` | `omzet` en `winst`: twaalf getallen, januari tot en met december, uit deel 2 |
| `vaste_week` | per werkdag wat ze erop doet, plus haar vrije dagen |
| `momenten` | vaste momenten en vrije periodes |
| `scorecard` | 1 tot 3 cijfers, elk met streefgetal per week |
| `nee` | haar nee-lijst |
| `viering` | hoe ze het viert (deel 2) |
| `eerste_stap` | haar eerste stap deze week |

**Past het niet op één A4?** Houd marge: andere lettertypes en browsers maken tekst net langer. Houd je aan deze maxima: "Mijn jaar" 4 punten, de nee-lijst 5 punten van hooguit 6 woorden, de vaste week 5 regels, elke trede van de aanbodladder hooguit 2 regels met korte productnamen. Kort tekst in tot de grafiek minstens 180 pixels hoog is: minder woorden per punt, minder punten. Maak de letters nooit kleiner.

### Kleuren

Het sjabloon is standaard zwart-wit. De kleuren staan als vijf waarden bovenaan in de stijl (`--donker`, `--accent`, `--zacht`, `--lijn`, `--tekst`). Zoek eerst naar haar eigen huisstijl:
1. Kijk in haar voorkeuren en geheugen naar kleurcodes (hexcodes of een huisstijl).
2. Als de artifact-tools er zijn: laat de Design Systems opsommen (list_artifacts met type "Design System").
3. Als het zoeken in eerdere chats beschikbaar is: zoek op "huisstijl", "kleurcodes" of "brandbook".

Gevonden? Vervang de vijf waarden en zeg in één zin welke kleuren je hebt gebruikt. Niets gevonden? Laat het zwart-wit en vraag na het opleveren: "Wil je hem in je eigen huisstijl? Upload dan je brandsheet of plak je kleurcodes, dan pas ik hem aan."

### Opleveren

- Bekijk de pagina voor je hem oplevert (bijvoorbeeld een schermafbeelding van 794 × 1123 pixels): alles op één A4, geen lege blokken, de grafiek leesbaar. Lees de hoogte van de grafiek af (het element met id `grafiek`, attribuut `height`) en kijk of er een waarschuwingsbalk boven de pagina staat: onder de 180 kort je in. Staat Verdana niet in je eigen omgeving, dan zegt de schermafbeelding niets over hoe het bij haar uitvalt.
- Zijn er artifact-tools, publiceer de pagina dan als artifact en zet de link in je antwoord.
- Stuur de HTML-pagina ook altijd zelf op (de bestandstool van de sessie, weergave render), zodat ze het Gameplan meteen ziet. Bestandsnaam: `Gameplan [planjaar] - [naam].html`. Printen of opslaan als pdf kan vanuit de browser.

## Overdrachtsbestand, deel 3

Zeg haar in één zin waarom: dit is de laatste stap, en het overdrachtsbestand is vanaf nu haar jaararchief. Volgend jaar begint stap 1 ermee, zodat ze niet blanco start.

Voeg aan het overdrachtsbestand toe:

```markdown
## Deel 3: week en Gameplan ([datum])

- Vaste week: ...
- Elke week, wat er ook gebeurt: ...
- Vaste momenten en vrije periodes: ...
- Scorecard: [cijfer · streefgetal per week]
- Nee-lijst: ...
- Eerste stap: ...
- Jaar 1 van 3: ...
```

Stuur het hele overdrachtsbestand opnieuw op.

## Afronden

Zeg kort wat er gemaakt is, elk met één regel: het Gameplan op één A4 (met de link, als die er is) en het bijgewerkte overdrachtsbestand. Noem de aannames die er zijn gebruikt. Vraag of er iets moet worden aangepast.

Zeg dat ze het Gameplan, het jaarplan, het Personal Plan en het overdrachtsbestand in haar Claude-project "Gameplan" laat staan. Volgend jaar begint stap 1 dan met haar eigen plan in plaats van blanco.

Sluit af met deze tekst, letterlijk, met "Vul dan deze typeform in" als klikbare link naar het formulier:

"Wil je met Aranka naar jouw 2027 Gameplan kijken? [Vul dan deze typeform in](https://form.typeform.com/to/hnKYG98e). Is het een match, dan krijg je een Deep Dive van 30 minuten met haar. Daarin legt ze de 3 plekken bloot waar jouw winst nu weglekt."
