---
description: "Erreur not-found de l'API REST d'atrion, HTTP 404 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Introuvable

L'enregistrement n'existe pas, ou vous n'avez pas le droit de le voir.

Statut HTTP **404**, `type` se termine par `not-found`.

## Cause

- L'id est faux, ou l'enregistrement se trouve dans un mandat que l'utilisateur ou le client ne voit pas.
- atrion ne distingue volontairement pas les deux cas : un id ne révèle ainsi pas ce qui existe.

## Ce que vous pouvez faire

- Cherchez l'enregistrement dans la liste, par exemple `GET /mandates`, et prenez-y l'id.
- S'il manque dans la liste, vérifiez quels mandats sont ouverts au client.

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/not-found",
  "title": "…",
  "status": 404,
  "detail": "…",
  "instance": "…"
}
```

Tous les types d'erreur : [Erreurs](index.md).
