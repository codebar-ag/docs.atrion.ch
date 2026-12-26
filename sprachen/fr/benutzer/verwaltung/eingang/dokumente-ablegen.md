---
description: "Classer des documents dans l’entrée d’atrion : les déposer, vérifier les propositions, choisir la partie ou l’objet et reprendre un classement."
---

# Classer des documents

Déposez des documents dans l’entrée. atrion les lit et montre où ils doivent aller. Vous choisissez ce qui reste ouvert.

## Qui peut le faire

Les personnes ayant le rôle **atrion Entrée: classer**. Elles classent dans les mandats qu’elles voient.

## Étapes

1. Ouvrez **Entrée** et déposez les fichiers sur **Déposer des documents ici**. Sous **À vérifier** figure ce qui vous attend. Choisissez un document : au milieu, vous le voyez avec les passages marqués, à droite les indications. Si plusieurs objets correspondent, choisissez-en un d’un clic.

    ![Un rapport de travail dans l’entrée avec deux objets possibles](../../../assets/screenshots/dokumente-ablegen/01-eingang.png)

2. Vous confirmez toujours vous-même une partie. Comparez le nom dans le document avec la proposition et cliquez dessus.

    ![Confirmer la partie d’une résiliation](../../../assets/screenshots/dokumente-ablegen/02-partei-bestaetigen.png)

3. Quand tout est là, **Prêt à classer** s’affiche. Vérifiez le nom et cliquez sur **Classer**. Le document reçoit une référence et figure dans l’onglet **Documents** du mandat, de l’immeuble et de l’objet.

    ![Une résiliation est prête à classer](../../../assets/screenshots/dokumente-ablegen/03-bereit.png)

4. Sous **Classé**, vous voyez les derniers documents et si atrion les a classés (**Automatique**) ou si une personne les a vérifiés (**Vérifié**). Si quelque chose est au mauvais endroit, cliquez sur **Reprendre**. Le document revient dans l’entrée et garde sa référence.

    ![Un document classé automatiquement](../../../assets/screenshots/dokumente-ablegen/04-abgelegt.png)

## Remarques

- Les PDF, scans et photos en allemand, français et italien conviennent le mieux. Vous pouvez aussi classer d’autres fichiers ; atrion ne les lit pas.
- Si un document concerne tout l’immeuble et non un objet, cliquez sur la proposition correspondante à la ligne de l’objet.
- Si le document porte une référence d’atrion, par exemple un contrat signé, atrion propose **Nouvelle version de**. La référence reste, les versions précédentes aussi.
- Si le même fichier arrive une deuxième fois, atrion le signale.
- **Rejeter** sert pour la publicité et le courrier mal adressé.
- Par l’interface : `inbox_entry_create`, `inbox_entry_update`, `inbox_entry_file` et `inbox_entry_take_back`.
