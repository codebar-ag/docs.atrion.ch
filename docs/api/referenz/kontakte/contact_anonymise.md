---
description: "atrion API contact_anonymise (POST /contacts/{id}/anonymise): Löscht die Personendaten eines Kontakts endgültig (Art."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_anonymise

`POST /api/atrion/v1/contacts/{id}/anonymise`

Löscht die Personendaten eines Kontakts endgültig (Art. 32 DSG): Name, Adressen, Kommunikation, Bankkonten und Verlauf werden geleert, und der Kontakt wird archiviert. Abgelehnt, solange eine Verwendung läuft oder eine Aufbewahrung dauert. Nur für Personen mit dem Recht atrion Administrator, und erst, wenn es in den Einstellungen eingeschaltet ist.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_anonymise` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `contact.anonymise` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `number` | string | ja | Die Nummer des Kontakts, zur Bestätigung: Es lässt sich nicht rückgängig machen. |
| `request` | uuid | ja | Das Begehren der Person um Löschung, mit geprüfter Identität. |
