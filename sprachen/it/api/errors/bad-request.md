---
description: "Errore bad-request dell'API REST di atrion, HTTP 400: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Richiesta errata

Il corpo della richiesta non è JSON valido.

Stato HTTP **400**, `type` termina con `bad-request`.

## Causa

- Il corpo non si può leggere come JSON, per esempio per una virgoletta mancante o una virgola di troppo.

## Che cosa puoi fare

- Controlla il corpo con un validatore JSON. `detail` indica il punto.
- Non inviare di nuovo la stessa richiesta: fallisce ancora.

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/bad-request",
  "title": "…",
  "status": 400,
  "detail": "…",
  "instance": "…"
}
```

Tutti i tipi di errore: [Errori](index.md).
