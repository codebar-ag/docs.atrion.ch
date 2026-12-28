---
description: "Erreur idempotency-conflict de l'API REST d'atrion, HTTP 409 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Idempotency-Key déjà utilisé

Le même `Idempotency-Key` est déjà arrivé avec une autre entrée.

Statut HTTP **409**, `type` se termine par `idempotency-conflict`.

## Cause

- Une clé appartient pendant 24 heures à une seule requête. Ici, l'opération ou l'entrée est différente.

## Ce que vous pouvez faire

- Pour une nouvelle requête, générez une nouvelle clé, par exemple un UUID.
- Pour une répétition, envoyez exactement la même entrée : vous recevrez alors la réponse enregistrée.

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/idempotency-conflict",
  "title": "…",
  "status": 409,
  "detail": "…",
  "instance": "…"
}
```

Tous les types d'erreur : [Erreurs](index.md).
