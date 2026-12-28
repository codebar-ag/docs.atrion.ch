---
description: "atrion API document_target_create (POST /document_targets): Legt ein benötigtes Dokument an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_target_create

`POST /api/atrion/v1/document_targets`

Legt ein benötigtes Dokument an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_target_create` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `document_target.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `kind` | string: `mandate`, `property`, `unit` | ja | Art des Datensatzes, der das Dokument haben soll: Mandat, Liegenschaft oder Objekt. |
| `notice_days` | integer |  | Tage vor dem Ende der Gültigkeit, ab denen das Dokument als bald ablaufend gilt; Standard 60. |
| `type` | Wert: Id oder Code (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) | ja | Dokumentart: Id oder Code von atrion.document.type, z. B. insurance. |
