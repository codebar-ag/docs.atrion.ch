---
description: "atrion API kai_ask (POST /op/kai.ask): Chiede a Kai, l'esperto della gestione immobiliare svizzera."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_ask

`POST /api/atrion/v1/op/kai.ask`

Chiede a Kai, l'esperto della gestione immobiliare svizzera. Kai risponde in base alle sue conoscenze, ai dati di atrion che la persona vede, alle regole interne delle sue amministrazioni, alla documentazione di atrion e a internet, e indica la fonte di ogni affermazione e il cantone di una regola cantonale. La domanda va al provider di IA di Kai; resta presso la persona che l'ha posta e nel registro di audit. Quando una conversazione ha letto documenti, e-mail o altri testi esterni, Kai non cerca più in internet per le domande di un programma. Per rispondere direttamente dai passaggi, usa kai.search.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `kai_ask` |
| Diritto | atrion_kai.group_kai |
| Tipo | scrittura |
| Operazione | `kai.ask` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `about` | object |  | Il record di cui tratta una nuova conversazione: Kai lo legge a ogni domanda, e conta il cantone del suo immobile. |
| `about.id` | uuid | sì | Id del record. |
| `about.resource` | string: `lease`, `unit`, `property`, `contact` | sì | Che cosa è il record. |
| `canton` | string: `AG`, `AI`, `AR`, `BE`, `BL`, `BS`, `FR`, `GE`, `GL`, `GR`, `JU`, `LU`, `NE`, `NW`, `OW`, `SG`, `SH`, `SO`, `SZ`, `TG`, `TI`, `UR`, `VD`, `VS`, `ZG`, `ZH` |  | Il cantone le cui regole contano, in questa conversazione da ora. Per impostazione predefinita il cantone dell'immobile in about, altrimenti quello in Kai › Configurazione. Il cantone di un immobile di cui tratta la domanda ha sempre la precedenza. |
| `conversation` | uuid |  | Conversazione a cui si collega questa domanda. |
| `country` | string: `CH` |  | Quale diritto conta. Senza canton: tutto il paese; Kai risponde allora secondo il diritto federale e dice dove dipende dal cantone. |
| `municipality` | string: `2881`, `2821`, `2763`, `2882`, `2846`, `2886`, `2887`, `2828`, `2889`, `2829`, `2891`, `2892`, `2831`, `2858`, `2859`, `2861`, `2863`, `2834`, `2869` |  | Numero UST del comune le cui regole contano, da ora per questa conversazione. Il comune di un immobile di cui tratta la domanda conta prima; uno nominato nella domanda si aggiunge. Senza comune non conta nessuna regola comunale. |
| `text` | string | sì | La domanda. |
| `wait` | boolean |  | True: la risposta arriva con questa chiamata, dopo al massimo due minuti. False: la chiamata risponde subito con lo stato waiting; la risposta si legge con kai.conversation. |
