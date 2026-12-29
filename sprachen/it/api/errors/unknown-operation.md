---
description: "Errore unknown-operation dell'API REST di atrion, HTTP 404: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Operazione sconosciuta

Questo percorso, questa operazione o questa versione non esiste.

Stato HTTP **404**, `type` termina con `unknown-operation`.

## Causa

- Il percorso o il nome dell'operazione è scritto in modo errato.
- L'intestazione `atrion-Version` indica una versione che non esiste.
- Il modulo con questa operazione non è installato sull'istanza.

## Che cosa puoi fare

- Confronta con il [riferimento](../referenz/index.md) o con la descrizione della tua istanza in `/api/atrion/v1/openapi.json`.

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/unknown-operation",
  "title": "…",
  "status": 404,
  "detail": "…",
  "instance": "…"
}
```

Tutti i tipi di errore: [Errori](index.md).
