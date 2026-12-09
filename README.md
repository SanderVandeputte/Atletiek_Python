\# Atletiek applicatie





Command-line applicatie om atleten, wedstrijden en resultaten in de atletiek bij te houden in een SQLite-database.



\## Functionaliteiten

* atleten tonen en zoeken
* atleten toevoegen en hun club wijzigen
* Resultaten toevoegen aan een wedstrijd
* Persoonlijke records per disciplone tonen
* Rapport van alle resultaten exporteren naar CSV





\## Databasestructuur



\### Tabel: atleten



|**Kolom**|**Type**|
|-|-|
|atleet\_id|INTEGER|
|voornaam|TEXT|
|achternaam|TEXT|
|geboortedatum|TEXT|
|club|TEXT|





\### Tabel: wedstrijden



|**Kolom**|**Type**|
|-|-|
|wedstrijd\_id|INTEGER|
|naam|TEXT|
|datum|TEXT|
|locatie|TEXT|





\### Tabel: resultaten



|**Kolom**|**Type**|
|-|-|
|resultaat\_id|INTEGER|
|atleet\_id|INTEGER|
|wedstrijd\_id|INTEGER|
|discipline|TEXT|
|prestatie|REAL|
|eenheid|TEXT|





\## Installatieinstructies







\## Voorbeelden instellingsbestanden







\## datastructuur

