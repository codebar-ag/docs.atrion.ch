---
description: "Retracer les modifications dans atrion : dans le journal d'audit, personne, heure, canal, enregistrement, ancienne et nouvelle valeur."
---

# Retracer les modifications

Voir pour chaque modification qui a changé quelle valeur, quand, comment et par quel chemin, et parcourir toutes les autres entrées de l'audit.

## Qui peut le faire

Les personnes ayant le droit **Audit : Lecture**. Le compte d'administration l'a dès le départ.

## Étapes

1. Ouvrez **Audit › Journaux**. La liste montre toutes les entrées des 7 derniers jours en une seule liste : **Modifications**, **Événements** comme les connexions, **Tâches** (exécutions d'actions planifiées) et **Accès en lecture sensibles**. Chaque ligne indique l'heure, le type, le texte, le résultat, la personne et le **Canal**, par exemple l'interface, l'API, MCP ou une action planifiée. Avec les filtres du champ de recherche, vous choisissez les types, le canal, la gravité ou la période, et vous regroupez par type, personne, modèle ou jour.

    ![Ouvrez Audit › Journaux](../../../assets/screenshots/aenderungen-nachvollziehen/01-liste.png)

2. Ouvrez une modification. L'onglet **Ancien/nouveau** montre l'ancienne et la nouvelle valeur de chaque champ, pour les enregistrements liés le nom suivi du numéro interne entre parenthèses. **Ouvrir l'enregistrement** mène à l'enregistrement modifié, **Ouvrir la requête** à la requête dans laquelle la modification a eu lieu.

    ![Ouvrez une modification](../../../assets/screenshots/aenderungen-nachvollziehen/02-eintrag.png)

## Remarques

- Au départ, la liste masque les **Requêtes** (chaque appel dans l'interface et via les interfaces), car elles forment la plupart des entrées. Ajoutez-les avec le filtre **Requêtes**. Les appels via REST et MCP y figurent avec le nom de leur opération, par exemple `mandate.create` ; la route figure dans la colonne **Détail**, que vous ajoutez avec l'icône à droite de l'en-tête de la liste.
- Un essai à blanc via les interfaces porte la mention « (essai à blanc) », par exemple `batch (essai à blanc)`, car il n'a rien enregistré. Les filtres **Essai à blanc** et **Sans essais à blanc** n'affichent que les essais à blanc ou les masquent.
- Si quelqu'un modifie un enregistrement plusieurs fois en une étape, il y a une seule modification avec la première ancienne et la dernière nouvelle valeur. Si la modification a été provoquée par une autre opération, par exemple la création d'une entreprise, celle-ci figure sous **Déclenché par**.
- Les modifications d'un seul enregistrement se voient aussi directement dans son onglet [Historique](../../im-alltag/datensaetze-bearbeiten/verlauf-ansehen.md).
- Les accès en lecture sont journalisés sans valeurs de champs. Si une requête a lu des enregistrements, son onglet **Consulté** les nomme ; sinon, cet onglet n'apparaît pas. **Méthode** donne le nom de la liste lue, par exemple `contact.address_list` pour la liste d'adresses. Cela vaut aussi pour les programmes qui lisent via REST ou MCP : vous y voyez en plus le client et l'opération. L'audit n'enregistre jamais de secrets comme les mots de passe.
