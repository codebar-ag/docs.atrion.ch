---
description: "Erreur internal de l'API REST d'atrion, HTTP 500 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Erreur interne

Quelque chose d'inattendu s'est produit dans atrion.

Statut HTTP **500**, `type` se termine par `internal`.

## Cause

- L'erreur ne vient pas de votre entrée. Pour des raisons de sécurité, la réponse ne donne aucun détail.

## Ce que vous pouvez faire

- Répétez la requête avec le même `Idempotency-Key` : ainsi, rien n'est créé deux fois.
- Si l'erreur persiste, signalez-la avec la valeur de `instance`. Elle mène à l'entrée dans l'audit et dans le journal du serveur.

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/internal",
  "title": "…",
  "status": 500,
  "detail": "…",
  "instance": "…"
}
```

Tous les types d'erreur : [Erreurs](index.md).
