---
description: "atrion API batch (POST /batch): Bis zu 500 Operationen ausführen"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# batch

`POST /api/atrion/v1/batch`

Die Einträge laufen der Reihe nach, jeder in einem eigenen Savepoint: Ein fehlgeschlagener Eintrag hält die anderen nicht auf. Ein Ergebnis je Eintrag. Eine Begrenzung der Anfragen zählt den Stapel einmal. Mit einem Idempotency-Key lässt sich derselbe Sammelaufruf noch einmal schicken: Erfolgreiche Einträge laufen nicht zweimal, ihre Ergebnisse kommen zurück; fehlgeschlagene laufen neu.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | je nach Operation |
| Art | – |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `dry_run_session` | string |  | Nur mit dry_run: derselbe Schlüssel in jedem Sammelaufruf eines Testlaufs. Ein späterer Sammelaufruf erkennt dann die Kontakte als Dubletten, die ein früherer angelegt hätte. |
| `entries` | Liste von object | ja |  |
