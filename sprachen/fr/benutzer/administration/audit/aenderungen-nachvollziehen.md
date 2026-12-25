---
description: "Retracer les modifications dans atrion : dans le journal d'audit, personne, heure, canal, enregistrement, ancienne et nouvelle valeur."
---

# Retracer les modifications

Voir pour chaque modification qui a changé quelle valeur, quand, comment et par quel chemin, et parcourir toutes les autres entrées de l'audit.

## Qui peut le faire

Les personnes ayant le droit **Audit : Lecture**. Le compte d'administration l'a dès le départ.

## Étapes

1. Ouvre **Administration › Surveillance › Audit › Journaux**. La liste montre toutes les entrées des 7 derniers jours en une seule liste : **Modifications**, **Événements** comme les connexions, **Tâches** (exécutions d'actions planifiées) et **Accès en lecture sensibles**. Chaque ligne indique l'heure, le type, le texte, le résultat, la personne et le **Canal**, par exemple l'interface, l'API, MCP ou une action planifiée. Avec les filtres du champ de recherche, tu choisis les types, le canal, la gravité ou la période, et tu regroupes par type, personne, modèle ou jour.

    ![Ouvre Administration › Surveillance › Audit › Journaux](../../../assets/screenshots/aenderungen-nachvollziehen/01-liste.png)

2. Ouvre une modification. L'onglet **Ancien/nouveau** montre l'ancienne et la nouvelle valeur de chaque champ. **Ouvrir l'enregistrement** mène à l'enregistrement modifié, **Ouvrir la requête** à la requête dans laquelle la modification a eu lieu.

    ![Ouvre une modification](../../../assets/screenshots/aenderungen-nachvollziehen/02-eintrag.png)

## Remarques

- Au départ, la liste masque les **Requêtes** (chaque appel dans l'interface et via les interfaces), car elles forment la plupart des entrées. Ajoute-les avec le filtre **Requêtes**.
- Si quelqu'un modifie un enregistrement plusieurs fois en une étape, il y a une seule modification avec la première ancienne et la dernière nouvelle valeur. Si la modification a été provoquée par une autre opération, par exemple la création d'une entreprise, celle-ci figure sous **Déclenché par**.
- Les modifications d'un seul enregistrement se voient aussi directement dans son onglet [Historique](../../im-alltag/datensaetze-bearbeiten/verlauf-ansehen.md).
- Les accès en lecture sont journalisés sans valeurs de champs. L'audit n'enregistre jamais de secrets comme les mots de passe.
