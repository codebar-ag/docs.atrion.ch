---
description: "atrion API ai_ask (POST /ai/ask): Pone una domanda al provider di IA che atrion ha per un utilizzo e restituisce la risposta."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_ask

`POST /api/atrion/v1/ai/ask`

Pone una domanda al provider di IA che atrion ha per un utilizzo e restituisce la risposta. atrion chiama direttamente il provider, quindi nessun client ha bisogno di una chiave. Il modello non ha strumenti e non modifica nulla. Dati personali solo per un utilizzo autorizzato a inviarli. Conta per i limiti giornalieri dell'utilizzo. È nel consumo di token, con domanda e risposta solo per keep_content. Solo atrion Administrator con una chiave autorizzata a scrivere. La risposta può richiedere fino a due minuti. Senza risposta l'errore indica un motivo: too_large (la domanda o la sua risposta è troppo lunga per il modello: chiedere meno alla volta), quota (i limiti giornalieri dell'utilizzo o il credito presso il provider sono esauriti), busy (il provider è sovraccarico), declined (il modello o il suo filtro dei contenuti rifiuta la domanda), unavailable (il provider non è raggiungibile, dà errore o rifiuta la chiave: riprovare più tardi). retry_after indica tra quanti secondi chiedere di nuovo, se è noto: ciò che indica il provider o, per i limiti giornalieri, il tempo fino a mezzanotte in Svizzera. Senza motivo: la risposta è arrivata ma non è utilizzabile. Un utilizzo non pronto restituisce ai-not-configured con not_ready_reason come reason e ciò che va fatto come detail.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_ask` |
| Diritto | atrion Administrator |
| Tipo | scrittura |
| Operazione | `ai.ask` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `keep_content` | boolean |  | Conserva domanda e risposta nel consumo di token, senza chiavi, per i giorni stabiliti in atrion › Impostazioni; lì si può anche stabilire che restino solo i numeri. Per impostazione predefinita si conservano solo i numeri. |
| `prompt` | string | sì | La domanda con tutto ciò che la riguarda. Va al provider così com'è. |
| `purpose` | string | sì | Quale assistente chiede: il codice di un utilizzo dell'IA (ai_use.search), per es. import_assist o general. Più assistenti di un utilizzo si nominano dopo i due punti, per es. import_assist:chat; il consumo di token lo mostra. |
| `record_label` | string |  | L'oggetto della domanda nelle parole del client, per es. un record di un'importazione che non è ancora in atrion. Il consumo di token lo mostra per gli stessi giorni. |
| `schema` | oggetto |  | Schema JSON (un oggetto) della risposta desiderata; la risposta si trova allora in data. Ogni oggetto richiede additionalProperties false e tutte le proprietà sotto required. Senza schema la risposta è testo libero. |
| `system` | string | sì | Istruzioni per il modello: chi è, cosa deve fare e cosa no. |
