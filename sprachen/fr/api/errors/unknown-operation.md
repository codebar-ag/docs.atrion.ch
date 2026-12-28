---
description: "Erreur unknown-operation de l'API REST d'atrion, HTTP 404 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Opération inconnue

Ce chemin, cette opération ou cette version n'existe pas.

Statut HTTP **404**, `type` se termine par `unknown-operation`.

## Cause

- Le chemin ou le nom de l'opération est mal écrit.
- L'en-tête `atrion-Version` indique une version qui n'existe pas.
- Le module qui contient cette opération n'est pas installé sur l'instance.

## Ce que vous pouvez faire

- Comparez avec la [référence](../referenz/index.md) ou avec la description de votre instance sous `/api/atrion/v1/openapi.json`.

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/unknown-operation",
  "title": "…",
  "status": 404,
  "detail": "…",
  "instance": "…"
}
```

Tous les types d'erreur : [Erreurs](index.md).
