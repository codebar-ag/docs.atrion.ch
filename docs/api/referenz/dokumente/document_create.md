---
description: "atrion API document_create (POST /documents): Legt ein Dokument an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_create

`POST /api/atrion/v1/documents`

Legt ein Dokument an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `document.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `content` | string |  | Die Datei in Base64. Beim Ändern wird sie zur neuen Fassung; die früheren bleiben erhalten. |
| `date` | date |  | Datum des Dokuments; Standard heute. |
| `links` | Liste von object | ja | Datensätze eines Mandats, zu denen das Dokument gehört; der erste ist der wichtigste. |
| `media_type` | string |  | Medientyp der Datei, z. B. application/pdf; zählt nur, wenn die Datei selbst nicht zeigt, was sie ist. |
| `name` | string | ja | Dateiname mit Endung, z. B. Hausordnung.pdf. |
| `sender` | Wert: Id oder Code |  | Partei, die das Dokument geschickt hat: ihre Id. |
| `type` | Wert: Id oder Code (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) | ja | Dokumentart: Id oder Code von atrion.document.type, z. B. house_rules. |
| `valid_until` | date |  | Letzter Tag, an dem das Dokument gilt. |
