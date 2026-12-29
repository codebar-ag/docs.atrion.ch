---
description: "Tenir le loyer d'un bail dans atrion : loyer net, frais accessoires un par un, échéance et loyer échelonné, aujourd'hui et à l'avance."
---

# Loyer

atrion sait pour chaque jour quel loyer est valable et de quoi il se compose.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**, pour les mandats qu'elles voient.

## Étapes

1. Ouvrez le bail et l'onglet **Loyer**. Vous voyez tous les loyers passés, actuels et futurs avec le loyer net, le loyer brut et le statut.

    ![Onglet Loyer du bail](../../../assets/screenshots/mietzins/01-reiter.png)

2. Cliquez sur **Nouveau loyer**, vérifiez **Valable dès** (le premier du mois prochain est proposé) et saisissez les montants par mois. En dessous, nommez chaque poste des frais accessoires, par exemple chauffage, eau chaude ou conciergerie, en **Acompte** ou en **Forfait**. Le loyer précédent se termine la veille.

    ![Nouveau loyer avec frais accessoires](../../../assets/screenshots/mietzins/02-neuer-mietzins.png)

3. Vérifiez le loyer et cliquez sur la coche **Rendre définitif** dans la ligne.

    ![Loyer définitif](../../../assets/screenshots/mietzins/03-definitiv.png)

## Remarques

- Tous les loyers de vos mandats se trouvent sous **Gérance › Baux › Loyers des baux**, au besoin seulement les provisoires.
- Un loyer ne devient définitif que lorsque chaque poste des frais accessoires est nommé. Ce que le bail ne nomme pas ne peut pas être facturé séparément.
- Vous corrigez un loyer avec le crayon **Corriger** dans la ligne et une note qui dit pourquoi. La note est toujours obligatoire, aussi pour un loyer provisoire et via l'interface (`note`).
- L'icône à droite dans l'en-tête de la liste affiche la fin, les frais accessoires, l'échéance et l'écart avec le loyer théorique.
- Vous saisissez les loyers futurs à l'avance, par exemple pour un loyer échelonné. Il n'est valable que si le bail dure au moins trois ans et que le loyer augmente au plus une fois par an (art. 269c CO). atrion avertit si l'une de ces conditions manque.
- Saisir une augmentation dans atrion ne remplace pas la formule officielle.
- Si le loyer diffère du [loyer théorique](../bestand/soll-mietzins.md) de l'objet, atrion affiche l'écart.
- Par l'interface : `rent_create`, `rent_set_definitive` et `rent_correct`.
