# REST API Client

## Beskrivning

Detta projekt är ett Python-program som kommunicerar
med ett REST API med hjälp av biblioteket requests.

Programmet använder JSONPlaceholder som test-API.

## Funktioner

- GET - Hämta användare.
- POST - Skapa en användare.
- PUT - Uppdatera en användare.
- DELETE - Ta bort en användare.
- Interaktiv meny.
- Validering av användarens inmatning.
- Felhantering vid anslutningsproblem.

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

## Testning

Programmet har testats i Kali Linux.
Alla fyra HTTP-metoder har testats.
Felaktig inmatning och anslutningsfel har också testats.

JSONPlaceholder är ett test-API.
Ändringar sparas därför inte permanent.

## Utvecklare

Shahad Al-kazzaz
