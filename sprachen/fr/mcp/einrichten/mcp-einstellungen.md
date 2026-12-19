---
description: "Les paramètres MCP dans atrion : copier l'adresse MCP pour Claude, ChatGPT ou Copilot Studio et décider de la durée des connexions."
---

# Paramètres MCP

Trouver l'adresse que vous saisissez comme connecteur dans Claude, ChatGPT ou Copilot Studio, et décider combien de temps dure une connexion.

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator** et un accès aux paramètres.

## Étapes

1. Ouvrez **MCP › Configuration › Paramètres**. L'**Adresse MCP** se trouve sous **Serveur MCP**. L'icône à côté la copie. Sous **OAuth**, vous fixez combien de temps dure un consentement (**Consentement**, au maximum **Consentement le plus long**) et combien de temps un jeton d'accès est valable. Enregistrez.

    ![Ouvrez MCP › Configuration › Paramètres](../../assets/screenshots/mcp-einstellungen/01-einstellungen.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255248922?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Paramètres MCP" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- L'adresse est toujours celle de votre instance avec `/atrion/mcp` à la fin, par exemple `https://kunde.atrion.ch/atrion/mcp`.
- Transmettez l'adresse à toutes les personnes qui veulent connecter un assistant d'IA, voir [Connecter Claude à atrion](claude-verbinden.md).
- Quand le consentement expire, la personne se reconnecte dans l'assistant.
- L'audit journalise chaque modification de ces paramètres.
