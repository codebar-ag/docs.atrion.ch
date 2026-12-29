---
description: "Erreur insufficient-scope de l'API REST d'atrion, HTTP 403 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Portée insuffisante

Le jeton est valable, mais pas pour cette interface.

Statut HTTP **403**, `type` se termine par `insufficient-scope`.

## Cause

- Un jeton a la portée `atrion` pour l'API REST ou la portée `mcp` pour MCP. Ici, c'est l'autre qui est arrivée.

## Ce que vous pouvez faire

- Demandez un jeton avec la portée indiquée dans l'en-tête `WWW-Authenticate`.

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/insufficient-scope",
  "title": "…",
  "status": 403,
  "detail": "…",
  "instance": "…"
}
```

Tous les types d'erreur : [Erreurs](index.md).
