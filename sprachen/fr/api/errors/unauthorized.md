---
description: "Erreur unauthorized de l'API REST d'atrion, HTTP 401 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Non authentifié

Le jeton d'accès manque, n'est pas valide ou a expiré.

Statut HTTP **401**, `type` se termine par `unauthorized`.

## Cause

- L'en-tête `Authorization: Bearer <token>` manque.
- Le jeton a expiré, a été révoqué ou a été délivré pour autre chose, par exemple pour MCP au lieu de l'API REST.
- Une clé API d'Odoo ou une session de navigateur a été utilisée au lieu d'un jeton. L'API REST n'accepte ni l'une ni l'autre.

## Ce que vous pouvez faire

- Demandez un nouveau jeton, voir [S'authentifier](../grundlagen.md#authentification), et répétez la requête.
- L'en-tête `WWW-Authenticate` indique où votre programme s'authentifie.

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/unauthorized",
  "title": "…",
  "status": 401,
  "detail": "…",
  "instance": "…"
}
```

Tous les types d'erreur : [Erreurs](index.md).
