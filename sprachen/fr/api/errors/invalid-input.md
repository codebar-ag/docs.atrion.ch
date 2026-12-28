---
description: "Erreur invalid-input de l'API REST d'atrion, HTTP 422 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Entrée non valide

Un ou plusieurs champs ne correspondent pas au schéma de l'opération.

Statut HTTP **422**, `type` se termine par `invalid-input`.

## Cause

- Un champ obligatoire manque, une valeur a le mauvais type ou un champ n'existe pas. `errors[]` nomme chaque champ avec `field` et `text`.
- Un nombre se trouve à la place d'un id : l'API désigne les enregistrements par un UUID.
- Une correction (`correct`) arrive sans note dans le champ `correction_note`.
- Un paramètre de l'adresse figure deux fois. Seul `filter[…]` peut être répété.

## Ce que vous pouvez faire

- Corrigez en une fois tous les champs de `errors[]`. Avec `?dry_run=true`, vous vérifiez sans enregistrer.
- Les champs de chaque opération figurent dans la [référence](../referenz/index.md).

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/invalid-input",
  "title": "…",
  "status": 422,
  "detail": "…",
  "instance": "…",
  "errors": [{"field": "date_start", "text": "is required"}]
}
```

Tous les types d'erreur : [Erreurs](index.md).
