---
modul: atrion_api
version: 20.0.1.0.0
quelle: 2181594
description: "L'app atrion API : connecter en toute sécurité des programmes via REST et des assistants d'IA comme Claude ou ChatGPT via MCP à atrion."
---

# atrion API

Connecte d'autres programmes via REST et des assistants d'IA comme Claude, ChatGPT ou Copilot Studio via MCP à atrion.

## Objectif

Chaque fonction d'atrion existe aussi comme interface : pour une comptabilité, un import depuis un ancien système ou un assistant d'IA qui cherche des mandats ou crée des contacts pour vous. Vous décidez qui a accès, ce qu'il voit et combien il peut demander, et vous voyez chaque requête dans le journal.

| Voie | Pour qui |
|---|---|
| **Client API** avec clé | Programmes qui travaillent seuls, par exemple un export nocturne ou un import |
| **OAuth** | Apps comme Claude ou ChatGPT qu'une personne connecte avec son propre identifiant et qui travaillent avec les droits de cette personne |

## Installation

Cherchez *atrion API* sous **Apps** et installez-la. Elle dépend d'[atrion](../benutzer/verwaltung/atrion.md). C'est l'étape 4 de l'[installation](../installation/index.md). Ensuite, les apps **API** et **MCP** apparaissent sur la page d'accueil.

## Fonctions

| Fonction | Où |
|---|---|
| [Créer un client API](einrichten/api-client-anlegen.md) | **API › Clients API** |
| [Limites de requêtes](einrichten/rate-limits.md) | **API › Limites de requêtes** |
| [Retracer les requêtes REST](einrichten/api-protokolle.md) | **API › Journaux › Requêtes REST** |
| [Paramètres de l'API](einrichten/api-einstellungen.md) | **API › Paramètres** |
| [Connecter Claude à atrion](../mcp/einrichten/claude-verbinden.md) | dans Claude : **Paramètres › Connecteurs** |
| [Paramètres MCP](../mcp/einrichten/mcp-einstellungen.md) | **MCP › Paramètres** |
| [Créer un client OAuth](../mcp/einrichten/oauth-client-anlegen.md) | **MCP › Clients OAuth** |
| [Générer une clé MCP](../mcp/einrichten/mcp-schluessel.md) | **API › Clients API** |
| [Applications connectées](../mcp/einrichten/verbundene-apps.md) | **MCP › Applications connectées** |
| [Outils MCP](../mcp/einrichten/mcp-werkzeuge.md) | **MCP › Outils MCP** |
| [Retracer les appels MCP](../mcp/einrichten/mcp-protokolle.md) | **MCP › Journaux › Appels MCP** |

Les détails techniques figurent dans la [documentation de l'API](grundlagen.md) et la [documentation MCP](../mcp/mcp-server.md).

**Import depuis un ancien système.** Un client API avec la case **Import** cochée reprend les données d'un ancien système. Il peut reprendre les mandats dans leur état antérieur : créer directement comme résilié un mandat déjà terminé, et activer, résilier et archiver des mandats. Cela ne fonctionne que via le canal d'import et seulement pour un client d'import actif, jamais via l'interface normale ni via l'interface utilisateur.

## Paramètres

Sous **API › Paramètres** (API REST) :

| Paramètre | Signification |
|---|---|
| OpenAPI | La description de l'interface REST |
| Jeton client credentials | Durée de validité du jeton d'un programme |
| Limites de requêtes | Mène à la liste des limites |

Sous **MCP › Paramètres** :

| Paramètre | Signification |
|---|---|
| Adresse MCP | L'adresse que vous saisissez comme connecteur dans Claude, ChatGPT ou Copilot Studio |
| Consentement, Consentement le plus long | Combien de temps une app connectée peut travailler sans nouveau consentement |
| Jeton d'accès | Durée de validité d'un jeton ; l'app le renouvelle elle-même |

## Droits

Seul **atrion Administrator** voit les apps **API** et **MCP**. Un client API ne voit que les mandats que vous lui ouvrez et, avec **Lecture seule**, ne peut rien modifier. Une app connectée travaille avec les droits de la personne qui l'a connectée. atrion n'affiche les clés et les secrets qu'une seule fois et ne les enregistre que chiffrés.
