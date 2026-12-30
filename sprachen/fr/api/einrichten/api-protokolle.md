---
description: "Retracer les appels de l'API REST d'atrion : chaque requête et chaque connexion OAuth dans le journal d'audit, avec client, personne et résultat."
---

# Retracer les appels API

Voir quels programmes ont envoyé quelles requêtes à atrion via l'API REST et quand ils ont obtenu un jeton.

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator**. Dans le journal d'audit, elles ne voient que les appels via REST et MCP et les connexions, pas le reste de l'audit.

## Étapes

1. Ouvrez l'app **API**. En bas de la **Vue d'ensemble** se trouvent les boutons **Appels** et **Connexions**.

    ![Ouvrez l'app API](../../assets/screenshots/api-protokolle/01-uebersicht.png)

2. Cliquez sur **Appels**. atrion ouvre le journal d'audit avec les **Appels REST** des 7 derniers jours : horodatage, opération, résultat, personne et canal. L'opération figure dans la colonne **Texte**, par exemple `mandate.create`. Les erreurs sont en rouge. Le programme qui a appelé apparaît dans la colonne **Client**, que vous ajoutez avec l'icône à droite de l'en-tête de la liste. Le champ de recherche permet d'affiner.

    ![Cliquez sur Appels](../../assets/screenshots/api-protokolle/02-aufrufe.png)

3. Dans la vue d'ensemble, cliquez sur **Connexions**. La liste montre les 30 derniers jours : quand un programme a obtenu un jeton, quand un client a été créé, modifié ou désactivé, quand une personne a connecté ou déconnecté une app, les connexions refusées, les limites de requêtes dépassées et les essais à blanc.

    ![Cliquez sur Connexions](../../assets/screenshots/api-protokolle/03-verbindungen.png)

## Remarques

- Retirez le filtre **7 derniers jours** ou **30 derniers jours** pour voir les entrées plus anciennes.
- Les appels d'un seul programme s'ouvrent avec le bouton **Appels** en haut de son [client API](api-client-anlegen.md).
- Les journaux ne contiennent ni jetons ni contenu des requêtes. L'adresse figure dans la colonne **Détail**, à ajouter de la même façon, et seulement comme modèle, sans numéros ni paramètres.
- Un essai à blanc et une entrée échouée d'un appel groupé ne laissent aucun événement métier, car rien n'a été enregistré. L'appel lui-même figure dans la liste, un essai à blanc avec la mention « (essai à blanc) », par exemple `batch (essai à blanc)`. Avec les filtres **Essai à blanc** et **Sans essais à blanc**, vous n'affichez qu'eux ou vous les masquez. Un appel groupé en essai à blanc figure en plus sous **Connexions** comme **Essai à blanc**, avec le nombre d'entrées et d'erreurs.
- Les événements désignent un client et les autres enregistrements par leur code ou leur numéro, jamais par un numéro interne de la base de données.
- Si une modification d'un client API, d'un client OAuth ou d'une app connectée ne peut pas être journalisée, atrion la refuse.
- Les entrées ne sont jamais supprimées.
- Un clic sur une ligne ouvre l'appel. Ce qu'il a modifié et lu, et ce qui s'est passé d'autre dans la même session, atrion ne le montre qu'aux personnes ayant le droit **Audit : Lecture**.
- Les appels des assistants IA se trouvent sous [Retracer les appels MCP](../../mcp/einrichten/mcp-protokolle.md).
- La liste fait partie de l'[audit](../../benutzer/administration/audit/aenderungen-nachvollziehen.md). Qui a le droit **Audit : Lecture** y trouve aussi, sous **Audit › Journaux**, ce que les personnes ont fait dans l'interface.
