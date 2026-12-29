---
description: "Errore too-large dell'API REST di atrion, HTTP 413: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Richiesta troppo grande

Il corpo della richiesta è più grande di quanto il server accetti.

Stato HTTP **413**, `type` termina con `too-large`.

## Causa

- Di solito la richiesta contiene un file grande o una chiamata cumulativa con molto contenuto.
- L'API REST accetta al massimo 64 MB per richiesta, MCP al massimo 1 MB per messaggio.

## Che cosa puoi fare

- Suddividi la chiamata cumulativa in più chiamate. `POST /batch` accetta al massimo 500 voci per chiamata.
- Riduci il file prima di inviarlo.

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/too-large",
  "title": "…",
  "status": 413,
  "detail": "…",
  "instance": "…"
}
```

Tutti i tipi di errore: [Errori](index.md).
