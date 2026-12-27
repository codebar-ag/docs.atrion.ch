---
description: "atrion API ai_usage_record (POST /op/ai_usage.record): Protokolliert einen Aufruf eines KI-Providers, den ein Client selbst gemacht hat: Verwendung, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_usage_record

`POST /api/atrion/v1/op/ai_usage.record`

Protokolliert einen Aufruf eines KI-Providers, den ein Client selbst gemacht hat: Verwendung, Provider, Modell und die Tokens von Frage und Antwort, dazu, falls der Client sie schickt, Status, Dauer, Frage, Antwort, Fehler und den Datensatz, um den es ging. atrion entfernt Schlüssel und Tokens aus den Texten, kürzt sie und leert sie nach den Tagen unter KI › Einstellungen (oder behält nur die Zahlen). Nur atrion Administrator, dasselbe Recht wie bei ai_use.credentials.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_usage_record` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ai_usage.record` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `use` | string | ja | Code der Verwendung, für die der Aufruf war, z. B. import_assist. |
| `provider` | uuid | ja | Id des aufgerufenen Providers, wie ai_use.credentials sie gab. |
| `model` | string | ja | Das Modell, das geantwortet hat. |
| `input_tokens` | integer | ja | Tokens der Frage, auch zwischengespeicherte, wie der Provider sie gezählt hat. |
| `output_tokens` | integer |  | Tokens der Antwort (Denken inbegriffen); 0 bei einem Embedding. |
| `called_at` | date-time |  | Wann der Provider aufgerufen wurde (ISO 8601); leer: jetzt. |
| `source` | string |  | App oder Funktion, die aufgerufen hat, z. B. importer. |
| `status` | string: `ok`, `error` |  | ok: Der Provider hat geantwortet; error: Er hat nicht geantwortet (Fehlerstatus, keine Antwort, Zeitüberschreitung). |
| `duration_ms` | integer |  | Dauer des Aufrufs in Millisekunden. |
| `request` | string |  | Was an den Provider ging (Anweisungen und Frage), ohne den Schlüssel. atrion entfernt, was wie ein Schlüssel oder Token aussieht, behält 50'000 Zeichen und leert den Text nach den Tagen unter KI › Einstellungen. |
| `response` | string |  | Was der Provider geantwortet hat; aufbewahrt wie request. |
| `error` | string |  | Warum der Aufruf fehlschlug; aufbewahrt wie request, 2'000 Zeichen. |
| `provider_request_id` | string |  | Id, die der Provider dem Aufruf gab (z. B. chatcmpl-…, msg_…), um ihn beim Provider zu finden. |
| `record_model` | string |  | Technischer Name des Datensatzes von atrion, um den es beim Aufruf ging, z. B. res.partner. |
| `record_id` | Objekt |  | Id dieses Datensatzes: seine UUID oder die Nummer eines Eintrags eines Schweizer Registers. |
| `record_label` | string |  | Worum es beim Aufruf ging, in den Worten des Clients, z. B. ein Datensatz des Imports, der noch nicht in atrion ist. |
