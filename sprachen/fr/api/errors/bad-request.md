---
description: "Erreur bad-request de l'API REST d'atrion, HTTP 400 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Requête incorrecte

Le corps de la requête n'est pas du JSON valide.

Statut HTTP **400**, `type` se termine par `bad-request`.

## Cause

- Le corps ne peut pas être lu comme du JSON, par exemple à cause d'un guillemet manquant ou d'une virgule en trop.

## Ce que vous pouvez faire

- Vérifiez le corps avec un validateur JSON. `detail` indique l'endroit.
- N'envoyez pas la même requête une nouvelle fois : elle échouera de nouveau.

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/bad-request",
  "title": "…",
  "status": 400,
  "detail": "…",
  "instance": "…"
}
```

Tous les types d'erreur : [Erreurs](index.md).
