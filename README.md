# Bibly

Dette er et prosjekt osm følger forelesningene med noen oppgaver som man skal gjøre i prosjektet

## Starte opp bibly på din lokale maskin

Først hent prosjektet fra github

```sh
git pull github-lenke
```

For å kjøre bibly lokalt så burde du ha en virtualenv for å ha ikke ha globale versjoner av dependencies du laster ned.

```sh
# Bruk denne hvis du vil bare ha nyeste versjon av python
uv venv

# Bruk denne hvis du vil bruke samme python versjon som jeg bruke under utviklingen av bibly
uv venv ---python 3.13.7

# Installer dependencies
uv pip install -r requirements.txt
```

Nå kan du kjøre prosjektet, fårst naviger inn i bibly mappa og så kjør dev-serveren

```sh
cd bibly

uv run manage.py runserver
```

Nå kjører serveren din lokalt på port 8000
