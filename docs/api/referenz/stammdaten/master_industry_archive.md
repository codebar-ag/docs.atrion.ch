---
description: "atrion API master_industry_archive (POST /master_industries/{id}/archive): Archiviert eine Branche oder einen Beruf."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_industry_archive

`POST /api/atrion/v1/master_industries/{id}/archive`

Archiviert eine Branche oder einen Beruf. Der Datensatz bleibt gespeichert und lässt sich wiederherstellen; nichts wird gelöscht.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_industry_archive` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `master_industry.archive` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
