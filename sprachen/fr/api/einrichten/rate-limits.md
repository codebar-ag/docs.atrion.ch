---
description: "Limites de requêtes dans atrion : limiter le nombre de requêtes via REST, MCP et OAuth par personne, client ou adresse."
---

# Limites de requêtes

Décider combien de requêtes un programme ou une personne peut envoyer à atrion dans un laps de temps donné.

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator**.

## Étapes

1. Ouvrez **API › Configuration › Limites de requêtes** (la même liste se trouve sous **MCP › Configuration › Limites de requêtes**). Chaque ligne est une limite : pour quelle interface, comptée par personne, client API ou adresse IP, pour la lecture ou l'écriture, combien de requêtes sont autorisées et dans quelle fenêtre de temps (en secondes). L'interrupteur **Actif** l'active ou la désactive.

    ![Ouvrez API › Configuration › Limites de requêtes](../../assets/screenshots/rate-limits/01-liste.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255248852?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Limites de requêtes" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Si une limite est dépassée, atrion refuse brièvement d'autres requêtes et indique au programme quand il peut continuer.
- Un lot (`/batch`) compte comme une seule requête.
- Si un programme comme l'importateur a besoin de plus de requêtes, créez des limites uniquement pour son utilisateur. Elles remplacent pour lui les limites générales.
