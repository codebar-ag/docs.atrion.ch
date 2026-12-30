---
description: "Saisir et modifier le loyer théorique d’un objet dans atrion et comparer les loyers d’un immeuble, aussi pour plusieurs objets à la fois."
---

# Loyer théorique

Le loyer théorique indique ce qu’un objet doit coûter par mois : loyer net et frais accessoires, dès un jour donné. Il vaut que l’objet soit loué ou non.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**. Seul un **atrion Administrator** supprime une saisie erronée.

## Étapes

1. Ouvrez l’objet sous **Gérance › Parc immobilier › Objets** et choisissez l’onglet **Loyer**. Vous voyez le loyer théorique d’aujourd’hui avec ses composantes et, dessous, tous les loyers antérieurs et futurs.

    ![Onglet Loyer d’un objet](../../../assets/screenshots/soll-mietzins/01-reiter.png)

2. Cliquez sur **Nouveau loyer théorique**, indiquez **Valable dès** et saisissez les montants par mois. Les montants d’aujourd’hui sont déjà repris. Avec **Enregistrer**, l’ancien loyer théorique se termine la veille.

    ![Nouveau loyer théorique](../../../assets/screenshots/soll-mietzins/02-neuer-soll-mietzins.png)

3. **Gérance › Parc immobilier › Loyers théoriques** montre tous les objets avec surface, loyer net, frais accessoires, loyer brut et loyer net par m² et par an. Pour un seul immeuble, utilisez le bouton **Loyers théoriques** dans l’immeuble. Le filtre **Sans loyer théorique** montre ce qui manque encore.

    ![Liste des loyers](../../../assets/screenshots/soll-mietzins/03-mietzinse.png)

4. Pour plusieurs objets, sélectionnez les lignes et cliquez sur **Saisir les loyers théoriques**. Vous remplissez une ligne par objet ; **Valable dès** vaut pour toutes. Toutes les lignes sont enregistrées ou aucune ; celles que vous ne modifiez pas restent telles quelles.

    ![Saisir les loyers théoriques de plusieurs objets](../../../assets/screenshots/soll-mietzins/04-mehrere-erfassen.png)

## Remarques

- Un jour donné, un seul loyer théorique au plus est valable. Les précédents sont conservés.
- Quand l'immeuble ou l'objet se termine, atrion archive les loyers théoriques qui ne vaudraient qu'après.
- Vous modifiez un montant ou une date erronés dans l'onglet **Loyer** avec l'icône **Corriger** (crayon) de la ligne et indiquez le motif. L'icône à côté, **Terminer**, fixe le dernier jour. Le nom apparaît quand vous pointez l'icône avec la souris. Un rabais est un montant positif, il est déduit.
- Sans surface, le prix par m² reste vide.
- Dans l'onglet **Loyer**, vous affichez les **Frais accessoires** avec l'icône à droite dans l'en-tête de la liste.
- Vous saisissez jusqu’à 500 objets à la fois. Pour Excel, sélectionnez les lignes puis **Actions › Exporter**, voir [Exporter](../../im-alltag/daten-austauschen/exportieren.md).
- Par l’interface : `target_rent_create`, `target_rent_create_many`, `target_rent_end` et `target_rent_correct`.
