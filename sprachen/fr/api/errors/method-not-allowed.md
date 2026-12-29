---
description: "Erreur method-not-allowed de l'API REST d'atrion, HTTP 405 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Méthode non autorisée

Le chemin existe, mais pas avec cette méthode HTTP.

Statut HTTP **405**, `type` se termine par `method-not-allowed`.

## Cause

- Par exemple `DELETE` sur un mandat : atrion archive avec `POST /mandates/{id}/archive` au lieu de supprimer.

## Ce que vous pouvez faire

- L'en-tête `Allow` et `detail` indiquent les méthodes autorisées.

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/method-not-allowed",
  "title": "…",
  "status": 405,
  "detail": "…",
  "instance": "…"
}
```

Tous les types d'erreur : [Erreurs](index.md).
