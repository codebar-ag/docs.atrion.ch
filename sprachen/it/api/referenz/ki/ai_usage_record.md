---
description: "atrion API ai_usage_record (POST /op/ai_usage.record): Registra una chiamata a un provider di IA fatta da un client stesso: utilizzo, provider, modello e …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_usage_record

`POST /api/atrion/v1/op/ai_usage.record`

Registra una chiamata a un provider di IA fatta da un client stesso: utilizzo, provider, modello e token di domanda e risposta e, se il client li invia, stato, durata, domanda, risposta, errore e il record interessato. atrion rimuove chiavi e token dai testi, li accorcia e li svuota dopo i giorni impostati in IA › Impostazioni (o conserva solo i numeri). I costi derivano dal listino di atrion. Solo atrion Administrator, lo stesso diritto di ai_use.credentials.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_usage_record` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `ai_usage.record` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `use` | string | sì | Codice dell'utilizzo a cui serviva la chiamata, p. es. import_assist. |
| `provider` | uuid | sì | Id del provider chiamato, come fornito da ai_use.credentials. |
| `model` | string | sì | Il modello che ha risposto. |
| `input_tokens` | integer | sì | Token della domanda, inclusi quelli in cache, come li ha contati il provider. |
| `cache_read_tokens` | integer |  | Parte di input_tokens che il provider ha letto dalla sua cache (OpenAI: cached_tokens, Anthropic: cache_read_input_tokens); ha un prezzo proprio. |
| `cache_write_tokens` | integer |  | Parte di input_tokens che il provider ha scritto nella sua cache (OpenAI: cache_write_tokens, Anthropic: cache_creation_input_tokens). |
| `output_tokens` | integer |  | Token della risposta (ragionamento incluso); 0 per un embedding. |
| `pages` | integer |  | Pagine lette dal provider, per un modello con prezzo per pagina (Mistral OCR: pages_processed). |
| `called_at` | date-time |  | Quando è stato chiamato il provider (ISO 8601); vuoto: adesso. |
| `source` | string |  | App o funzione che ha chiamato, p. es. importer. |
| `status` | string: `ok`, `error` |  | ok: il provider ha risposto; error: non ha risposto (stato di errore, nessuna risposta, tempo scaduto). |
| `duration_ms` | integer |  | Durata della chiamata, in millisecondi. |
| `request` | string |  | Che cosa è stato inviato al provider (istruzioni e domanda), senza la chiave. atrion rimuove ciò che sembra una chiave o un token, conserva 50'000 caratteri e svuota il testo dopo i giorni impostati in IA › Impostazioni. |
| `response` | string |  | Che cosa ha risposto il provider; conservato come request. |
| `error` | string |  | Perché la chiamata è fallita; conservato come request, 2'000 caratteri. |
| `provider_request_id` | string |  | Id che il provider ha dato alla chiamata (p. es. chatcmpl-…, msg_…), per ritrovarla presso di lui. |
| `record_model` | string |  | Nome tecnico del record di atrion a cui si riferiva la chiamata, p. es. res.partner. |
| `record_id` | oggetto |  | Id di questo record: il suo UUID o il numero di una voce di un registro svizzero. |
| `record_label` | string |  | A che cosa si riferiva la chiamata, nelle parole del client, p. es. un record dell'importazione che non è ancora in atrion. |
