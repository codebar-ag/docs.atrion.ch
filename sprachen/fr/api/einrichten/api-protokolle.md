---
description: "Retracer les appels de l'API REST d'atrion : chaque requête et chaque connexion OAuth dans le journal d'audit, avec client, personne et résultat."
---

# Retracer les appels API

Voir quels programmes ont envoyé quelles requêtes à atrion via l'API REST et quand ils ont obtenu un jeton.

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator**. Dans le journal d'audit, elles ne voient que les appels via REST et MCP et les connexions, pas le reste de l'audit.

## Étapes

1. Ouvre **Administration › Interfaces › API**. En bas de la **Vue d'ensemble** se trouvent les boutons **Appels** et **Connexions**.

    ![Ouvre Administration › Interfaces › API](../../assets/screenshots/api-protokolle/01-uebersicht.png)

2. Clique sur **Appels**. atrion ouvre le journal d'audit avec les **Appels REST** des 7 derniers jours : horodatage, adresse, résultat, personne et canal. Les erreurs sont en rouge. Le champ de recherche permet d'affiner.

    ![Clique sur Appels](../../assets/screenshots/api-protokolle/02-aufrufe.png)

3. Dans la vue d'ensemble, clique sur **Connexions**. La liste montre les 30 derniers jours : quand un programme a obtenu un jeton, quand un client a été créé ou modifié et quand une personne a connecté ou déconnecté une app.

    ![Clique sur Connexions](../../assets/screenshots/api-protokolle/03-verbindungen.png)

## Remarques

- Retire le filtre **7 derniers jours** ou **30 derniers jours** pour voir les entrées plus anciennes.
- Les appels d'un seul programme s'ouvrent avec le bouton **Appels** en haut de son [client API](api-client-anlegen.md).
- Les journaux ne contiennent ni jetons ni contenu des requêtes.
- Les appels des assistants IA se trouvent sous [Retracer les appels MCP](../../mcp/einrichten/mcp-protokolle.md).
- La liste fait partie de l'[audit](../../benutzer/administration/audit/aenderungen-nachvollziehen.md). Qui a le droit **Audit : Lecture** y trouve aussi, sous **Administration › Surveillance › Audit › Journaux**, ce que les personnes ont fait dans l'interface.
