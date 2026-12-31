---
description: "Dans l'app Qualité des données, examiner les constats des contrôles, reprendre une proposition ou écarter un constat."
---

# Traiter les constats

Voir ce que les contrôles ont trouvé et régler chaque constat : corriger l'enregistrement, reprendre la proposition ou écarter le constat.

## Qui peut le faire

Les personnes avec le rôle **atrion User**. Elles voient les constats des mandats qu'elles peuvent voir et les constats sans mandat, par exemple sur un contact.

## Étapes

1. Ouvrez **Qualité des données › Constats**. La liste montre les constats actifs, groupés par catégorie. Dépliez une catégorie.

    ![Ouvrez Qualité des données › Constats et dépliez une catégorie](../../assets/screenshots/befunde-bearbeiten/01-liste.png)

2. Cliquez sur un constat. Il montre le contrôle, le problème, l'enregistrement, la valeur actuelle et, s'il y en a une, la **Proposition**. **Ouvrir l'enregistrement** ouvre l'enregistrement pour le corriger. **Reprendre** met la proposition en place. Si le constat ne s'applique pas, cliquez sur **Écarter**.

    ![Un constat avec Ouvrir l'enregistrement, Reprendre et Écarter](../../assets/screenshots/befunde-bearbeiten/02-befund.png)

## Remarques

- La colonne **Prochaine étape** dit ce qu'il faut faire. **Peut être repris** : atrion a exactement une proposition sûre, **Reprendre** suffit. **Choix nécessaire** : plusieurs résultats sont possibles ; **Choisir** les montre avec leur concordance et vous prenez le bon. **Compléter à la main** : il n'y a pas de proposition, vous corrigez l'enregistrement vous-même. Vous pouvez filtrer et regrouper par cette colonne.
- Si une exécution ultérieure ne trouve plus le problème, le constat est **Réglé**. S'il revient, le constat redevient actif.
- Un constat écarté le reste tant que le contrôle trouve la même chose. Si les faits changent, il redevient actif ; une fois le problème corrigé, il est **Réglé**. **Réactiver** le rétablit.
- **Reprendre** n'existe que si le contrôle a une proposition, par exemple l'orthographe de la Poste, un IDE de ZEFIX ou un EGID du RegBL. atrion la reprend avec la même fonction que vous exécuteriez à la main et note la modification dans l'historique.
- Pour une rue inconnue, le constat nomme les plus proches du NPA ; si une rue du même nom se trouve sous un autre NPA de la même localité, elle vient en premier. Pour une entreprise radiée, il nomme celle qui l'a reprise, si ZEFIX en connaît une.
- Vous confirmez les comptes des mandats avec **Confirmer les comptes**, dans le constat ou en haut de la liste pour plusieurs constats cochés. Le filtre **Compte pas confirmé** les montre tous, voir [Confirmer les comptes bancaires des mandats](index.md#confirmer-les-comptes-bancaires-des-mandats).
- Pour traiter plusieurs constats à la fois, cochez-les dans la liste et cliquez en haut sur **Reprendre** ou **Écarter**. atrion indique combien il en a repris ou écartés ; les constats sans proposition restent ouverts.
- Dans un constat, **Reprendre** est mis en évidence s'il y a une proposition, sinon **Ouvrir l'enregistrement**.
- La liste s'ouvre avec le filtre **Mes mandats** : les constats des mandats dont s'occupe une de vos équipes, directement ou par la gérance, les constats des mandats sans équipe (leur gérance n'en a pas non plus) et les constats sans mandat. Retirez-le avec **×** pour tout voir.
- La liste s'ouvre aussi avec le filtre **Mandats choisis** : elle montre les constats des mandats choisis dans le sélecteur de sociétés en haut à droite et les constats sans mandat. Si seule la société de gérance ou toutes les entrées y sont choisies, la liste s'ouvre sans ce filtre et montre tous les constats. Sans lui, vous voyez les constats de tous les mandats que vous pouvez voir.
- Les filtres **Actif**, **Écarté** et **Réglé** et les catégories restreignent la liste. Sous **Regrouper par**, vous trouvez **Catégorie**, **Contrôle**, **Problème** et **Mandat**.
- Les identifiants RegBL manquants des bâtiments et des objets apparaissent ici comme constats du contrôle **Identifiants RegBL manquants**.
