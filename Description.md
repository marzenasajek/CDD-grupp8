# Projektbeskrivning: Kundklubben

Vårt projekt är ett Python-program som hanterar en kundklubb och skapar kampanjlistor. Medlemsuppgifterna läses från en CSV-fil med bland annat medlemsnummer, namn, stad, antal besök per månad, genomsnittligt köpbelopp och poängsaldo.

Vi skapade klassen `ClubMember` för att representera en giltig medlem. Klassen kontrollerar att obligatoriska uppgifter finns och att numeriska värden är giltiga. Om en CSV-rad innehåller fel visar programmet ett meddelande och hoppar över raden när medlemmarna delas in i segment.

Giltiga medlemmar delas in i fyra segment i prioritetsordning:

1. **Vardagshandlare** – minst åtta besök per månad.
2. **Storhandlare** – ett genomsnittligt köp på minst 800 kronor.
3. **Poängsamlare** – minst 5 000 poäng.
4. **Övriga** – medlemmar som inte passar i något av de tidigare segmenten.

Programmet använder det första segment vars villkor medlemmen uppfyller. Menyn kan läsa in och visa raderna från CSV-filen, visa antal medlemmar per segment, lista medlemmarna i ett valt segment och skriva en kampanjlista till en ny CSV-fil.

Vår testfil innehåller 19 medlemsrader: 13 giltiga och 6 ogiltiga. Alla rader visas när CSV-filen läses in, men endast de giltiga medlemmarna används i segmenten. Kampanjlistan innehåller medlemsnummer, namn, stad och poängsaldo.