---
description: "Rate-Limits in atrion: begrenzen, wie viele Anfragen über REST, MCP und OAuth pro Person, Client oder Adresse erlaubt sind."
---

# Rate-Limits

Festlegen, wie viele Anfragen ein Programm oder eine Person in einer bestimmten Zeit an atrion senden darf.

## Wer darf das

Personen mit der Rolle **atrion Administrator**.

## Schritte

1. Öffne **API & MCP › Rate-Limits**. Jede Zeile ist eine Grenze: für welche Schnittstelle, gezählt je Person, API-Client, Import-Client oder IP-Adresse, für Lesen oder Schreiben, wie viele Anfragen erlaubt sind und in welchem Zeitfenster (in Sekunden). Mit dem Schalter **Aktiv** schaltest du sie ein oder aus.

    ![Öffne API & MCP › Rate-Limits](../../../assets/screenshots/rate-limits/01-liste.png)

## Hinweise

- Wird eine Grenze überschritten, lehnt atrion weitere Anfragen kurz ab und sagt dem Programm, wann es weitermachen kann.
- Für Importe gelten höhere Grenzen, ein Stapel zählt als eine Anfrage.
