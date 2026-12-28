---
description: "Erreur possible-duplicate de l'API REST d'atrion, HTTP 409 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Doublon possible

Il existe déjà un contact ou une partie qui pourrait être la même.

Statut HTTP **409**, `type` se termine par `possible-duplicate`.

## Cause

- Le nom et la localité, la date de naissance ou l'IDE correspondent à une entrée existante. `candidates` indique les ids que vous pouvez voir.

## Ce que vous pouvez faire

- S'il s'agit de la même entrée, utilisez son id au lieu d'en créer une nouvelle.
- S'il s'agit vraiment d'une autre, envoyez la requête avec `allow_duplicate: true`. L'audit le consigne.
- Dans le formulaire, atrion avertit au même endroit ; vous pouvez y enregistrer malgré tout.

## Exemple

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

Tous les types d'erreur : [Erreurs](index.md).
