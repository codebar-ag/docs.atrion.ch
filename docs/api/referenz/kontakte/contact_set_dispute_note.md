---
description: "atrion API contact_set_dispute_note (POST /contacts/{id}/set_dispute_note): Erfasst den Einwand der Person gegen Daten eines Kontakts; null entfernt ihn."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_set_dispute_note

`POST /api/atrion/v1/contacts/{id}/set_dispute_note`

Erfasst den Einwand der Person gegen Daten eines Kontakts; null entfernt ihn. Das ist der Bestreitungsvermerk von Art. 32 Abs. 3 DSG, für Daten, deren Richtigkeit sich nicht beweisen lässt oder die bleiben müssen, obwohl die Person sie löschen lassen will.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_set_dispute_note` |
| Recht | atrion_privacy.group_person_export |
| Art | schreibend |
| Operation | `contact.set_dispute_note` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `note` | string oder null | ja | Was die Person für falsch hält; null entfernt den Einwand. |
