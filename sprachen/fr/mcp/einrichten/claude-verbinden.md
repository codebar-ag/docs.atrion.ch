---
description: "Ajouter atrion comme connecteur dans Claude : saisir l'adresse MCP, se connecter avec son propre identifiant atrion et choisir la durée de l'accès."
---

# Connecter Claude à atrion

Ajouter atrion comme connecteur dans Claude pour que Claude puisse travailler avec vos mandats, parties et contacts.

## Qui peut le faire

Toute personne connectée. Claude peut ensuite faire exactement ce que vous pouvez faire dans atrion.

## Étapes

1. Copiez l'adresse MCP de votre instance atrion, voir [Paramètres MCP](mcp-einstellungen.md). Elle se termine par `/atrion/mcp`.

2. Dans Claude, ouvrez **Paramètres › Connecteurs** et choisissez **Ajouter un connecteur personnalisé**. Saisissez un nom, par exemple atrion, collez l'adresse MCP et cliquez sur **Ajouter**, puis sur **Connecter**.

3. Claude ouvre atrion. Connectez-vous si ce n'est pas encore fait. atrion demande si Claude peut y accéder. Choisissez la durée de l'accès et cliquez sur **Autoriser**.

    ![atrion demande si Claude peut y accéder](../../assets/screenshots/claude-verbinden/01-zustimmung.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255249000?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Connecter Claude à atrion" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Claude s'enregistre lui-même lors de la première connexion. Un administrateur n'a rien à préparer, sauf si l'enregistrement des apps est limité ou désactivé, voir [Paramètres MCP](mcp-einstellungen.md). C'est pourquoi atrion affiche une app enregistrée elle-même comme « non vérifiée par votre administrateur ». Ne l'autorisez que si vous avez lancé la connexion vous-même et connaissez l'adresse de redirection.
- Dans une organisation Claude, un administrateur ajoute généralement le connecteur pour tout le monde. Chaque personne se connecte ensuite avec son propre identifiant atrion.
- Vous pouvez mettre fin vous-même à la connexion sous **Mon profil › Applications connectées**, un administrateur sous [Applications connectées](verbundene-apps.md).
- ChatGPT, Copilot Studio et d'autres assistants avec MCP se connectent de la même façon via l'adresse MCP.
- Dans ChatGPT, saisissez l'adresse sous **Paramètres › Apps et connecteurs › Créer**, avec l'authentification OAuth. Dans Copilot Studio, choisissez **Tools › Add a tool › Model Context Protocol**, avec OAuth 2.0 et la découverte dynamique.
