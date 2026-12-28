---
description: "Errore conflict dell'API REST di atrion, HTTP 409: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Conflitto

La richiesta contraddice un record che esiste già.

Stato HTTP **409**, `type` termina con `conflict`.

## Causa

- Esiste già un record con la stessa chiave di importazione (`import_source` e `import_internal_key`).
- Un valore che può esistere una sola volta è già in uso.

## Che cosa puoi fare

- Leggi il record esistente e decidi se vuoi modificarlo. `detail` dice di che cosa si tratta.
- Non ripetere la richiesta senza modificarla.

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/conflict",
  "title": "…",
  "status": 409,
  "detail": "…",
  "instance": "…"
}
```

Tutti i tipi di errore: [Errori](index.md).
