---
description: "Dans l'app Qualité des données, définir quels contrôles tournent et à quelle fréquence, et lancer un contrôle tout de suite."
---

# Régler les contrôles

Définir quels contrôles atrion exécute en arrière-plan et à quelle fréquence, et lancer un contrôle tout de suite.

## Qui peut le faire

Les personnes avec le rôle **atrion Administrator**. Les **atrion User** voient les contrôles mais ne les modifient pas.

## Étapes

1. Ouvrez **Qualité des données › Paramètres › Contrôles**. Le tableau montre chaque contrôle avec catégorie, source, intervalle, dernière exécution et nombre de constats actifs. L'interrupteur **Actif** active ou désactive un contrôle directement dans le tableau.

    ![Ouvrez Qualité des données › Paramètres › Contrôles](../../assets/screenshots/pruefungen-einstellen/01-liste.png)

2. Cliquez sur un contrôle. Vous y choisissez l'**Intervalle** (quotidien, hebdomadaire ou mensuel) et, pour les contrôles auprès d'un service comme ZEFIX ou le RegBL, les **Enregistrements par exécution**. **Contrôler maintenant** lance le contrôle tout de suite, **Constats actifs** ouvre ses constats.

    ![Un contrôle avec intervalle et Contrôler maintenant](../../assets/screenshots/pruefungen-einstellen/02-pruefung.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1256546460?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Régler les contrôles" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Toutes les heures, atrion regarde quels contrôles sont dus et les exécute. La prochaine exécution d'un contrôle figure sous **Prochaine exécution**.
- Les contrôles auprès d'un service ne contrôlent par exécution que le nombre d'enregistrements indiqué sous **Enregistrements par exécution**, et continuent à l'exécution suivante.
- Si une exécution a échoué, par exemple parce qu'un service n'était pas joignable, l'erreur figure sur le contrôle. Le filtre **Avec erreur** montre tous ces contrôles.
- Les contrôles auprès de ZEFIX ont besoin de l'accès à ZEFIX dans les paramètres et sont désactivés au départ. Ce que trouve chaque contrôle figure sous [Qualité des données](index.md).
