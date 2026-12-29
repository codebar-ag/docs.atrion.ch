---
description: "Erreur ai-not-configured de l'API REST d'atrion, HTTP 409 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# IA non configurée

L'utilisation de l'IA n'est pas prête dans atrion.

Statut HTTP **409**, `type` se termine par `ai-not-configured`.

## Cause

- Aucun fournisseur d'IA n'est configuré, ou sa clé a été refusée ou a expiré. `reason` indique la cause, par exemple `provider_key_refused`.

## Ce que vous pouvez faire

- `detail` indique ce qu'il faut faire dans atrion. Un atrion Administrator configure le fournisseur dans l'app **IA**, voir [IA](../../benutzer/administration/ki/atrion_ai.md).

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/ai-not-configured",
  "title": "…",
  "status": 409,
  "detail": "…",
  "instance": "…",
  "reason": "provider_key_refused"
}
```

Tous les types d'erreur : [Erreurs](index.md).
