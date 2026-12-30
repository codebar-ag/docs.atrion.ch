---
description: "Le serveur MCP d'atrion : connecter des assistants d'IA comme Claude à atrion, authentification via OAuth 2.0, outils et sécurité."
---

# Serveur MCP

Via le Model Context Protocol (MCP), un assistant d'IA comme Claude travaille directement avec atrion : chercher des mandats, créer des contacts, attribuer des membres à des parties. Il voit et peut faire exactement ce que peut la personne connectée.

<div class="atrion-karten" markdown>
[**Outils MCP** Tous les outils avec domaine, type et droit.](werkzeuge/index.md)
[**Connecter à Claude** Ajouter atrion comme connecteur dans Claude.](einrichten/claude-verbinden.md)
</div>

## Adresse

Le serveur MCP fonctionne sous `/atrion/mcp` à l'adresse de votre instance, par exemple `https://kunde.atrion.ch/atrion/mcp`. Il parle Streamable HTTP sans sessions : chaque message est un `POST` JSON-RPC. Il ne parle qu'une seule version du protocole, `2026-07-28` : chaque requête l'indique dans `params._meta` et dans l'en-tête `MCP-Protocol-Version`. Un client plus ancien qui commence par `initialize` reçoit `400` et le nom de cette version.

## Authentification

atrion n'accepte que les jetons de son propre serveur OAuth 2.0, avec la portée `mcp`.

- **Avec la connexion d'une personne :** un assistant comme Claude se connecte lui-même. Il trouve le serveur via `/.well-known/oauth-protected-resource/atrion/mcp`, s'enregistre si nécessaire et envoie la personne se connecter à atrion. Elle y confirme combien de temps l'accès doit durer. Les accès accordés figurent sous [Applications connectées](einrichten/verbundene-apps.md) et peuvent y être révoqués.
- **Propres programmes sans personne :** un administrateur génère un secret client sur le client API. Le programme obtient ainsi, via client credentials, un jeton avec la portée `mcp` et l'envoie comme `Authorization: Bearer <jeton>`, voir [Connecter votre propre programme via MCP](einrichten/mcp-schluessel.md).

Sans jeton ou avec un mauvais jeton, le serveur répond par `401` et une indication `WWW-Authenticate` qui renvoie à la connexion.

## Outils

Chaque [opération de l'API](../api/referenz/index.md) est un outil avec le même nom et les mêmes champs d'entrée, par exemple `mandate_search` ou `membership_create`. Quelques-unes n'existent que par REST : l'appel groupé (`batch`), tout ce qui modifie les fournisseurs d'IA, leurs modèles et leurs utilisations, et les listes fixes des données de base. `tools/list` ne montre que ce que la personne peut faire ; un client « lecture seule » ne voit que les outils de lecture. Les outils d'écriture connaissent `dry_run` pour d'abord seulement vérifier. Là où un motif (`reason`) ou une note (`note`) est obligatoire, l'outil l'exige comme l'interface web, voir [Écrire](../api/grundlagen.md#ecrire). Les recherches renvoient 50 entrées par page avec un curseur pour la suivante.

## Connaissance d'atrion

Le serveur MCP contient cette documentation, afin qu'un assistant comprenne atrion avant d'agir : ce que sont les mandats, les parties et les contacts, quelles règles s'appliquent (par exemple, chaque partie a toujours au moins un membre) et qui peut faire quoi.

- Dès la connexion, l'assistant reçoit un aperçu des notions, des règles, des rôles et de la manière de travailler.
- Avec les outils `docs_search` et `docs_read`, il recherche et lit chaque page de cette documentation, dans la langue de la personne connectée (allemand, anglais, français ou italien).
- Chaque outil indique la page qui l'explique.
- Les pages sont aussi disponibles comme ressources MCP `atrion://docs/<langue>/<chemin>`.

La documentation fait partie d'atrion ; le serveur n'a pas besoin d'accès à Internet pour cela.

## Sécurité

- Les requêtes depuis le navigateur doivent venir d'une adresse autorisée (en-tête `Origin`). L'exploitation saisit d'autres adresses, séparées par des virgules, dans le paramètre système `atrion_api.mcp_allowed_origins`.
- Chaque appel d'outil figure dans le journal d'audit, avec personne, client, outil et résultat, voir [Retracer les appels MCP](einrichten/mcp-protokolle.md).
- Les limites de requêtes s'appliquent comme pour l'API REST.
