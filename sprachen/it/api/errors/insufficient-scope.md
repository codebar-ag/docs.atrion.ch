---
description: "Errore insufficient-scope dell'API REST di atrion, HTTP 403: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Scope insufficiente

Il token è valido, ma non per questa interfaccia.

Stato HTTP **403**, `type` termina con `insufficient-scope`.

## Causa

- Un token ha lo scope `atrion` per l'API REST o lo scope `mcp` per MCP. Qui è arrivato l'altro.

## Che cosa puoi fare

- Richiedi un token con lo scope indicato nell'intestazione `WWW-Authenticate`.

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/insufficient-scope",
  "title": "…",
  "status": 403,
  "detail": "…",
  "instance": "…"
}
```

Tutti i tipi di errore: [Errori](index.md).
