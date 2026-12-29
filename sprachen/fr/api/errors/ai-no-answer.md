---
description: "Erreur ai-no-answer de l'API REST d'atrion, HTTP 502 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Pas de réponse utilisable de l'IA

Le fournisseur d'IA a répondu, mais la réponse est inutilisable.

Statut HTTP **502**, `type` se termine par `ai-no-answer`.

## Cause

- La réponse est vide, tronquée ou ne peut pas être lue selon le schéma demandé.
- Le modèle refuse la question (`reason` : `declined`), ou la question ou la réponse est trop longue pour lui (`too_large`).

## Ce que vous pouvez faire

- Posez une question plus courte ou plus claire. La même question peut échouer de nouveau.
- Si vous demandez des données selon un schéma, simplifiez-le.

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/ai-no-answer",
  "title": "…",
  "status": 502,
  "detail": "…",
  "instance": "…"
}
```

Tous les types d'erreur : [Erreurs](index.md).
