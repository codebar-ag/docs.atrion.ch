---
description: "Créer un client OAuth dans atrion pour que des apps comme Claude ou ChatGPT puissent se connecter avec l'identifiant atrion d'une personne."
---

# Créer un client OAuth

Permettre aux personnes de connecter une app avec leur propre identifiant atrion, par exemple Claude ou ChatGPT.

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator**.

## Étapes

1. Ouvrez **MCP › Clients OAuth**. La liste montre toutes les apps qui peuvent se connecter. Cliquez sur **Nouveau**.

    ![Ouvrez MCP › Clients OAuth](../../assets/screenshots/oauth-client-anlegen/01-liste.png)

2. Saisissez le **Nom** de l'app, par exemple Claude, choisissez un **Modèle** ou saisissez les **URI de redirection** de l'app, et choisissez les **Portées**. Avec **Avec secret**, l'app reçoit aussi un secret, qu'atrion affiche une seule fois.

    ![Saisissez le nom de l'app, choisissez un modèle ou saisissez les URI de redirection](../../assets/screenshots/oauth-client-anlegen/02-formular.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255248766?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Créer un client OAuth" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Beaucoup d'assistants d'IA s'enregistrent eux-mêmes lors de la première connexion. Ils apparaissent alors ici avec l'origine **Automatique**.
- Qui se connecte confirme la connexion avec son propre identifiant et travaille ensuite avec ses propres droits.
- Vous voyez quelles personnes sont connectées sous [Applications connectées](verbundene-apps.md).
- Vous créez le secret avec **Générer un secret**. Le premier vient sans confirmation ; un nouveau remplace l'ancien immédiatement, c'est pourquoi atrion demande d'abord confirmation. Un client archivé n'en reçoit pas : restaurez-le d'abord.
