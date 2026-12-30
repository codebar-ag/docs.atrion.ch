---
description: "Décider ce qu'une personne peut voir et faire dans atrion. Pas à pas avec images, pour l'administration de votre entreprise."
---

# Définir les droits d'accès

Décider ce qu'une personne peut voir et faire dans atrion.

## Qui peut le faire

Uniquement l'administration, c'est-à-dire les personnes ayant le rôle **Administrateur**.

## Étapes

1. Ouvrez **Paramètres › Utilisateurs & Sociétés › Utilisateurs** et la personne. Dans l'onglet **Droits d'accès**, choisissez sous **Rôle** **Restreint**, **Utilisateur** ou **Administrateur** et adaptez en dessous les droits par domaine.

    ![Ouvrez Paramètres › Utilisateurs & Sociétés › Utilisateurs et la personne](../../assets/screenshots/zugriffsrechte-setzen/01-rolle.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255248263?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Définir les droits d'accès" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Les modifications s'appliquent dès le prochain chargement de page de la personne.
- Pour atrion, choisissez dans le domaine **atrion** **atrion User** (travaille avec les mandats, les parties, les contacts et les baux, archive des contacts et des parties, corrige des saisies erronées et exporte des listes) ou **atrion Administrator** (peut en plus activer, résilier et archiver des mandats, supprimer des saisies erronées, tenir à jour les gérances et les données de base, confirmer les comptes bancaires des mandats, saisir à la main l'indice des prix à la consommation et le taux d'intérêt de référence, saisir les prix de l'IA et clôturer ses mois et utiliser les apps **Autorisations**, **API** et **MCP**). Un atrion User ne voit que les mandats des gérances pour lesquelles il travaille ; vous le définissez sous [Autorisations](berechtigungen/index.md).
- L'audit a ses propres droits : **Audit : Lecture** (vue d'ensemble, journaux, rapports) et **Audit : Administration** (en plus paramètres, règles, contrôle d'intégrité et export). Ils ne font pas partie d'**atrion Administrator** ; le compte de l'administration a **Audit : Administration** dès le départ.
- D'autres domaines de droits apparaissent dès que d'autres apps sont installées.
