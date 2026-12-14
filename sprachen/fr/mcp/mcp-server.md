---
description: "Le serveur MCP d'atrion : connecter des assistants d'IA comme Claude à atrion, authentification via OAuth ou clé MCP, outils et sécurité."
---

# Serveur MCP

Via le Model Context Protocol (MCP), un assistant d'IA comme Claude travaille directement avec atrion : chercher des mandats, créer des contacts, attribuer des membres à des parties. Il voit et peut faire exactement ce que peut la personne connectée.

<div class="atrion-karten" markdown>
[**Outils MCP** Tous les outils avec domaine, type et droit.](werkzeuge/index.md)
[**Connecter à Claude** Ajouter atrion comme connecteur dans Claude.](einrichten/claude-verbinden.md)
</div>

## Adresse

Le serveur MCP fonctionne sous `/atrion/mcp` à l'adresse de votre instance, par exemple `https://kunde.atrion.ch/atrion/mcp`. Il parle Streamable HTTP sans sessions : chaque message est un `POST` JSON-RPC.

## Authentification

- **OAuth (recommandé) :** un assistant comme Claude se connecte lui-même. Il trouve le serveur via `/.well-known/oauth-protected-resource/atrion/mcp`, s'enregistre si nécessaire et envoie la personne se connecter à atrion. Elle y confirme combien de temps l'accès doit durer. Les accès accordés figurent sous [Applications connectées](einrichten/verbundene-apps.md) et peuvent y être révoqués.
- **Clé MCP :** pour vos propres programmes, un administrateur génère sur le client API une clé avec la portée `mcp` et l'envoie comme `Authorization: Bearer <clé>`, voir [Générer une clé MCP](einrichten/mcp-schluessel.md).

Sans clé ou avec une mauvaise clé, le serveur répond par `401` et une indication `WWW-Authenticate` qui renvoie à la connexion.

## Outils

Chaque [opération de l'API](../api/referenz/index.md) est un outil avec le même nom et les mêmes champs d'entrée, par exemple `mandate_search` ou `membership_create`. `tools/list` ne montre que ce que la personne peut faire ; une clé « lecture seule » ne montre que les outils de lecture. Les outils d'écriture connaissent `dry_run` pour d'abord seulement vérifier. Les recherches renvoient 50 entrées par page avec un curseur pour la suivante.

## Sécurité

- Les requêtes depuis le navigateur doivent venir d'une adresse autorisée (en-tête `Origin`). L'exploitation saisit d'autres adresses, séparées par des virgules, dans le paramètre système `atrion_api.mcp_allowed_origins`.
- Chaque appel d'outil figure dans le [journal MCP](einrichten/mcp-protokolle.md) et dans l'audit, avec personne, client, outil et résultat.
- Les limites de requêtes s'appliquent comme pour l'API REST.
