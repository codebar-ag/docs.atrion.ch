---
description: "Erreur too-large de l'API REST d'atrion, HTTP 413 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Requête trop volumineuse

Le corps de la requête est plus grand que ce que le serveur accepte.

Statut HTTP **413**, `type` se termine par `too-large`.

## Cause

- Le plus souvent, la requête contient un grand fichier ou un appel groupé très volumineux.
- L'API REST accepte au plus 64 Mo par requête, MCP au plus 1 Mo par message.

## Ce que vous pouvez faire

- Répartissez l'appel groupé sur plusieurs appels. `POST /batch` accepte au plus 500 entrées par appel.
- Réduisez la taille du fichier avant de l'envoyer.

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/too-large",
  "title": "…",
  "status": 413,
  "detail": "…",
  "instance": "…"
}
```

Tous les types d'erreur : [Erreurs](index.md).
