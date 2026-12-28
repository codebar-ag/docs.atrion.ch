---
description: "atrion API ai_usage_record (POST /op/ai_usage.record): Hält einen Aufruf eines KI-Providers fest, den ein Client selbst mit einem eigenen Schlüssel gemacht …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_usage_record

`POST /api/atrion/v1/op/ai_usage.record`

Hält einen Aufruf eines KI-Providers fest, den ein Client selbst mit einem eigenen Schlüssel gemacht hat: Verwendung, Provider, Modell und die Tokens von Frage und Antwort und, wenn der Client sie sendet, Status, Dauer, Frage, Antwort, Fehler und den Datensatz, um den es ging. atrion entfernt Schlüssel und Tokens aus den Texten, kürzt sie und leert sie nach den Tagen, die unter KI › Einstellungen gesetzt sind (oder behält nur die Zahlen). Die Kosten ergeben sich aus der Preisliste von atrion. Nur atrion Administrator, dasselbe Recht wie bei ai.ask. Ein Aufruf von ai.ask ist bereits festgehalten.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_usage_record` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ai_usage.record` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler läuft die Anfrage neu. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `cache_read_tokens` | integer |  | Teil von input_tokens, den der Provider aus seinem Cache gelesen hat (OpenAI: cached_tokens, Anthropic: cache_read_input_tokens); er hat einen eigenen Preis. |
| `cache_write_tokens` | integer |  | Teil von input_tokens, den der Provider in seinen Cache geschrieben hat (OpenAI: cache_write_tokens, Anthropic: cache_creation_input_tokens). |
| `called_at` | date-time |  | Wann der Provider aufgerufen wurde (ISO 8601); leer: jetzt. |
| `duration_ms` | integer |  | Dauer des Aufrufs in Millisekunden. |
| `error` | string |  | Warum der Aufruf fehlschlug; aufbewahrt wie request, 2'000 Zeichen. |
| `input_tokens` | integer | ja | Tokens der Frage, auch zwischengespeicherte, wie der Provider sie gezählt hat. |
| `model` | string | ja | Das Modell, das geantwortet hat. |
| `output_tokens` | integer |  | Tokens der Antwort (Denken inbegriffen); 0 bei einem Embedding. |
| `pages` | integer |  | Seiten, die der Provider gelesen hat, bei einem Modell mit Preis je Seite (Mistral OCR: pages_processed). |
| `provider` | uuid | ja | Id des aufgerufenen Providers, einer aus ai_provider.search. |
| `provider_request_id` | string |  | Id, die der Provider dem Aufruf gab (z. B. chatcmpl-…, msg_…), um ihn beim Provider zu finden. |
| `record_id` | Objekt |  | Id dieses Datensatzes: seine UUID oder die Nummer eines Eintrags eines Schweizer Registers. |
| `record_label` | string |  | Worum es beim Aufruf ging, in den Worten des Clients, z. B. ein Datensatz des Imports, der noch nicht in atrion ist. |
| `record_model` | string |  | Technischer Name des Datensatzes von atrion, um den es beim Aufruf ging, z. B. res.partner. |
| `request` | string |  | Was an den Provider ging (Anweisungen und Frage), ohne den Schlüssel. atrion entfernt, was wie ein Schlüssel oder Token aussieht, behält 50'000 Zeichen und leert den Text nach den Tagen unter KI › Einstellungen. |
| `response` | string |  | Was der Provider geantwortet hat; aufbewahrt wie request. |
| `source` | string |  | App oder Funktion, die aufgerufen hat, z. B. importer. |
| `status` | string: `ok`, `error` |  | ok: Der Provider hat geantwortet; error: Er hat nicht geantwortet (Fehlerstatus, keine Antwort, Zeitüberschreitung). |
| `use` | string | ja | Code der Verwendung, für die der Aufruf war, z. B. import_assist. |
