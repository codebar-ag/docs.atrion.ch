---
description: "atrion API ai_closing_close (POST /op/ai_closing.close): Schliesst einen Monat ab: hält seine KI-Nutzung und Kosten endgültig für die Rechnung fest."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_closing_close

`POST /api/atrion/v1/op/ai_closing.close`

Schliesst einen Monat ab: hält seine KI-Nutzung und Kosten endgültig für die Rechnung fest. Abgelehnt, solange ein Aufruf des Monats keinen Preis hat; ein erst danach protokollierter zählt im nächsten offenen Monat. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_closing_close` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ai_closing.close` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `month` | date | ja | Erster Tag des Monats, der abgeschlossen wird; der Monat ist vorbei. |
