---
description: "atrion API contact_update_from_zefix (POST /contacts/{id}/update_from_zefix): Aktualisiert ein Unternehmen aus ZEFIX, dem zentralen Firmenindex der …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_update_from_zefix

`POST /api/atrion/v1/contacts/{id}/update_from_zefix`

Aktualisiert ein Unternehmen aus ZEFIX, dem zentralen Firmenindex der Schweizer Handelsregister: nach seiner UID, sonst nach seinem Namen, wenn genau ein Eintrag genau diesen Namen trägt. Schreibt Name, UID, Handelsregisternummer, Rechtsform, Adresse und Registerstatus; die Aktualisierung wird beim Kontakt protokolliert. Nicht gefunden, wenn ZEFIX keinen solchen Eintrag hat; abgelehnt für eine Ansprechperson oder wenn der ZEFIX-Zugang in den Einstellungen nicht gesetzt ist.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_update_from_zefix` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `contact.update_from_zefix` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
