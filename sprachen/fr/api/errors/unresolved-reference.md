---
description: "Erreur unresolved-reference de l'API REST d'atrion, HTTP 422 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Référence sans cible

Un `$ref` dans l'appel groupé ne pointe sur rien.

Statut HTTP **422**, `type` se termine par `unresolved-reference`.

## Cause

- L'entrée avec ce `ref` vient plus tard, a échoué ou manque.
- Le `pointer` désigne un endroit qui n'existe pas dans son résultat.

## Ce que vous pouvez faire

- Placez d'abord les entrées auxquelles d'autres se réfèrent. `errors[]` indique le champ avec la référence.
- Si l'entrée précédente a échoué, corrigez d'abord son erreur. Plus d'informations sous [Écrire](../grundlagen.md#ecrire).

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/unresolved-reference",
  "title": "…",
  "status": 422,
  "detail": "…",
  "instance": "…",
  "errors": [{"field": "input.property", "text": "unknown reference 'p1'"}]
}
```

Tous les types d'erreur : [Erreurs](index.md).
