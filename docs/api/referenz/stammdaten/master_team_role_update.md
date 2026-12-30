---
description: "atrion API master_team_role_update (PATCH /master_team_roles/{id}): Ändert Felder einer Rolle im Team."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_team_role_update

`PATCH /api/atrion/v1/master_team_roles/{id}`

Ändert Felder einer Rolle im Team. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_team_role_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `master_team_role.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `code` | string |  | Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `is_clerk` | boolean |  | Personen mit dieser Rolle machen die tägliche Arbeit: Aufgaben der Mandate gehen zuerst an sie. |
| `is_responsible` | boolean |  | Personen mit dieser Rolle verantworten die Mandate des Teams: Sie werden um Aktivierung gebeten und zuerst erinnert. |
| `name` | string |  | Name |
| `sequence` | integer |  | Reihenfolge |
