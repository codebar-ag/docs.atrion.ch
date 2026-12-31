---
description: "Trouver des documents dans atrion : les consulter dans l’objet, l’immeuble ou le mandat et chercher dans le nom, le texte et la référence."
---

# Trouver des documents

Un clic ouvre un document à côté de votre travail, avec un aperçu et toutes les indications. La recherche dans la barre du haut trouve chaque document que vous pouvez voir.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**, pour les mandats qu’elles voient.

## Étapes

1. Cliquez sur un document dans l’onglet **Documents**. Vous voyez l’aperçu, le type de document, la référence, les versions et les enregistrements auxquels il appartient ; un clic sur un enregistrement l’ouvre. **Ouvrir** montre le document entier, **Télécharger** l’enregistre.

    ![Un document avec aperçu et indications](../../../assets/screenshots/dokumente-finden/01-ansicht.png)

2. Cliquez sur **Rechercher un document** dans la barre du haut et saisissez un mot. atrion cherche dans le nom, le texte du fichier, la référence et les noms des enregistrements.

    ![Recherche dans tous les documents](../../../assets/screenshots/dokumente-finden/02-suche.png)

## Remarques

- Dans l’application **Documents**, les mandats sont classés par numéro, avec leurs immeubles en dessous. Les documents qui n’appartiennent qu’à une partie se trouvent sous **Parties sans mandat**. Ce qui attend encore dans l’entrée n’apparaît que dans l’application **Entrée**.
- Un mandat montre aussi les documents de ses immeubles, un immeuble ceux de ses bâtiments et de ses objets.
- Dans l’onglet, vous cherchez par nom, texte ou référence comme dans chaque liste. La flèche à droite de la recherche ouvre les filtres **Ajouté**, **Généré**, **Date du document** et **Valable jusqu'au** et permet de grouper par type de document, provenance ou date. Au-delà de 40 documents, la liste se répartit sur plusieurs pages.
- Les touches fléchées mènent au document suivant, Échap ferme la vue.
- atrion lit le texte d’un nouveau document en arrière-plan ; la recherche le trouve après quelques minutes. Si le texte manque en tout ou en partie, la vue indique le motif, et **Relire le texte** le fait lire encore une fois. Les fichiers Word, Excel et autres fichiers bureautiques dont la lecture a pris trop de temps lors du classement sont relus plus tard automatiquement, trois fois au plus. La recherche ne trouve les scans et les photos classés que si leur reconnaissance est activée sous [Paramètres](../atrion_settings.md).
- Par l’interface : `document_search`, `document_read` et `document_download`.
