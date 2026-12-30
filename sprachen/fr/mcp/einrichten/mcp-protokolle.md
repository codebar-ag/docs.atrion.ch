---
description: "Retracer les appels MCP dans atrion : quel assistant IA a accédé à atrion pour quelle personne, dans le journal d'audit avec le résultat."
---

# Retracer les appels MCP

Voir quels assistants IA ont accédé à atrion via MCP, pour qui et avec quel résultat.

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator**. Dans le journal d'audit, elles ne voient que les appels via REST et MCP et les connexions, pas le reste de l'audit.

## Étapes

1. Ouvrez l'app **MCP**. En bas de la **Vue d'ensemble** se trouvent les boutons **Appels** et **Connexions**.

    ![Ouvrez l'app MCP](../../assets/screenshots/mcp-protokolle/01-uebersicht.png)

2. Cliquez sur **Appels**. atrion ouvre le journal d'audit avec les **Appels MCP** des 7 derniers jours : horodatage, opération, résultat, personne et canal. Les erreurs sont en rouge. Le champ de recherche permet d'affiner.

    ![Cliquez sur Appels](../../assets/screenshots/mcp-protokolle/02-aufrufe.png)

## Remarques

- Retirez le filtre **7 derniers jours** pour voir les appels plus anciens.
- **Connexions** montre quand un assistant s'est connecté, quand une personne a connecté ou déconnecté une app et quand un programme a obtenu un jeton.
- L'outil utilisé par un appel figure dans la colonne **Texte** sous le nom de l'opération : `mandate.search` pour l'outil `mandate_search`. Les requêtes sans opération y figurent avec leur méthode MCP, par exemple `tools/list`. L'assistant qui a appelé apparaît dans la colonne **Client**, que vous ajoutez avec l'icône à droite de l'en-tête de la liste.
- Les journaux ne contiennent ni jetons ni contenu des appels.
- Un essai à blanc et un appel échoué ne laissent aucun événement métier, car rien n'a été enregistré. L'appel lui-même figure dans la liste, un essai à blanc avec la mention « (essai à blanc) ». Avec les filtres **Essai à blanc** et **Sans essais à blanc**, vous n'affichez qu'eux ou vous les masquez.
- Si une modification d'un client OAuth ou d'une app connectée ne peut pas être journalisée, atrion la refuse.
- Les entrées ne sont jamais supprimées.
- Un clic sur une ligne ouvre l'appel. Ce qu'il a modifié et lu, et ce qui s'est passé d'autre dans la même session, atrion ne le montre qu'aux personnes ayant le droit **Audit : Lecture**.
