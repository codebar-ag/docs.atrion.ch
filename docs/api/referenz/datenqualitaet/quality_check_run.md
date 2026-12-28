---
description: "atrion API quality_check_run (POST /quality_checks/{id}/run): Führt eine Datenprüfung aus, auch eine ausgeschaltete."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_check_run

`POST /api/atrion/v1/quality_checks/{id}/run`

Führt eine Datenprüfung aus, auch eine ausgeschaltete. Ihre Befunde stehen danach in quality_finding.search; ein Fehler bleibt in last_error der Prüfung. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `quality_check_run` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `quality_check.run` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler läuft die Anfrage neu. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `background` | boolean |  | Läuft in den nächsten Minuten; bis dahin ist run_requested true. False: läuft sofort und antwortet am Ende, was Minuten dauern kann, wenn die Prüfung ein Register online fragt. |
