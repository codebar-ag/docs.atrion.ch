---
description: "Erreur ai-unavailable de l'API REST d'atrion, HTTP 502 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Le fournisseur d'IA ne répond pas

Le fournisseur d'IA est configuré, mais ne répond pas pour le moment.

Statut HTTP **502**, `type` se termine par `ai-unavailable`.

## Cause

- Le fournisseur est injoignable, surchargé ou met trop de temps à répondre, ou le crédit auprès de lui est épuisé. `reason` indique le motif, voir [Questions à l'IA](../grundlagen.md#questions-a-lia).

## Ce que vous pouvez faire

- Renvoyez la même question plus tard.
- Si cela persiste, un atrion Administrator vérifie le fournisseur dans l'app **IA**, voir [IA](../../benutzer/administration/ki/atrion_ai.md).

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/ai-unavailable",
  "title": "…",
  "status": 502,
  "detail": "…",
  "instance": "…"
}
```

Tous les types d'erreur : [Erreurs](index.md).
