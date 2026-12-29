---
description: "Parties dans atrion : consulter couples mariés, hoiries et autres communautés avec leurs membres, rôles et parts."
---

# Consulter les parties

Voir qui fait partie d'une partie, par exemple un couple marié ou une hoirie, avec rôle et part.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**.

## Étapes

1. Ouvrez **Gérance › Contacts › Parties**. La liste montre chaque partie avec numéro, type, nom, adresse et membres actuels.

    ![Ouvrez Gérance › Contacts › Parties](../../../assets/screenshots/parteien/01-liste.png)

2. Ouvrez une partie. Type de communauté, canal de notification, langue et adresse figurent en haut ; l'onglet **Membres** liste tous les membres avec **Rôle**, **Part**, **Membre depuis** et **Membre jusqu'au**.

    ![Ouvrez une partie](../../../assets/screenshots/parteien/02-mitglieder.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255248435?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Consulter les parties" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- La liste **Parties** s'ouvre avec le filtre **Mandats choisis** : elle ne montre que les parties des mandats choisis dans le sélecteur de sociétés en haut à droite : les parties titulaires de l'un de ces mandats ou propriétaires de l'un de ses immeubles ou de l'un de leurs objets en propriété par étages (propriété qui n'a pas pris fin), ainsi que les locataires et cautions de ses baux. Si seule la société de gérance est choisie en haut à droite, ou si toutes les entrées sont cochées, la liste s'ouvre sans filtre et montre toutes les parties. Si une nouvelle partie manque dans la liste, retirez le filtre dans la recherche avec **×**.
- Les anciens membres restent dans la liste en gris, avec la date et le motif de leur départ.
- atrion forme lui-même le nom d'une communauté tant que vous ne lui donnez pas de [nom propre](partei-anlegen.md#remarques). Il compose la formule d'appel à partir de ses membres.
- Le rôle apparaît selon le sexe du membre lorsque la langue a deux formes ; sans indication, sous la forme neutre.
- Vous ajoutez des membres avec **Ajouter un membre**. Vous corrigez une affiliation mal saisie avec le crayon **Corriger** dans sa ligne et une note. Si **Membre depuis** est vide, personne ne sait depuis quand quelqu'un en fait partie ; vous complétez ou videz la date de la même façon.
- Chaque partie garde au moins un membre, une communauté aussi. Lorsqu'un membre change, choisissez le nouveau membre sous **Successeur** en mettant fin à l'affiliation : il reprend rôle et part dès le lendemain. Une partie qui n'existe plus est archivée avec ses membres.
- Une partie ne peut être archivée que lorsqu'elle n'est plus titulaire d'un mandat non archivé et ne possède plus d'immeuble en brouillon ou actif ni d'objet en propriété par étages. Sinon atrion montre toutes les raisons au clic sur **Archiver**. Une partie archivée libère ses membres.
- Les membres d'une communauté de propriétaires par étages ne sont pas tenus à la main : ils découlent des propriétaires de ses objets (voir [Propriété par étages](../bestand/index.md#propriete-par-etages)). La partie vous indique d'où viennent ses membres ; **Ajouter un membre**, **Terminer** et **Corriger** n'apparaissent alors pas.
- Une partie saisie par erreur est supprimée par un **atrion Administrator** avec **Supprimer la saisie erronée**, tant qu'aucun mandat n'y renvoie. Sinon elle est archivée, afin de conserver son historique.
- L'onglet **Historique** montre chaque modification de la partie : quand, qui, par quel canal, et la valeur avant et après. Comme tout formulaire d'atrion, chaque contact, chaque mandat et chaque liste de données de base a cet onglet.
