---
description: "Les journaux de l'interface atrion : requêtes REST avec heure, client, personne, appel, statut, résultat et durée."
---

# Retracer les requêtes REST

Voir quels programmes ont envoyé quelles requêtes à atrion via l'API REST.

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator**.

## Étapes

1. Ouvrez **API › Journaux**. Choisissez **Requêtes REST**.

    ![Ouvrez API › Journaux](../../assets/screenshots/api-protokolle/01-menue.png)

2. La liste montre les 7 derniers jours avec horodatage, client, personne, appel, statut, résultat et durée. Le champ de recherche affine encore.

    ![La liste montre les 7 derniers jours avec horodatage, client, personne, appel, statut, résultat et durée](../../assets/screenshots/api-protokolle/02-rest.png)

## Remarques

- Retirez le filtre **7 derniers jours** pour voir des requêtes plus anciennes.
- Les journaux ne contiennent ni clés ni contenus de requêtes.
- Les appels des assistants d'IA se trouvent sous [Retracer les appels MCP](../../mcp/einrichten/mcp-protokolle.md).
- Ce que les personnes ont fait dans l'interface est montré par l'[audit](../../benutzer/administration/audit/audit-dashboard.md).
