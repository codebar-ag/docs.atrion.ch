---
description: "La vue d'ensemble de l'audit dans atrion : modifications, personnes actives, connexions échouées, événements de sécurité et intégrité en un coup d'œil."
---

# Vue d'ensemble de l'audit

Voir en un coup d'œil combien de choses ont été modifiées dans atrion, qui était actif et si le journal est intact.

## Qui peut le faire

Les personnes ayant le droit **Audit : Lecture**. Le compte d'administration l'a dès le départ.

## Étapes

1. Ouvrez l'app **Audit**. La **Vue d'ensemble** montre les modifications du jour et sur 7 jours, les personnes actives, les connexions échouées, les événements de sécurité, l'état de l'**Intégrité**, la taille du journal, la file d'attente et, en dessous, les modifications par jour.

    ![Ouvrez l'app Audit](../../../assets/screenshots/audit-dashboard/01-dashboard.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255249025?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Tableau de bord de l'audit" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- **Intégrité : Avertissement** avec « Aucun contrôle pour l'instant » signale qu'aucun contrôle d'intégrité n'a encore été effectué. Après le premier contrôle, sa date y figure. Voir [Contrôler l'intégrité](integritaet-pruefen.md).
- **Taille de l'audit : Pas encore mesurée** s'affiche jusqu'à ce qu'atrion ait mesuré le journal pour la première fois. Il le fait chaque nuit.
- Le journal ne peut être ni modifié ni supprimé, pas même par l'administration.
- Un clic sur une tuile ouvre les entrées correspondantes, par exemple les modifications du jour.
