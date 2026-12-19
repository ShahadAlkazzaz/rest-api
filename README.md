# REST API Client

## Beskrivning

Detta projekt är ett Python-program som kommunicerar
med REST API:er med hjälp av biblioteket requests.

Programmet använder JSONPlaceholder som test-API
och ett lokalt demo-API för att testa ett flerstegsflöde.

## Funktioner

- GET - Hämta användare.
- POST - Skapa en användare.
- PUT - Uppdatera en användare.
- DELETE - Ta bort en användare.
- Konfigurera API-adress och endpoint.
- Göra flera automatiska requests i rad.
- Skicka parametrar till ett API.
- Ta emot och hantera JSON-svar.
- Hämta en demo-flagga.
- Interaktiv meny.
- Validering av användarens inmatning.
- Felhantering med try/except.

## Projektstruktur

- rest-api.py - Programmets huvudfil.
- demo_api.py - Lokalt API för testning av flerstegsflödet.
- requirements.txt - Projektets beroenden.
- README.md - Dokumentation.
- .gitignore - Filer som inte ska laddas upp till GitHub.

## Krav

- Python 3
- requests

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Starta programmet

```bash
python rest-api.py
```

## Användning

1. Get users
2. Create user
3. Update user
4. Delete user
5. Exit
6. Configure API
7. Get demo flag

## Konfigurera API

Med alternativ 6 kan användaren ange API-adress
och endpoint.

Exempel:

- API URL: https://jsonplaceholder.typicode.com
- Endpoint: users

## Flerstegs-API

Med alternativ 7 startar programmet ett lokalt demo-API.

1. Programmet skickar en request till /start.
2. API:t returnerar en referens i JSON-format.
3. Programmet skickar referensen som parameter till /finish.
4. API:t kontrollerar referensen och returnerar en demo-flagga.

Hela processen sker automatiskt.

Exempel på resultat:

```
Status code: 200
Status code: 200
Demo flag: FLAG{API_TEST_SUCCESS}
```

## Testning

Programmet har testats i Kali Linux.

Följande funktioner har testats med lyckat resultat:

- GET
- POST
- PUT
- DELETE
- Konfigurering av API
- Validering av felaktigt användar-ID
- Flera automatiska requests i rad
- Hämtning av demo-flaggan

JSONPlaceholder är ett test-API.
Ändringar sparas därför inte permanent.

Eftersom skolans API inte kunde nås vid testningen
användes ett lokalt demo-API för flerstegsflödet.
Flaggan är därför en demo-flagga och inte skolans
originalflagga.

## Utvecklare

Shahad Al-kazzaz
