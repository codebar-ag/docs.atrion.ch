---
description: "atrion API reference_rate_update (PATCH /reference_rates/{id}): Ändert Felder des Referenzzinssatzes."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# reference_rate_update

`PATCH /api/atrion/v1/reference_rates/{id}`

Ändert Felder des Referenzzinssatzes. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `reference_rate_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `reference_rate.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_start` | date |  | Erster Tag, an dem der Satz gilt; er gilt bis zum nächsten. |
| `rate` | number |  | Satz in Prozent, in Schritten von 0.25. |
| `source_url` | string |  | Publikation des Bundesamts für Wohnungswesen (BWO); fehlt sie, die Seite des Amts. |
