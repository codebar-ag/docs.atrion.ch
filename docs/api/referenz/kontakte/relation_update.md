---
description: "atrion API relation_update (PATCH /relations/{id}): Ändert Felder der Beziehung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_update

`PATCH /api/atrion/v1/relations/{id}`

Ändert Felder der Beziehung. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `relation_update` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `relation.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `correspondence_to` | string: `person`, `representative`, `both` |  | Wer die Post des Kontakts bekommt: person, representative oder both; Standard aus der Art. |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `note` | string |  | Notiz |
| `reference` | string |  | Grundlage, z. B. KESB-Entscheid vom 12.02.2027 oder Vollmacht vom 10.05.2024. |
| `scope` | string: `post`, `legal` |  | post (nur Post) oder legal (vertritt rechtlich); Standard aus der Art. Nur zur Information. |
