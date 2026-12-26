---
description: "Dans l'app Qualité des données, définir quels contrôles tournent et à quelle fréquence, et lancer un ou plusieurs contrôles tout de suite."
---

# Régler les contrôles

Définir quels contrôles atrion exécute en arrière-plan et à quelle fréquence, et lancer des contrôles tout de suite.

## Qui peut le faire

Les personnes avec le rôle **atrion Administrator**. Les **atrion User** voient les contrôles mais ne les modifient pas.

## Étapes

1. Ouvrez **Qualité des données › Configuration › Contrôles**. Le tableau montre chaque contrôle avec catégorie, source, intervalle, dernière exécution et nombre de constats actifs. L'interrupteur **Actif** active ou désactive un contrôle directement dans le tableau.

    ![Ouvrez Qualité des données › Configuration › Contrôles](../../assets/screenshots/pruefungen-einstellen/01-liste.png)

2. Pour lancer des contrôles tout de suite, sélectionnez-les avec les cases à gauche et cliquez en haut sur **Contrôler maintenant**. Ils tournent en arrière-plan, même ceux qui sont désactivés ; leurs constats apparaissent dès qu'ils sont terminés.

    ![Sélectionnez des contrôles et cliquez sur Contrôler maintenant](../../assets/screenshots/pruefungen-einstellen/02-auswahl.png)

3. Cliquez sur un contrôle. Vous y choisissez l'**Intervalle** (quotidien, hebdomadaire ou mensuel) et, pour les contrôles auprès d'un service comme ZEFIX ou le RegBL, les **Enregistrements par exécution**. **Contrôler maintenant** lance ce seul contrôle tout de suite et attend qu'il soit terminé, **Constats actifs** ouvre ses constats.

    ![Un contrôle avec intervalle et Contrôler maintenant](../../assets/screenshots/pruefungen-einstellen/03-pruefung.png)

## Remarques

- Toutes les heures, atrion regarde quels contrôles sont dus et les exécute. La prochaine exécution d'un contrôle figure sous **Prochaine exécution**.
- Les contrôles auprès d'un service ne contrôlent par exécution que le nombre d'enregistrements indiqué sous **Enregistrements par exécution**, et continuent à l'exécution suivante.
- Si une exécution a échoué, par exemple parce qu'un service n'était pas joignable, l'erreur figure sur le contrôle. Le filtre **Avec erreur** montre tous ces contrôles.
- Mieux vaut lancer depuis la liste les contrôles auprès d'un service lent : ils y tournent en arrière-plan et vous pouvez continuer à travailler.
- **Adresses postales** a besoin du répertoire des rues de la Poste. Tant qu'il n'est pas chargé, ce contrôle ne contrôle rien et affiche une erreur au lieu de signaler chaque adresse comme inconnue ; voir [Localités et communes](../stammdaten/l10n_ch_locality.md#parametres).
- Les contrôles auprès de ZEFIX ont besoin de l'accès à ZEFIX dans les paramètres et sont désactivés au départ. Ce que trouve chaque contrôle figure sous [Qualité des données](index.md).
