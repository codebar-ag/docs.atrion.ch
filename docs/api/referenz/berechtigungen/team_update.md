---
description: "atrion API team_update (PATCH /teams/{id}): Ändert Felder des Teams."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_update

`PATCH /api/atrion/v1/teams/{id}`

Ändert Felder des Teams. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `team_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `team.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler läuft die Anfrage neu. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `clerk_user` | Wert: Id oder Code |  | Sachbearbeitung |
| `code` | string |  | Fester Kurzschlüssel des Teams, z. B. seine Nummer in Rimo (``verwgebiet``). |
| `email` | string |  | E-Mail |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `management_units` | Liste von Wert: Id oder Code |  | Die Verwaltungen, für die das Team arbeitet. |
| `members` | Liste von Wert: Id oder Code |  | Mitglieder |
| `name` | string |  | Name |
| `phone` | string |  | Telefon |
| `responsible_user` | Wert: Id oder Code |  | Verantwortung |
| `sequence` | integer |  | Reihenfolge |
