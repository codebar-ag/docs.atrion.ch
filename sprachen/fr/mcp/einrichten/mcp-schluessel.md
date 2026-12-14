---
description: "Générer une clé MCP dans atrion pour que votre propre programme ou un assistant d'IA puisse accéder à atrion via MCP sans identifiant."
---

# Générer une clé MCP

Donner à votre propre programme ou agent un accès via MCP sans qu'une personne se connecte.

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator**.

## Étapes

1. Ouvrez **API › Clients API** et ouvrez le client qui doit recevoir l'accès, ou créez-en un nouveau, voir [Créer un client API](../../api/einrichten/api-client-anlegen.md).

    ![Ouvrez API › Clients API](../../assets/screenshots/mcp-schluessel/01-liste.png)

2. Cliquez sur **Générer une clé MCP**. Copiez la clé tout de suite et transmettez-la de façon sûre : atrion ne l'affiche que cette seule fois.

    ![Cliquez sur Générer une clé MCP](../../assets/screenshots/mcp-schluessel/02-schluessel.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255248958?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Générer une clé MCP" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Le programme envoie la clé à chaque appel comme `Authorization: Bearer <clé>` à l'[adresse MCP](mcp-einstellungen.md).
- La clé peut ce que peut le client : les mêmes mandats et, avec **Lecture seule**, seulement les outils de lecture.
- Vous n'avez pas besoin de clé pour Claude ou ChatGPT. Ces assistants se connectent avec l'identifiant de la personne, voir [Connecter Claude à atrion](claude-verbinden.md).
