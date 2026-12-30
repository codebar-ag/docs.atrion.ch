---
description: "Voir les coûts de l'IA dans atrion : la vue de l'année, le prix du fournisseur et la majoration, et le justificatif de chaque mois."
---

# Voir les coûts de l'IA

atrion montre ce que coûte l'IA : le prix du fournisseur, la majoration et le total, pour l'année, un mois ou chaque appel.

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator** voient les coûts, les prix et les justificatifs mensuels, saisissent les prix, calculent les coûts manquants et clôturent les mois. Les droits d'administration dans Odoo ne suffisent pas à eux seuls.

## Étapes

1. Ouvrez **IA › Vue d'ensemble**. En haut figurent les coûts de l'année, avec le prix du fournisseur et la majoration en dessous. Cliquez sur un mois du graphique pour voir ses jours. Avec la recherche, vous filtrez par **Période**, **Utilisation** ou **Personne** et regroupez par utilisation, modèle, personne, fournisseur ou source. Un clic sur une ligne ouvre les appels correspondants.

    ![La vue d'ensemble des coûts de l'IA d'une année](../../../assets/screenshots/ki-kosten/01-uebersicht.png)

2. Ouvrez **IA › Prix** et choisissez un modèle. À gauche figure le **Prix du fournisseur par million de jetons** dans sa devise, à droite ce qui est facturé avec **Cours en CHF** et **Majoration (%)**. Vous saisissez un nouveau prix avec **Nouveau** : fournisseur, modèle exactement comme dans la **Consommation de jetons**, **Valable dès**, devise, cours, majoration et prix. Pour un modèle qui lit des documents, c'est le prix pour **1000 pages** qui compte.

    ![Un prix avec cours et majoration](../../../assets/screenshots/ki-kosten/02-preis.png)

3. Ouvrez **IA › Justificatifs mensuels** et choisissez un mois. Le justificatif montre par utilisation et modèle les appels, le prix du fournisseur, la majoration et le montant. **PDF** ou **Excel** le télécharge ; le fichier Excel contient aussi chaque appel. Vous clôturez un mois passé dans la liste avec **Clôturer le mois**.

    ![Le justificatif d'un mois](../../../assets/screenshots/ki-kosten/03-monatsbeleg.png)

## Remarques

- Les coûts d'un appel sont fixés dès qu'il est fait, avec le prix, le cours et la majoration de son jour. Un nouveau prix ne vaut qu'à partir de son propre jour.
- Un prix qui a déjà servi à un calcul est verrouillé. Pour un autre prix, cours ou taux de majoration, saisissez-en un nouveau avec son propre **Valable dès** ; le plus rapide est **Dupliquer**.
- Après l'installation, la liste des prix est vide. Si le prix d'un modèle manque, la vue d'ensemble l'indique et ses appels ne sont pas dans les coûts. Saisissez le prix avec un **Valable dès** qui convient et cliquez sur **Calculer les coûts manquants**.
- atrion propose pour les nouveaux prix la majoration définie sous **Gérance › Paramètres**. Chaque prix peut avoir la sienne.
- Si les appels d'une ligne ont des majorations différentes, elle en montre la moyenne.
- Un mois clôturé ne change plus. Il ne peut être clôturé que si chaque appel a un prix. Un appel journalisé seulement après compte dans le prochain mois ouvert.
- Les montants sont hors TVA. atrion calcule avec les prix que vous saisissez ; il ne les compare pas à la facture du fournisseur.
