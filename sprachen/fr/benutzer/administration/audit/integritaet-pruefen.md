---
description: "Contrôler l'intégrité de l'audit d'atrion : consulter les ancrages quotidiens et lancer un contrôle de la chaîne de hachage et des horodatages."
---

# Contrôler l'intégrité

Prouver que le journal d'audit n'a pas été modifié depuis son enregistrement.

## Qui peut le faire

Les personnes ayant le droit **Audit : Lecture**. Les personnes ayant **Audit : Administration** peuvent lancer un contrôle. Le compte d'administration a les deux droits dès le départ.

## Étapes

1. Ouvrez **Audit › Intégrité › Ancrage quotidien**. Pour chaque jour, il existe un ancrage avec le nombre d'entrées, le service d'horodatage et le statut : **Confirmé** avec un horodatage, **Ouvert** tant qu'il manque, **Erreur** s'il manque encore 24 heures après la fin du jour. atrion réessaie alors une fois par jour. Sans service d'horodatage, l'ancrage reste **Ouvert**. Le premier ancrage est créé la nuit suivant l'installation.

    ![Ouvrez Audit › Intégrité › Ancrage quotidien](../../../assets/screenshots/integritaet-pruefen/01-tagesanker.png)

2. Ouvrez **Intégrité › Contrôler l'intégrité**, choisissez la période et les tables et cliquez sur **Lancer le contrôle**. Le contrôle s'exécute en arrière-plan. Vous trouvez le résultat sous **Intégrité › Contrôles** : **OK** ou **Écart**, avec les détails dans l'onglet **Constats**. **Imprimer le rapport de contrôle** crée le rapport en PDF.

    ![Ouvrez Intégrité › Contrôler l'intégrité et cliquez sur Lancer le contrôle](../../../assets/screenshots/integritaet-pruefen/02-dialog.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255249094?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Contrôler l'intégrité" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- atrion contrôle aussi l'intégrité automatiquement : chaque semaine les derniers jours et une partie des plus anciens, chaque mois tout le mois précédent. Chaque jour est ainsi contrôlé au moins deux fois par an.
- Chaque entrée est chaînée à la précédente, et chaque ancrage quotidien à l'ancrage qui le précède. Si une entrée est modifiée, retirée ou insérée après coup, le contrôle signale un **Écart**, et le journal contient un événement critique.
- Il y a un horodatage indépendant si un service d'horodatage est saisi sous [Configurer l'audit](audit-einstellungen.md) et si votre partenaire d'hébergement a déposé son certificat sur le serveur. Seul compte un horodatage de ce service, établi au plus tard 24 heures après la fin du jour.
- Les constats **Entrées journalisées en retard** et **Requête manquante** sont des informations. Ils ne comptent pas comme écarts.
- Un contrôle au statut **Interrompu** ne prouve rien. Relancez-le.
- Comme preuve envers des tiers, votre partenaire d'hébergement peut aussi contrôler le journal sans Odoo, avec le programme `verify_external.py` de l'audit.
