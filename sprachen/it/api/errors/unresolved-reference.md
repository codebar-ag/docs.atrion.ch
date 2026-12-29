---
description: "Errore unresolved-reference dell'API REST di atrion, HTTP 422: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Riferimento senza destinazione

Un `$ref` nella chiamata cumulativa non punta a nulla.

Stato HTTP **422**, `type` termina con `unresolved-reference`.

## Causa

- La voce con questo `ref` viene dopo, è fallita o manca.
- Il `pointer` indica un punto che non esiste nel suo output.

## Che cosa puoi fare

- Metti prima le voci a cui altre fanno riferimento. `errors[]` indica il campo con il riferimento.
- Se la voce precedente è fallita, correggi prima il suo errore. Di più in [Scrivere](../grundlagen.md#scrivere).

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/unresolved-reference",
  "title": "…",
  "status": 422,
  "detail": "…",
  "instance": "…",
  "errors": [{"field": "input.property", "text": "unknown reference 'p1'"}]
}
```

Tutti i tipi di errore: [Errori](index.md).
