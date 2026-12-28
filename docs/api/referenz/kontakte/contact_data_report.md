---
description: "atrion API contact_data_report (POST /contacts/{id}/data_report): Erstellt die vollständige Auskunft über eine Person nach Art."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_data_report

`POST /api/atrion/v1/contacts/{id}/data_report`

Erstellt die vollständige Auskunft über eine Person nach Art. 25 des Datenschutzgesetzes: Verantwortliche, alle Personendaten, Zwecke, Herkunft, Empfänger, Aufbewahrung und Änderungen. Das PDF wird bei der Person abgelegt und protokolliert. Nur für Personen mit dem Recht zum Export.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_data_report` |
| Recht | atrion_privacy.group_person_export |
| Art | schreibend |
| Operation | `contact.data_report` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `format` | string: `pdf`, `json` |  | pdf: Brief und Auskunft als PDF, abgelegt bei der Person. json: nur die Daten, nichts wird abgelegt. |
| `language` | string: `de_CH`, `fr_CH`, `it_IT`, `en_GB` |  | Sprache der Auskunft; Standard jene des Kontakts. |
| `request` | uuid |  | Das Begehren, das damit beantwortet wird, mit geprüfter Identität; das abgelegte PDF wird damit verknüpft. |
