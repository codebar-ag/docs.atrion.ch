---
description: "Errore ai-no-answer dell'API REST di atrion, HTTP 502: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Nessuna risposta utilizzabile dall'IA

Il provider di IA ha risposto, ma la risposta non è utilizzabile.

Stato HTTP **502**, `type` termina con `ai-no-answer`.

## Causa

- La risposta è vuota, troncata o non può essere letta secondo lo schema richiesto.
- Il modello rifiuta la domanda (`reason`: `declined`), oppure la domanda o la risposta è troppo lunga (`too_large`).

## Che cosa puoi fare

- Fai una domanda più breve o più chiara. La stessa domanda può fallire di nuovo.
- Se richiedi dati secondo uno schema, semplificalo.

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/ai-no-answer",
  "title": "…",
  "status": 502,
  "detail": "…",
  "instance": "…"
}
```

Tutti i tipi di errore: [Errori](index.md).
