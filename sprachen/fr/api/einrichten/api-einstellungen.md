---
description: "Les paramètres de l'API dans atrion : trouver la description OpenAPI, fixer la validité des jetons de client et ouvrir les limites de requêtes."
---

# Paramètres de l'API

Trouver la description de l'interface REST et décider combien de temps les jetons des programmes sont valables.

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator** et un accès aux paramètres.

## Étapes

1. Ouvrez **API › Configuration › Paramètres**. Sous **API REST**, vous trouvez le lien vers la description **OpenAPI**, fixez sous **Jeton client credentials** combien de temps le jeton d'un programme est valable et ouvrez les **Limites de requêtes**. Enregistrez.

    ![Ouvrez API › Configuration › Paramètres](../../assets/screenshots/api-einstellungen/01-einstellungen.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255248890?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Paramètres de l'API" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Tout ce qui est technique sur l'interface se trouve sous [Principes](../grundlagen.md).
- Les paramètres pour les assistants d'IA, comme l'adresse MCP, se trouvent sous [Paramètres MCP](../../mcp/einrichten/mcp-einstellungen.md).
- L'audit journalise chaque modification de ces paramètres.
