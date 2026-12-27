---
description: "Numéros externes d'un objet dans atrion : relevé des compteurs, électricité, gaz, eau et fibre optique (OTO), avec fournisseur et validité."
---

# Numéros externes d'un objet

Sous **Numéros externes** dans l'onglet **Clés et numéros** d'un objet, vous tenez les numéros que d'autres donnent à l'objet, par exemple l'entreprise de relevé des compteurs, le fournisseur d'électricité ou la prise de fibre optique (OTO-ID).

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**.

## Étapes

1. Ouvrez l'objet sous **Gérance › Parc immobilier › Objets** et choisissez l'onglet **Clés et numéros**. Les **Numéros externes** figurent en bas.

    ![Numéros externes d'un objet](../../../assets/screenshots/externe-nummern/01-reiter.png)

2. Cliquez sur **Ajouter une ligne**. Sous **Fournisseur**, choisissez qui a attribué le numéro, puis le **Type** (relevé des compteurs, électricité, gaz, eau ou fibre optique (OTO)), saisissez le **Numéro** et la date **Dès**. Enregistrez avec **Enregistrer**.

    ![Un nouveau numéro externe](../../../assets/screenshots/externe-nummern/02-zeile.png)

## Remarques

- Un nouveau numéro du même type termine le précédent la veille, par exemple lors d'un changement d'entreprise de relevé. L'ancien numéro reste en gris dans la liste, l'historique est ainsi conservé.
- Le **Fournisseur** est une partie, par exemple l'entreprise de relevé en tant qu'entreprise dans les contacts.
- **Jusqu'au** ne peut pas précéder **Dès**. Tant que **Jusqu'au** est vide, le numéro est valable.
- Par l'interface : `unit_update` avec `external_numbers`. Les entrées avec `id` modifient un numéro, celles sans `id` s'ajoutent ; l'interface ne supprime aucun numéro.
