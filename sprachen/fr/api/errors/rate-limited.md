---
description: "Erreur rate-limited de l'API REST d'atrion, HTTP 429 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Trop de requêtes

Une limite de requêtes sur une période est atteinte.

Statut HTTP **429**, `type` se termine par `rate-limited`.

## Cause

- Le client, l'utilisateur ou l'adresse IP a envoyé plus de requêtes que la règle ne l'autorise. La lecture et l'écriture ont chacune leur limite.
- Avec `reason` : `quota`, une utilisation de l'IA a atteint sa limite du jour. Il faut alors attendre le lendemain ou relever la limite de l'[utilisation](../../benutzer/administration/ki/atrion_ai.md).

## Ce que vous pouvez faire

- Attendez le nombre de secondes indiqué dans l'en-tête `Retry-After`, puis renvoyez la requête.
- Pour de nombreux enregistrements, utilisez l'appel groupé `POST /batch` : il compte pour une requête.
- Un atrion Administrator fixe les limites, voir [Limites de requêtes](../einrichten/rate-limits.md).

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/rate-limited",
  "title": "…",
  "status": 429,
  "detail": "…",
  "instance": "…"
}
```

Tous les types d'erreur : [Erreurs](index.md).
