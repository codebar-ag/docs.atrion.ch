---
description: "atrion API privacy_request_update (PATCH /privacy_requests/{id}): Ändert Felder des Datenschutzbegehrens."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_update

`PATCH /api/atrion/v1/privacy_requests/{id}`

Ändert Felder des Datenschutzbegehrens. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `privacy_request_update` |
| Recht | atrion_privacy.group_person_export |
| Art | schreibend |
| Operation | `privacy_request.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `contact` | Wert: Id oder Code |  | Der Kontakt, der das Begehren stellt, eine Person oder eine Firma. |
| `date_due` | date |  | 30 Tage nach dem Eingang; später nur, wenn es der Person mitgeteilt wurde. |
| `date_received` | date |  | Eingegangen am |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `kind` | string: `access`, `rectification`, `erasure` |  | Was die Person verlangt: Auskunft oder die Berichtigung oder Löschung von Daten. |
| `note` | string |  | Notiz |
| `reason` | string |  | Warum die Stammdaten ändern. Pflicht, sobald der Datensatz kein Entwurf mehr ist und eines davon ändert: contact, date_received, kind. Gespeichert nur, wenn sich eines davon ändert. |
| `responsible` | Wert: Id oder Code |  | Erhält die fällige Aktivität. |
