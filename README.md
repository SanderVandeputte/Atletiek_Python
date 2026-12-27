# Atletiekapplicatie

Een command line applicatie om atleten, wedstrijden en resultaten uit de atletiek op te zoeken en aan te passen. De gegevens worden opgeslagen in een SQLite-database.

Doel: een atletiekclub kan met deze tool de resultaten van de ingeschreven atleten bijhouden. De trainer kan direct de persoonlijke records en ranglijst per discipline opvragen, waardoor hij/zij gerichtere oefeningen kan geven. De resultaten kunnen ook als Excel-rapport worden geëxporteerd, wat alles overzichtelijk maakt.

## Functionaliteiten

**Atleten**
- Alle atleten tonen
- Atleet zoeken op naam of club
- Persoonlijke records van gekozen atleet

**Wedstrijden**
- Alle wedstrijden tonen
- Wedstrijden zoeken op locatie
- Wedstrijden zoeken op maand

**Resultaten**
- Alle resultaten tonen
- Ranglijst per discipline
- Rapport exporteren naar CSV

**Admin (wachtwoord vereist)**
- Atleet toevoegen
- Club van atleet wijzigen
- Wedstrijd toevoegen
- Resultaat toevoegen


## Databasestructuur

De database heeft drie tabellen. Datums worden geschreven als `DD-MM-YYYY`, bijvoorbeeld `27-12-2026`.
De eenheid bij een resultaat is `s` (seconden, bij loopnummers) of `m` (meter, bij spring- en werpnummers).

### Tabel: `atleten`

| Kolom         | Type    |
|---------------|---------|
| `atleet_id`   | INTEGER |
| `voornaam`    | TEXT    |
| `achternaam`  | TEXT    |
| `geboortedatum` | TEXT  |
| `club`        | TEXT    |


### Tabel: `wedstrijden`


| Kolom          | Type    |
|----------------|---------|
| `wedstrijd_id` | INTEGER |
| `naam`         | TEXT    |
| `locatie`      | TEXT    |
| `datum`        | TEXT    |


### Tabel: `resultaten`

| Kolom          | Type    |
|----------------|---------|
| `resultaat_id` | INTEGER |
| `atleet_id`    | INTEGER |
| `wedstrijd_id` | INTEGER |
| `discipline`   | TEXT    |
| `prestatie`    | REAL    |
| `eenheid`      | TEXT    |


## Installatieinstructies
```
git clone https://github.com/SanderVandeputte/Atletiek_Python.git
cd Atletiek_Python
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```


## Voorbeelden instellingsbestanden

De instellingen staan in een bestand `.env`. Dit bestand zit niet in Git, maar er is een voorbeeld: `.env.voorbeeld`.
Maak een kopie met de naam `.env`:

```
copy .env.voorbeeld .env
```

Open `.env` om de waarden aan te passen als dat nodig is:

- DB_DATABASE: pad naar de SQLite-database. Plaats de meegeleverde database in de projectmap
- RAPPORT_MAP: de map waarin het CSV-bestand wordt opgeslagen.
- ADMIN_WACHTWOORD: het wachtwoord voor het admin-panel. In het voorbeeld is dit `zelf_gekozen_wachtwoord`


## Database
Plaats het bestand `database_SV.db` in de projectmap, naast main.py
Als de database ergens anders staat, dan pas je in het .env bestand het onderdeel DB_DATABASE aan naar de gekozen locatie


## Uitvoeren

Start de applicatie altijd vanuit de projectmap:

```
python main.py
```


## Projectstructuur
- `main.py`: startpunt, leest .env in.
- `domain_layer/klasses.py`: de klassen Atleet, Wedstrijd en Resultaat
- `data_layer/database.py`: alle SQL en verbinding met de database
- `service_layer/atletiek_service.py`: controle van gegevens en CSV-rapport
- `ui_layer/menu.py`: de menu's in de terminal

