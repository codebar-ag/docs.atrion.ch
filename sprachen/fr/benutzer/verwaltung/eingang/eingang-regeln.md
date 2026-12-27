---
description: "Règles de l’entrée d’atrion : par type de document, classer automatiquement ou toujours vérifier, et créer des tâches pour une personne."
---

# Règles de l’entrée

Pour chaque type de document, vous décidez si atrion classe lui-même un document sans équivoque et qui reçoit ensuite une tâche.

## Qui peut le faire

Les personnes ayant les deux rôles : **atrion Administrator** et **atrion Entrée: classer**. Avec **atrion Entrée: classer** seul, vous voyez les règles sans pouvoir les modifier.

## Étapes

1. Ouvrez **Entrée › Règles**. Chaque type de document a une règle. Au début, toutes indiquent **Toujours vérifier**. La liste montre combien de documents ont été vérifiés et pour combien d’entre eux les propositions étaient justes.

    ![Règles par type de document](../../../assets/screenshots/eingang-regeln/01-regeln.png)

2. Ouvrez une règle. Sous **Classement**, choisissez **Classer automatiquement** si atrion peut classer lui-même un document de ce type. Sous **Tâche pour**, choisissez la personne qui reçoit une tâche après le classement et, dessous, ce qu’il faut faire.

    ![Une règle avec une tâche](../../../assets/screenshots/eingang-regeln/02-regel.png)

## Remarques

- atrion ne classe automatiquement que si tout est sans équivoque. Sinon, le document attend sous **À vérifier**.
- Un document qui ne cite que le nom d’un mandat est toujours vérifié par une personne. Il n’est classé automatiquement que s’il indique aussi le numéro du mandat, un compte, l’IDE ou l’adresse e-mail du propriétaire, ou si atrion trouve l’immeuble, par exemple grâce à l’adresse. Un numéro de client seul ne suffit pas. Vous vérifiez donc vous-même les contrats de gérance et les procurations sans numéro de mandat.
- Les types de documents avec une partie, comme la résiliation et le contrat de bail, sont toujours vérifiés par une personne.
- Laissez d’abord un type de document sur **Toujours vérifier** et regardez combien de fois les propositions sont justes. Ne changez que si au plus un document sur cent était faux.
- Votre hébergeur peut mesurer la reconnaissance auparavant, avec un jeu de test de 162 documents inventés et votre fournisseur d’IA.
- Seule une personne qui voit le mandat du document reçoit la tâche.
- Par l’interface : `inbox_rule_search`, `inbox_rule_read` et `inbox_rule_update`.
