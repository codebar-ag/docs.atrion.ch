---
description: "atrion API ai_use_credentials (POST /op/ai_use.credentials): Dà a un client ciò che gli serve per chiamare da solo il provider di IA di un utilizzo: …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_use_credentials

`POST /api/atrion/v1/op/ai_use.credentials`

Dà a un client ciò che gli serve per chiamare da solo il provider di IA di un utilizzo: provider, modello e chiave, sigillata per una chiave pubblica monouso del client (HPKE). Solo atrion Administrator, solo tramite REST con una chiave che può scrivere; ogni chiamata viene registrata. Un utilizzo non pronto restituisce ai-not-configured con not_ready_reason come reason e ciò che va fatto come detail.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_use_credentials` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `ai_use.credentials` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `code` | string | sì | Codice dell'utilizzo, p. es. import_assist. |
| `recipient_key` | string | sì | Chiave pubblica X25519 (32 byte, Base64url) che il client ha creato per questa sola richiesta. |
