---
description: "Connecter votre propre programme à atrion via MCP sans identifiant : générer un secret client et obtenir un jeton via OAuth 2.0."
---

# Connecter votre propre programme via MCP

Donner à votre propre programme ou agent un accès via MCP, sans qu'une personne se connecte. Le programme se connecte avec OAuth 2.0 (client credentials).

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator**.

## Étapes

1. Ouvrez **API › Clients API** et ouvrez le client qui doit obtenir l'accès, ou créez-en un nouveau, voir [Créer un client API](../../api/einrichten/api-client-anlegen.md). Sous **Portées OAuth**, choisissez **MCP** ou **REST et MCP**.

    ![Ouvrez API › Clients API](../../assets/screenshots/mcp-schluessel/01-liste.png)

2. Cliquez sur **Générer le secret client**. Copiez tout de suite l'**ID client** et le **Secret client** et transmettez-les de manière sûre : atrion n'affiche le secret que cette seule fois.

    ![Cliquez sur Générer le secret client](../../assets/screenshots/mcp-schluessel/02-schluessel.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255248958?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Générer une clé MCP" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Avec l'ID client et le secret client, le programme obtient un jeton sous `/atrion/oauth/token` (`grant_type=client_credentials`, `scope=mcp`) et l'envoie à chaque appel comme `Authorization: Bearer <jeton>` à l'[adresse MCP](mcp-einstellungen.md). Quand le jeton expire, il en obtient un nouveau, voir [Principes](../../api/grundlagen.md).
- Le jeton peut faire ce que le client peut faire : les mêmes mandats et, avec **Lecture seule**, uniquement les outils de lecture.
- Vous n'avez pas besoin de client API pour Claude ou ChatGPT. Ces assistants se connectent avec l'identifiant de la personne, voir [Connecter Claude à atrion](claude-verbinden.md).
