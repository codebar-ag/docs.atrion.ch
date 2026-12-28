---
description: "Erreur rule-violation de l'API REST d'atrion, HTTP 422 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Règle métier non respectée

L'entrée est bien formée, mais une règle d'atrion ne l'autorise pas.

Statut HTTP **422**, `type` se termine par `rule-violation`.

## Cause

- Par exemple, deux périodes se chevauchent, ou quelque chose empêche l'archivage. `errors[]` indique tous les motifs en une fois.
- Un champ clé, comme le numéro d'un immeuble, doit changer alors que l'enregistrement n'est plus un brouillon : atrion exige alors un motif dans le champ `reason`.
- Une correction arrive sans note : chaque correction de l'historique en exige une, dans le champ `note`.

## Ce que vous pouvez faire

- Éliminez les motifs indiqués et renvoyez la requête. Les textes sont dans la langue de l'utilisateur et peuvent être affichés.
- La même règle vaut dans l'interface et via MCP. Il n'y a pas moyen de la contourner.

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/rule-violation",
  "title": "…",
  "status": 422,
  "detail": "…",
  "instance": "…",
  "errors": [{"field": "reason", "text": "…"}]
}
```

Tous les types d'erreur : [Erreurs](index.md).
