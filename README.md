# Tema 8: Kundklubben

Det här är gruppens **examinerande gruppuppgift**. Er grupp genomför endast detta tema. Gemensamma bedömningskrav samt information om redovisning och inlämning finns i informationsbladet för gruppuppgiften. Här står de krav som gäller specifikt för ert tema.

## Uppdraget

En matbutikskedja har en kundklubb. Kedjan vill skilja på dem som småhandlar ofta, dem som storhandlar och dem som sitter på poäng de aldrig löser in.

Ni bygger kampanjverktyget som läser in medlemsfilen, delar in medlemmarna i segment och tar fram en lista per kampanj.

## Kunddatan

En kund är i ert tema en **klubbmedlem**. Kundklassen ska ha de här fälten:

| Fält | Typ | Betydelse |
| --- | --- | --- |
| `customer_id` | `str` | Unikt medlemsnummer |
| `name` | `str` | Medlemmens namn |
| `city` | `str` | Staden där medlemmen oftast handlar |
| `visits_per_month` | `int` | Antal butiksbesök en genomsnittlig månad |
| `avg_basket` | `float` | Genomsnittligt köp per besök i kronor |
| `points_balance` | `int` | Poäng som medlemmen inte löst in |

Så här kan filen börja:

```csv
customer_id,name,city,visits_per_month,avg_basket,points_balance
C001,Ingrid Wallin,Jönköping,14,185.50,1200
C002,Mohammed Ali,Växjö,2,1340.00,860
C003,Stina Bergman,Jönköping,1,210.00,15400
```

Testdatan skriver ni själva: minst 12 giltiga klubbmedlemmar, minst en i varje segment, och minst en ogiltig rad.

## Segment och ordning

Bygg **exakt de här tre** kampanjsegmenten, plus Övriga sist. Programmet tar första träffen. Gränserna är inklusive.

Skriv talen i klassen, till exempel `min_visits = 8` överst i subklassen. Ändra då bara på ett ställe om kedjan vill höja gränsen.

| Ordning | Segment | Klassnamn | Regel | Kampanj |
| --- | --- | --- | --- | --- |
| 1 | Vardagshandlare | `EverydayShopper` | `visits_per_month >= 8` | Erbjudanden på färskvaror |
| 2 | Storhandlare | `BulkShopper` | `avg_basket >= 800` | Rabatt på storpack |
| 3 | Poängsamlare | `PointCollector` | `points_balance >= 5000` | Påminnelse om poängen |
| 4 | Övriga | `OtherMember` | Alla som blir kvar | Ingen kampanj just nu |

## Kampanjlistan

Kedjan vill börja med utskicket till vardagshandlarna. Listan som skrivs till fil ska ha en rad per medlem, med minst medlemsnummer, namn, stad och poängsaldo. Verktyget ska kunna skriva en lista för vilket segment som helst.

## Ogiltig data att fånga

- Tomt namn eller tomt medlemsnummer
- Negativt antal besök eller negativt poängsaldo
- Ett genomsnittligt köp som är negativt eller inte går att tolka som ett tal

## Vid redovisningen

Var beredda att förklara var gränsvärdena står i koden, och varför de inte ska upprepas inne i flera metoder.

## Guide: bygg det steg för steg

Följ stegen i ordning och kör programmet efter varje steg. Här står *vad* som ska göras och *vad som ska finnas*. Koden skriver ni själva. Den gemensamma arbetsguiden med filstruktur och arbetsfördelning finns i `guide.md`.

### Steg 1: Förbered innan ni skriver klasser (lektion 1–6)

1. Skapa en projektmapp med `customer.py`, `segments.py`, `campaign.py`, `main.py` och en CSV-fil, till exempel `members.csv`.
2. Skriv CSV-filen med rubrikraden ovan. Använd testfallen längst ner som underlag. Ni behöver minst 12 giltiga medlemmar och minst en ogiltig rad.
3. Rita på papper vilken ordning segmenten testas i och vilket fält varje regel läser: `visits_per_month` för Vardagshandlare, `avg_basket` för Storhandlare, `points_balance` för Poängsamlare.

### Steg 2: Medlemsklassen i `customer.py` (lektion 7)

- Skapa klassen `ClubMember` med de sex fälten i tabellen.
- Skriv en `__init__` som tar emot alla sex.
- Skriv en `__str__` som visar medlemsnummer, namn och stad.
- Skapa tre medlemmar i `main.py` och skriv ut dem.

### Steg 3: Validering med property (lektion 8)

- Gör `name` och `customer_id` till `@property` med `setter`. Tomt värde ska ge ett fel.
- Validera att `visits_per_month` och `points_balance` inte är negativa.
- Validera att `avg_basket` inte är negativt.

### Steg 4: Ert eget undantag (lektion 10)

- Skapa `InvalidMemberDataError` som ärver från `Exception`.
- Låt alla valideringsfel kasta det, med en text som säger vilket fält och vad som var fel.
- CSV ger bara text. Tänk på att `int()` och `float()` kan ge `ValueError` om texten inte är ett tal. Gör om det till ert undantag eller fånga båda vid inläsningen.

### Steg 5: Segmenten i `segments.py` (lektion 9)

- Skapa basklassen `Segment` med namn, beskrivning och en `matches(customer)` som subklasserna överskuggar.
- Skapa subklasserna i den här ordningen, var och en med sin egen regel:
  1. `EverydayShopper`: minst 8 besök per månad
  2. `BulkShopper`: genomsnittligt köp på minst 800 kronor
  3. `PointCollector`: minst 5000 poäng
  4. `OtherMember`: returnerar alltid `True`
- Skriv gränsvärdet som ett namn överst i varje subklass, till exempel `min_visits = 8`, och använd namnet i `matches`. Då ändrar ni bara på ett ställe.
### Steg 6: `Campaign` i `campaign.py` (lektion 8–9)

- `Campaign` äger en lista med segmenten (i rätt ordning, Övriga sist) och en lista med medlemmar.
- En metod tar en medlem och går igenom segmenten i ordning. Första segmentet som säger `True` från `matches` vinner. Ingen `isinstance`.
- Lägg till metoder som: placerar alla medlemmar, listar medlemmarna i ett valt segment och räknar hur många som hamnat i varje segment.

### Steg 7: Läs in CSV (lektion 11)

- Använd `try`/`except` runt filläsningen. En fil som saknas ska ge ett tydligt fel.
- Kontrollera rubrikraden. Saknas en kolumn avbryter ni hela inläsningen.
- Skapa en medlem per rad. Ger raden ett fel: skriv radnummer och orsak, hoppa över raden och fortsätt med nästa.

### Steg 8: Skriv kampanjlistan

- Användaren väljer ett segment. Skriv en CSV med rubrikrad och en rad per medlem: `customer_id`, `name`, `city`, `points_balance`.
- Använd `try`/`except` runt skrivningen.
- Testa med flera olika segment, inte bara “Vardagshandlare”.

### Steg 9: Huvudprogram och test

- Bygg en meny eller ett skript med: läs in fil, visa antal per segment, lista ett segment, skriv kampanjlista.
- Kör programmet med testfallen nedan och kontrollera att varje medlem hamnar rätt.

| Besök/månad | Snittköp (kr) | Poäng | Förväntat segment | Vad det testar |
| --- | --- | --- | --- | --- |
| 14 | 185.50 | 1200 | `EverydayShopper` | Vanlig vardagshandlare |
| 8 | 100 | 0 | `EverydayShopper` | Gränsen 8 besök ingår |
| 12 | 900 | 9000 | `EverydayShopper` | Matchar alla tre, men vardagshandlare ligger först |
| 7 | 800 | 100 | `BulkShopper` | Gränsen 800 kr ingår |
| 2 | 1340 | 860 | `BulkShopper` | Vanlig storhandlare |
| 1 | 210 | 5000 | `PointCollector` | Gränsen 5000 poäng ingår |
| 1 | 210 | 15400 | `PointCollector` | Många poäng, inget annat passar |
| 7 | 799.99 | 4999 | `OtherMember` | Precis under alla gränser |
| -1 | 150 | 100 | *ogiltig rad* | Negativt antal besök |

### Steg 10: Inlämning

- Var beredda att förklara frågan under “Vid redovisningen”.
- Gå igenom checklistan i gruppuppgiften innan ni lämnar in koden.
