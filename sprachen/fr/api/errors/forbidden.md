---
description: "Erreur forbidden de l'API REST d'atrion, HTTP 403 : la cause, ce que vous pouvez faire et la forme de la réponse."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Interdit

L'utilisateur ou le client n'a pas le droit d'exécuter cette opération.

Statut HTTP **403**, `type` se termine par `forbidden`.

## Cause

- Il manque le rôle nécessaire à l'opération : `detail` le nomme, par exemple **atrion Administrator**.
- Le client est en **lecture seule**, ou l'opération ne lui est pas ouverte.

## Ce que vous pouvez faire

- Demandez à un atrion Administrator de vérifier le rôle de l'utilisateur ou les droits du client, voir [Créer un client API](../einrichten/api-client-anlegen.md).
- Un nouveau jeton n'y change rien tant que les droits restent les mêmes.

## Exemple

```json
{
  "type": "https://docs.atrion.ch/api/errors/forbidden",
  "title": "…",
  "status": 403,
  "detail": "…",
  "instance": "…"
}
```

Tous les types d'erreur : [Erreurs](index.md).
