# Atletiekapplicatie

Command-lineapplicatie om atleten, wedstrijden en resultaten in de atletiek bij te houden in een SQLite-database.

## Functionaliteiten

<<<<<<< HEAD


Command-line applicatie om atleten, wedstrijden en resultaten in de atletiek bij te houden in een SQLite-database.
=======
- Atleten tonen en zoeken
- Atleten toevoegen en hun club wijzigen
- Resultaten toevoegen aan een wedstrijd
- Persoonlijke records per discipline tonen
- Rapport van alle resultaten exporteren naar CSV
>>>>>>> 22df958bbf83eb04a277f45209d5d359718ed3d3

## Databasestructuur

### Tabel: `atleten`

| Kolom         | Type    |
|---------------|---------|
| `atleet_id`   | INTEGER |
| `voornaam`    | TEXT    |
| `achternaam`  | TEXT    |
| `geboortedatum` | TEXT  |
| `club`        | TEXT    |

<<<<<<< HEAD
* atleten tonen en zoeken
* atleten toevoegen en hun club wijzigen
* Resultaten toevoegen aan een wedstrijd
* Persoonlijke records per disciplone tonen
* Rapport van alle resultaten exporteren naar CSV
=======
### Tabel: `wedstrijden`
>>>>>>> 22df958bbf83eb04a277f45209d5d359718ed3d3

| Kolom          | Type    |
|----------------|---------|
| `wedstrijd_id` | INTEGER |
| `naam`         | TEXT    |
| `datum`        | TEXT    |
| `locatie`      | TEXT    |

<<<<<<< HEAD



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
=======
### Tabel: `resultaten`
>>>>>>> 22df958bbf83eb04a277f45209d5d359718ed3d3

| Kolom          | Type    |
|----------------|---------|
| `resultaat_id` | INTEGER |
| `atleet_id`    | INTEGER |
| `wedstrijd_id` | INTEGER |
| `discipline`   | TEXT    |
| `prestatie`    | REAL    |
| `eenheid`      | TEXT    |
