---
description: "Classer des documents dans l’entrée d’atrion : les téléverser, les vérifier dans la liste Traiter, les reconnaître à nouveau et les classer."
---

# Classer des documents

Téléversez des documents dans l’**Entrée**. atrion les lit. Sous **Traiter**, vous voyez ce qui est prêt et où il manque quelque chose.

## Qui peut le faire

Les personnes ayant le rôle **atrion Entrée: classer**. Elles classent dans les mandats qu’elles voient.

## Étapes

1. Ouvrez **Entrée** et cliquez sur **Téléverser**. Déposez les fichiers sur **Déposer des documents ici**, ou cliquez dessus et choisissez-les. Une fois tous les fichiers téléversés, la fenêtre se ferme et les documents figurent dans la liste **Traiter**.

    ![Téléverser des documents dans l’entrée](../../../assets/screenshots/dokumente-ablegen/01-hochladen.png)

2. Dans la liste **Traiter** figurent tous les documents qui ne sont pas encore classés. Le **Statut** indique où ils en sont. Sélectionnez les documents au statut **Prêt** avec les cases à gauche et cliquez sur **Classer**.

    ![La liste Traiter avec le statut de chaque document](../../../assets/screenshots/dokumente-ablegen/02-verarbeiten.png)

3. S’il manque quelque chose, cliquez sur le document. À gauche, vous le voyez avec les passages marqués, à droite les indications. Si plusieurs objets correspondent, choisissez-en un d’un clic. Vous confirmez toujours vous-même une partie : comparez le nom dans le document avec la proposition et cliquez dessus.

    ![Confirmer la partie d’une résiliation](../../../assets/screenshots/dokumente-ablegen/03-partei-bestaetigen.png)

4. Quand tout est là, **Prêt à classer** s’affiche. Vérifiez le nom et cliquez sur **Classer**. Le document reçoit une référence et figure dans l’onglet **Documents** du mandat, de l’immeuble et de l’objet.

    ![Une résiliation est prête à classer](../../../assets/screenshots/dokumente-ablegen/04-bereit.png)

5. Si quelque chose est au mauvais endroit, retirez le filtre dans la recherche, ouvrez le document classé et cliquez sur **Reprendre**. Il revient sous **Traiter** et garde sa référence.

    ![Un document classé automatiquement](../../../assets/screenshots/dokumente-ablegen/05-abgelegt.png)

## Le statut

| Statut | Ce qu’il signifie |
|---|---|
| **En cours** | atrion lit encore le document ou attend le fournisseur d’IA. |
| **À vérifier** | Une indication manque ou est incertaine. La liste dit laquelle. |
| **Prêt** | Tout est là et sans ambiguïté. Vous pouvez le classer. |
| **Classé** | Le document est dans le mandat. |

## Remarques

- atrion retient le compte et le numéro de client des documents que vous classez. Il propose le même mandat pour le document suivant avec le même numéro.
- Si atrion a mal lu un document, cliquez sur **Reconnaître à nouveau**, dans le document ou dans la liste pour plusieurs à la fois. atrion le lit alors plus à fond. Ce que vous avez saisi vous-même reste.
- Si vous sélectionnez aussi des documents qui ne sont pas prêts, atrion ne classe que les autres et nomme le reste avec le motif.
- Les PDF, scans et photos en allemand, français et italien conviennent le mieux. Vous pouvez aussi classer d’autres fichiers ; atrion ne les lit pas.
- Si un document concerne tout l’immeuble et non un objet, cliquez sur la proposition correspondante à la ligne de l’objet.
- Si le document porte une référence d’atrion, par exemple un contrat signé, atrion propose **Nouvelle version de**. La référence reste, les versions précédentes aussi.
- Si le même fichier arrive une deuxième fois, atrion le signale.
- **Rejeter** sert pour la publicité et le courrier mal adressé.
- Par l’interface : `inbox_entry_create`, `inbox_entry_update`, `inbox_entry_file` et `inbox_entry_take_back`.
