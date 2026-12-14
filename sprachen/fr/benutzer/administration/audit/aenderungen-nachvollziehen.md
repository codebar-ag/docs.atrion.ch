---
description: "Retracer les modifications dans atrion : voir dans le journal d'audit la personne, l'heure, l'enregistrement et l'ancienne et la nouvelle valeur."
---

# Retracer les modifications

Voir pour chaque modification qui a modifié quelle valeur, quand et comment.

## Qui peut le faire

Les personnes ayant le droit **Audit : Lecture**. Le compte d'administration l'a dès le départ.

## Étapes

1. Ouvrez **Audit › Journaux › Modifications**. Chaque ligne est une modification avec heure, personne, enregistrement et type.

    ![Ouvrez Audit › Journaux › Modifications](../../../assets/screenshots/aenderungen-nachvollziehen/01-liste.png)

2. Ouvrez une modification. L'onglet **Ancien/nouveau** montre l'ancienne et la nouvelle valeur de chaque champ. **Ouvrir l'enregistrement** mène à l'enregistrement modifié, **Ouvrir la requête** à la requête dans laquelle la modification a eu lieu.

    ![Ouvrez une modification](../../../assets/screenshots/aenderungen-nachvollziehen/02-eintrag.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255249050?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Retracer les modifications" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Sous **Journaux**, vous trouvez aussi les **Requêtes** (chaque appel), les **Événements** (connexions, événements de sécurité et métier), les **Accès en lecture sensibles** et le **Journal des tâches** des actions planifiées.
- Les accès en lecture sont journalisés sans valeurs de champ. L'audit n'enregistre jamais de secrets comme les mots de passe.
