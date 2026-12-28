---
description: "Ajouter des documents dans atrion : les classer dans le mandat, l’immeuble, l’objet ou la partie avec leur type de document."
---

# Ajouter des documents

Vous classez un fichier là où il doit être. atrion lui donne une référence et le range dans le dossier de l’immeuble ou du mandat.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**, pour les mandats qu’elles voient.

## Étapes

1. Ouvrez le mandat, l’immeuble, le bâtiment, l’objet ou la partie et choisissez l’onglet **Documents**. Cliquez sur **Ajouter** ou déposez les fichiers sur l’onglet. Choisissez le **Type de document** et cliquez sur **Ajouter**.

    ![Ajouter un document](../../../assets/screenshots/dokumente-hinzufuegen/01-hinzufuegen.png)

2. Le document figure dans l’onglet, avec son type et sa référence. Le nombre dans l’onglet compte tous les documents.

    ![Onglet Documents](../../../assets/screenshots/dokumente-hinzufuegen/02-reiter.png)

## Remarques

- atrion classe aussi les pièces jointes des messages d’un enregistrement.
- Une nouvelle version garde la référence ; les versions précédentes restent.
- Les documents sont archivés. La suppression n’est possible qu’après la durée de conservation, qui dépend du type de document et du mandat.
- Un fichier peut avoir au plus la taille fixée sous [Paramètres](../atrion_settings.md), 50 Mo après l’installation.
- Par l’interface : `document_create`, `document_update` et `document_archive`.
