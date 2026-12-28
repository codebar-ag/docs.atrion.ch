---
description: "atrion API ai_ask (POST /ai/ask): Pone una domanda al provider di IA che atrion ha per un utilizzo e restituisce la risposta."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_ask

`POST /api/atrion/v1/ai/ask`

Pone una domanda al provider di IA che atrion ha per un utilizzo e restituisce la risposta. atrion chiama direttamente il provider, quindi nessun client ha bisogno di una chiave. Il modello non ha strumenti e non modifica nulla. Dati personali solo per un utilizzo autorizzato a inviarli. Conta tra le chiamate al giorno dell'utilizzo e figura nel consumo di token, senza domanda e risposta. Solo atrion Administrator con una chiave autorizzata a scrivere. La risposta può richiedere due minuti. Un utilizzo non pronto restituisce ai-not-configured con not_ready_reason come reason e ciò che va fatto come detail.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_ask` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `ai.ask` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore la richiesta viene eseguita di nuovo. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `prompt` | string | sì | La domanda con tutto ciò che la riguarda. Va al provider così com'è. |
| `purpose` | string | sì | Quale assistente chiede: il codice di un utilizzo dell'IA (ai_use.search), per es. import_assist o general. Più assistenti di un utilizzo si nominano dopo i due punti, per es. import_assist:chat; il consumo di token lo mostra. |
| `schema` | oggetto |  | Schema JSON (un oggetto) della risposta desiderata; la risposta si trova allora in data. Ogni oggetto richiede additionalProperties false e tutte le proprietà sotto required. Senza schema la risposta è testo libero. |
| `system` | string | sì | Istruzioni per il modello: chi è, cosa deve fare e cosa no. |
