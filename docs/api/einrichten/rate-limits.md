---
description: "Rate-Limits in atrion: begrenzen, wie viele Anfragen über REST, MCP und OAuth pro Person, Client oder Adresse erlaubt sind."
---

# Rate-Limits

Festlegen, wie viele Anfragen ein Programm oder eine Person in einer bestimmten Zeit an atrion senden darf.

## Wer darf das

Personen mit der Rolle **atrion Administrator**.

## Schritte

1. Öffne **Administration › Schnittstellen › API › Rate-Limits** (dieselbe Liste steht unter **Administration › Schnittstellen › MCP › Rate-Limits**). Jede Zeile ist eine Grenze: für welche Schnittstelle, gezählt je Person, API-Client oder IP-Adresse, für Lesen oder Schreiben, wie viele Anfragen erlaubt sind und in welchem Zeitfenster (in Sekunden). Mit dem Schalter **Aktiv** schaltest du sie ein oder aus.

    ![Öffne Administration › Schnittstellen › API › Rate-Limits](../../assets/screenshots/rate-limits/01-liste.png)

## Hinweise

- Wird eine Grenze überschritten, lehnt atrion weitere Anfragen kurz ab und sagt dem Programm, wann es weitermachen kann.
- Ein Stapel (`/batch`) zählt als eine Anfrage.
- Braucht ein Programm wie der Importer mehr Anfragen, lege Grenzen nur für seinen Benutzer an. Sie ersetzen für ihn die allgemeinen Grenzen.
