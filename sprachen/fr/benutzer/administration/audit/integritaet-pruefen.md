---
description: "Contrôler l'intégrité de l'audit d'atrion : consulter les ancrages quotidiens et lancer un contrôle de la chaîne de hachage et des horodatages."
---

# Contrôler l'intégrité

Prouver que le journal d'audit n'a pas été modifié depuis son enregistrement.

## Qui peut le faire

Les personnes ayant le droit **Audit : Lecture**. Les personnes ayant **Audit : Administration** peuvent lancer un contrôle. Le compte d'administration a les deux droits dès le départ.

## Étapes

1. Ouvrez **Administration › Surveillance › Audit › Intégrité › Ancrage quotidien**. Pour chaque jour, il existe un ancrage avec le nombre d'entrées, le service d'horodatage et le statut. Le premier ancrage est créé la nuit suivant l'installation.

    ![Ouvrez Administration › Surveillance › Audit › Intégrité › Ancrage quotidien](../../../assets/screenshots/integritaet-pruefen/01-tagesanker.png)

2. Ouvrez **Intégrité › Contrôler l'intégrité**, choisissez la période et les tables et cliquez sur **Lancer le contrôle**. Vous trouvez le résultat sous **Intégrité › Contrôles**, avec un rapport de contrôle en PDF.

    ![Ouvrez Intégrité › Contrôler l'intégrité et cliquez sur Lancer le contrôle](../../../assets/screenshots/integritaet-pruefen/02-dialog.png)

## Remarques

- atrion contrôle aussi l'intégrité automatiquement, chaque semaine et chaque mois.
- Chaque entrée est chaînée à la précédente, et chaque jour est ancré avec un horodatage indépendant. Une modification ultérieure ferait passer le contrôle au rouge.
