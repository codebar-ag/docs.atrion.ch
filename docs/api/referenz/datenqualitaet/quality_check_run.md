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
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `background` | boolean |  | Innert der nächsten Minuten ausführen; bis dahin ist run_requested true. False: jetzt ausführen und antworten, wenn sie fertig ist; eine Prüfung, die ein Register online abfragt, läuft trotzdem im Hintergrund. |
