---
description: "Errore possible-duplicate dell'API REST di atrion, HTTP 409: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Possibile duplicato

Esiste già un contatto o una parte che potrebbe essere la stessa.

Stato HTTP **409**, `type` termina con `possible-duplicate`.

## Causa

- Nome e località, data di nascita o IDI corrispondono a una voce esistente. `candidates` indica gli id che puoi vedere.

## Che cosa puoi fare

- Se è la stessa voce, usa il suo id invece di crearne una nuova.
- Se è davvero un'altra, invia la richiesta con `allow_duplicate: true`. L'audit lo registra.
- Nel modulo atrion avvisa nello stesso punto; lì puoi salvare comunque.

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/possible-duplicate",
  "title": "…",
  "status": 409,
  "detail": "…",
  "instance": "…",
  "candidates": ["3f2c6a1e-8b4d-4c5e-9a7f-1d2e3b4c5a6f"]
}
```

Tutti i tipi di errore: [Errori](index.md).
