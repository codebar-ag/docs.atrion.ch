---
description: "atrion API contact_merge (POST /contacts/{id}/merge): Führt Duplikate mit der Zusammenführung von Odoo zu einem Kontakt zusammen: Mitgliedschaften, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_merge

`POST /api/atrion/v1/contacts/{id}/merge`

Führt Duplikate mit der Zusammenführung von Odoo zu einem Kontakt zusammen: Mitgliedschaften, Adressen, Kommunikation, Bankkonten, Mandate und Verlauf gehen an den Kontakt, der bleibt, die Duplikate werden gelöscht. Ihre Nummern und Importschlüssel bleiben bei ihm, damit ein späterer Importlauf sie nicht neu anlegt. Abgelehnt, solange zwei von ihnen gleichzeitig Mitglied derselben Partei sind. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_merge` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `contact.merge` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `merge_ids` | Liste von uuid | ja | Ids der Duplikate, die in ihn zusammengeführt werden, eines oder zwei. Sie werden danach gelöscht. |
