---
description: "atrion API ai_provider_create (POST /ai_providers): Crea un provider di IA."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_create

`POST /api/atrion/v1/ai_providers`

Crea un provider di IA. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_provider_create` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `ai_provider.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore la richiesta viene eseguita di nuovo. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `api_key` | string |  | Chiave del provider, solo in ingresso: viene salvata cifrata e non è più mostrata. |
| `chat_model` | string |  | Modello di chat |
| `embedding_dimensions` | integer |  | Lunghezza dei vettori del modello di embedding, p. es. 1536. |
| `embedding_model` | string |  | Modello di embedding |
| `image_model` | string |  | Modello che crea o legge immagini, p. es. gpt-image-2. |
| `kind` | string: `openai`, `anthropic`, `azure`, `compatible` |  | Interfaccia del provider. Compatibile con OpenAI: qualsiasi servizio con l'interfaccia di OpenAI (Mistral, Ollama, Qwen, server propri) a un indirizzo HTTPS pubblico. Azure Foundry: una risorsa con uno qualsiasi dei suoi modelli. |
| `name` | string | sì | Nome |
| `ocr_model` | string |  | Modello di Mistral che legge scansioni e foto (Document AI): mistral-ocr-latest presso Mistral, presso Azure Foundry il nome della distribuzione, p. es. mistral-document-ai-2512. |
| `personal_data_allowed` | boolean |  | Il provider può ricevere valori dei record. Solo con un contratto per il trattamento dei dati su incarico. |
| `recipient_area` | string: `eea_ch`, `open` |  | Quando il destinatario si impegna solo per un'area, o per nessuna. |
| `recipient_country` | Valore: id o codice |  | Lo Stato in cui il destinatario tratta dati personali; le informazioni su una persona lo indicano. |
| `recipient_safeguard` | string |  | Ciò che protegge i dati fuori dalla Svizzera, per esempio l'adeguatezza dello Stato (allegato 1 OPDa) o clausole contrattuali tipo. |
| `sequence` | integer |  | Sequenza |
| `speech_model` | string |  | Modello che legge testi ad alta voce, p. es. tts-1. |
| `transcription_model` | string |  | Modello che trasforma il parlato in testo, p. es. whisper-1. |
| `url` | string |  | Indirizzo dell'API senza / alla fine, p. es. https://api.openai.com/v1. Per Azure Foundry un qualsiasi indirizzo della risorsa, p. es. https://example.services.ai.azure.com. |
