---
description: "Errore ai-unavailable dell'API REST di atrion, HTTP 502: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Il provider di IA non risponde

Il provider di IA è configurato, ma al momento non risponde.

Stato HTTP **502**, `type` termina con `ai-unavailable`.

## Causa

- Il provider non è raggiungibile, è sovraccarico o impiega troppo tempo, oppure il credito presso di lui è esaurito. `reason` indica il motivo, vedi [Domande all'IA](../grundlagen.md#domande-allia).

## Che cosa puoi fare

- Invia di nuovo la stessa domanda più tardi.
- Se il problema rimane, un atrion Administrator controlla il provider nell'app **IA**, vedi [IA](../../benutzer/administration/ki/atrion_ai.md).

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/ai-unavailable",
  "title": "…",
  "status": 502,
  "detail": "…",
  "instance": "…"
}
```

Tutti i tipi di errore: [Errori](index.md).
