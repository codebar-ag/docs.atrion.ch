---
description: "Erreur conflict de l'API REST d'atrion, HTTP 409 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Conflit

La requête contredit un enregistrement qui existe déjà.

Statut HTTP **409**, `type` se termine par `conflict`.

## Cause

- Un enregistrement avec la même clé d'import (`import_source` et `import_internal_key`) existe déjà.
- Une valeur qui ne peut exister qu'une fois est déjà prise.

## Ce que vous pouvez faire

- Lisez l'enregistrement existant et décidez si vous voulez le modifier. `detail` indique de quoi il s'agit.
- Ne répétez pas la requête sans la modifier.

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/conflict",
  "title": "…",
  "status": 409,
  "detail": "…",
  "instance": "…"
}
```

Tous les types d'erreur : [Erreurs](index.md).
