---
description: "Errore idempotency-conflict dell'API REST di atrion, HTTP 409: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Idempotency-Key già usato

Lo stesso `Idempotency-Key` è già arrivato con un altro input.

Stato HTTP **409**, `type` termina con `idempotency-conflict`.

## Causa

- Una chiave appartiene per 24 ore a una sola richiesta. Qui l'operazione o l'input è diverso.

## Che cosa puoi fare

- Per una nuova richiesta genera una nuova chiave, per esempio un UUID.
- Per una ripetizione invia esattamente lo stesso input: ricevi la risposta salvata.

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/idempotency-conflict",
  "title": "…",
  "status": 409,
  "detail": "…",
  "instance": "…"
}
```

Tutti i tipi di errore: [Errori](index.md).
