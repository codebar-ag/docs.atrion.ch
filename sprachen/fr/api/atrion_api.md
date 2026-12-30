---
modul: atrion_api
version: 20.0.2.0.1
quelle: f191fce9
description: "L'app atrion API : connecter en toute sécurité des programmes via REST et des assistants d'IA comme Claude ou ChatGPT via MCP à atrion."
---

# atrion API

Connecte d'autres programmes via REST et des assistants d'IA comme Claude, ChatGPT ou Copilot Studio via MCP à atrion.

## Objectif

Chaque fonction d'atrion existe aussi comme interface : pour une comptabilité, un import depuis un ancien système ou un assistant d'IA qui cherche des mandats ou crée des contacts pour vous. Vous décidez qui a accès, ce qu'il voit et combien il peut demander, et vous voyez chaque requête dans le journal d'audit.

| Voie | Pour qui |
|---|---|
| **Client API** avec ID client et secret client | Programmes qui travaillent seuls, par exemple un export nocturne ou un import. Le programme obtient lui-même un jeton avec eux (OAuth 2.0, client credentials). |
| **Application connectée** | Apps comme Claude ou ChatGPT qu'une personne connecte avec son propre identifiant et qui travaillent avec ses propres droits (OAuth 2.0 avec connexion) |

Les deux voies passent par OAuth 2.0. Pour REST et MCP, atrion n'accepte pas de clés fixes qui n'expirent jamais.

## Installation

L'app fait partie de chaque installation d'atrion, vous ne l'installez pas séparément. Les apps **API** et **MCP** se trouvent sur la page d'accueil. Les deux sont construites de la même façon : **Vue d'ensemble** avec les boutons **Appels** et **Connexions**, les clients, **Applications connectées**, ce qui existe (**Points d'accès API** ou **Outils MCP**) et **Configuration** avec **Paramètres** et **Limites de requêtes**. Les appels et les connexions figurent dans le journal d'audit ; les boutons l'ouvrent déjà filtré.

## Fonctions

| Fonction | Où |
|---|---|
| [Créer un client API](einrichten/api-client-anlegen.md) | **API › Clients API** |
| Consulter les points d'accès API | **API › Points d'accès API** |
| [Limites de requêtes](einrichten/rate-limits.md) | **API › Configuration › Limites de requêtes** et **MCP › Configuration › Limites de requêtes** |
| [Retracer les appels API](einrichten/api-protokolle.md) | Boutons **Appels** et **Connexions** sur **API › Vue d'ensemble**, **Appels** dans le client API |
| [Paramètres de l'API](einrichten/api-einstellungen.md) | **API › Configuration › Paramètres** |
| [Connecter Claude à atrion](../mcp/einrichten/claude-verbinden.md) | dans Claude : **Paramètres › Connecteurs** |
| [Paramètres MCP](../mcp/einrichten/mcp-einstellungen.md) | **MCP › Configuration › Paramètres** |
| [Créer un client OAuth](../mcp/einrichten/oauth-client-anlegen.md) | **MCP › Clients OAuth** |
| [Connecter votre propre programme via MCP](../mcp/einrichten/mcp-schluessel.md) | **API › Clients API** |
| [Applications connectées](../mcp/einrichten/verbundene-apps.md) | **MCP › Applications connectées** et **API › Applications connectées** |
| [Outils MCP](../mcp/einrichten/mcp-werkzeuge.md) | **MCP › Outils MCP** |
| [Retracer les appels MCP](../mcp/einrichten/mcp-protokolle.md) | Boutons **Appels** et **Connexions** sur **MCP › Vue d'ensemble** |

Les détails techniques figurent dans la [documentation de l'API](grundlagen.md) et la [documentation MCP](../mcp/mcp-server.md).

**Import depuis un ancien système.** L'importateur atrion reprend les données d'un ancien système via un client API ordinaire. Il peut faire ce que l'utilisateur du client peut faire : avec le rôle **atrion Administrator**, il crée des gérances et des équipes, note pour chaque enregistrement sa provenance et reprend des mandats dans leur état antérieur (créer des mandats déjà terminés, les activer, les résilier et les archiver). Les anciens propriétaires d'objets en propriété par étages sont repris comme historique si leur premier et leur dernier jour sont connus. Un essai à blanc de l'importateur figure dans l'audit comme un seul événement, et non comme des milliers de modifications. L'importateur ne fait que créer et ne modifie aucun enregistrement existant. Il y a un seul import par instance : atrion en refuse un deuxième. Une exécution interrompue n'est pas poursuivie ; l'instance est réinstallée et l'import recommence. Une exécution ne peut pas être annulée via l'interface. L'importateur ne confirme jamais de comptes bancaires : une personne le fait ensuite, voir [Confirmer les comptes bancaires des mandats](../benutzer/datenqualitaet/index.md#confirmer-les-comptes-bancaires-des-mandats).

## Paramètres

Sous **API › Configuration › Paramètres** (API REST) :

| Paramètre | Signification |
|---|---|
| OpenAPI | La description de l'interface REST |
| Jeton client credentials | Durée de validité du jeton d'un programme |
| Limites de requêtes | Mène à la liste des limites, aussi sous **API › Configuration › Limites de requêtes** |

Sous **MCP › Configuration › Paramètres** :

| Paramètre | Signification |
|---|---|
| Adresse MCP | L'adresse que vous saisissez comme connecteur dans Claude, ChatGPT ou Copilot Studio |
| Consentement, Consentement le plus long | Combien de temps une app connectée peut travailler sans nouveau consentement |
| Jeton d'accès | Durée de validité d'un jeton ; l'app le renouvelle elle-même |

## Droits

Seul **atrion Administrator** voit les apps **API** et **MCP**. Un client API ne voit que les mandats que vous lui ouvrez et, avec **Lecture seule**, ne peut rien modifier. Une app connectée travaille avec les droits de la personne qui l'a connectée. atrion n'affiche un secret client qu'une seule fois et ne l'enregistre que chiffré. Un nouveau secret remplace l'ancien immédiatement. Désactiver un client supprime tous ses jetons.

**atrion Administrator** voit dans le journal d'audit les appels via REST et MCP et les connexions, même sans les droits de l'[audit](../benutzer/administration/audit/audit_trail.md) ; seules les personnes ayant **Audit : Lecture** voient le reste de l'audit.
