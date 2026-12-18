---
description: "La vue d'ensemble dans atrion : vos gérances avec leurs mandats en un coup d'œil, avec recherche, filtres et les immeubles de chaque mandat."
---

# Vue d'ensemble

La vue d'ensemble montre d'un coup d'œil comment votre gérance est organisée : la société de gérance, en dessous les gérances et dans chacune les mandats que vous voyez.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**. Vous voyez ici les mêmes mandats que dans la liste **Mandats** : comme atrion User les mandats de vos gérances et ceux que vous avez ouverts vous-même, comme atrion Administrator tous.

## Étapes

1. Ouvrez l'app **Gérance**. Elle s'ouvre sur **Vue d'ensemble**. Sous la société de gérance figure chaque gérance avec son code et son nom, et en dessous ses mandats sous forme de cartes, avec numéro, nom, type de mandat et lieu. La flèche devant une gérance la replie ou la déplie.

    ![La vue d'ensemble avec les gérances et les mandats](../../assets/screenshots/uebersicht/01-karte.png)

2. En haut se trouve la même recherche que dans toutes les listes d'Odoo, avec le filtre **Actif** déjà posé : vous voyez les mandats gérés aujourd'hui, c'est-à-dire les brouillons, les actifs et ceux résiliés à une date ultérieure. La flèche à droite de la recherche ouvre le menu : sous **Filtres** se trouvent **Actif**, les types de mandat **Immeuble locatif**, **PPE (propriété par étages)** et **Société coopérative**, ainsi que **Brouillon** et **Résilié** ; sous **Favoris** vous enregistrez une recherche dont vous avez souvent besoin.

    ![Les filtres de la vue d'ensemble](../../assets/screenshots/uebersicht/02-filter.png)

3. Tapez par exemple *Bewirtschaftung Zürich* dans la recherche et choisissez **Rechercher Gérance pour: Bewirtschaftung Zürich**. Tapez ensuite *Muster* et appuyez sur Entrée. Sans choix, atrion cherche sous **Mandat** dans le numéro, le nom, le lieu et le type du mandat ainsi que dans le code et le nom de sa gérance. Vous pouvez aussi chercher par **Type de mandat**, **Équipe** ou **Adresse du titulaire**. Chaque recherche apparaît comme un champ à part dans la barre de recherche ; **×** la retire.

    ![Filtré par gérance et par nom](../../assets/screenshots/uebersicht/03-suche.png)

4. Cliquez sur un mandat. Une boîte de dialogue montre ses immeubles, chacun avec numéro, nom, NPA et lieu, type d'immeuble et le nombre de ses objets.

    ![Les immeubles d'un mandat dans la boîte de dialogue](../../assets/screenshots/uebersicht/04-liegenschaften.png)

5. **↗** ouvre le formulaire, ici à côté de l'immeuble **101 · Seestrasse 12**. Le même symbole figure sur chaque carte de mandat et dans la ligne de chaque gérance.

    ![Le formulaire de l'immeuble](../../assets/screenshots/uebersicht/05-formular.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1256538600?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Vue d'ensemble" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- La vue d'ensemble ne fait que montrer. Vous modifiez dans le formulaire que **↗** ouvre.
- Sans le filtre **Actif**, vous voyez aussi les mandats terminés et archivés.
- Il n'y a pas de **Regrouper par** ici : la vue d'ensemble est toujours organisée par gérance.
- Vous revenez à tout moment à la vue d'ensemble par le menu **Vue d'ensemble** ou le fil d'Ariane en haut à gauche.
- Comme atrion Administrator, vous décidez dans les autorisations qui voit quels mandats ; vous le vérifiez sous [Qui voit quoi](../administration/berechtigungen/wer-sieht-was.md).
