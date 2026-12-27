---
description: "Étape 1 de l'installation d'atrion : ouvrir le contrôle préalable et voir si Odoo, modules, base de données, PDF et langues sont prêts."
---

# Contrôle préalable

Vérifier si la base de données Odoo a tout ce dont atrion a besoin avant d'installer atrion.

## Prérequis

L'app **Contrôle préalable atrion** est installée (cherchez *Contrôle préalable atrion* sous **Apps**). Vous êtes connecté en tant qu'administration.

## Étapes

1. Ouvrez l'app **Contrôle préalable** (icône sombre) sur la page d'accueil.

    ![Ouvrez l'app Contrôle préalable (icône sombre) sur la page d'accueil](../assets/screenshots/vorpruefung/01-startseite.png)

2. Le rapport montre par domaine (Odoo, modules, Python, base de données, PDF, localisation et sécurité) combien de contrôles sont en ordre. Après une modification, cliquez sur **Contrôler à nouveau**.

    ![Le rapport montre par domaine combien de contrôles sont en ordre](../assets/screenshots/vorpruefung/02-bericht.png)

## Résultat

Si en haut figure « Cette instance est prête pour atrion. », tous les points sont verts et vous pouvez installer les modules manquants, puis atrion.

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255249221?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Contrôle préalable" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Un domaine jaune ou rouge montre, une fois ouvert, ce qui manque et qui s'en occupe. Certains points ne peuvent être réglés que par votre partenaire d'hébergement.
- Le contrôle préalable installe les modules manquants dans le bon ordre, l'audit en premier, afin que chaque installation suivante soit journalisée.
- atrion lui-même ne s'installe que lorsqu'aucun point n'est plus rouge.
- Si un domaine ne peut pas être contrôlé, par exemple parce qu'un droit manque, il affiche une erreur avec le motif. Le contrôle préalable poursuit quand même avec les autres domaines.
- Juste après l'installation, le contrôle préalable affiche un avertissement jusqu'au premier chargement des numéros postaux, des communes et du répertoire des banques. Cela se fait tout seul peu après ; plus d'informations sous [Localités et communes](../benutzer/stammdaten/l10n_ch_locality.md) et [Répertoire des banques](../benutzer/stammdaten/l10n_ch_bank_master.md).
