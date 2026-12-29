---
description: "atrion API relation_create (POST /relations): Legt eine Beziehung an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_create

`POST /api/atrion/v1/relations`

Legt eine Beziehung an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `relation_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `relation.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `contact` | Wert: Id oder Code | ja | Der vertretene Kontakt, z. B. die verbeiständete Person: seine Id. |
| `correspondence_to` | string: `person`, `representative`, `both` |  | Wer die Post des Kontakts bekommt: person, representative oder both; Standard aus der Art. |
| `date_start` | date |  | Seit; Standard heute. |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `note` | string |  | Notiz |
| `reference` | string |  | Grundlage, z. B. KESB-Entscheid vom 12.02.2027 oder Vollmacht vom 10.05.2024. |
| `related_contact` | Wert: Id oder Code | ja | Die vertretende Person, z. B. der Beistand: ihre Id. |
| `relation_type` | Wert: Id oder Code (`deputy`, `guardian`, `parents`, `attorney`, `executor`, `spouse`, `registered_partner`, `life_partner`) | ja | Art: Id oder Code von atrion.master.relation.type, z. B. deputy. |
| `scope` | string: `post`, `legal` |  | post (nur Post) oder legal (vertritt rechtlich); Standard aus der Art. Nur zur Information. |
