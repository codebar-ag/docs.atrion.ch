---
description: "Créer depuis atrion un extrait d'audit pour une personne, en PDF ou CSV, par exemple pour une demande d'accès."
---

# Extrait d'audit pour une personne

Sortir en PDF ou CSV tout ce qu'une personne a fait ou ce qui a été enregistré à son sujet, par exemple pour une demande d'accès.

## Qui peut le faire

Les personnes ayant le droit **Audit : Lecture**. Le compte d'administration l'a dès le départ.

## Étapes

1. Ouvrez **Audit › Rapports › Extrait d'audit personne**. Choisissez si vous évaluez une personne avec identifiant (**Utilisateur**) ou un contact (**Partenaire**), la période, les **Contenus** (modifications, événements, requêtes, consultations) et le **Format**. Saisissez un **Motif**, par exemple une demande d'accès selon l'art. 25 LPD, et cliquez sur **Créer**.

    ![Ouvrez Audit › Rapports › Extrait d'audit personne](../../../assets/screenshots/audit-auszug-person/01-dialog.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255249081?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Extrait d'audit pour une personne" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Chaque extrait créé est lui-même journalisé dans l'audit, avec son motif.
- Un PDF contient au maximum 10'000 entrées. S'il y en a davantage, atrion ne le crée pas et vous le dit : choisissez CSV ou une période plus courte. Le CSV n'a pas de limite.
- Sous **Rapports › Liste des ancrages**, vous trouvez les ancrages quotidiens comme preuve pour les réviseurs.
