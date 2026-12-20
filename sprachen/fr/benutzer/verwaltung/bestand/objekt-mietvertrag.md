---
description: "Ce que le bail d'un objet nomme dans atrion : désignation, annexes à usage exclusif, locaux à usage commun et une note."
---

# Objet pour le bail

Dans l'onglet **Bail** d'un objet, vous indiquez ce que le bail nomme en plus de l'objet lui-même : la cave, la buanderie, le local à vélos et tout ce qui en fait partie.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**.

## Étapes

1. Ouvrez l'objet sous **Gérance › Parc immobilier › Objets** et choisissez l'onglet **Bail**. Sous **Désignation dans le bail** figure le nom de l'objet dans le contrat ; sans saisie, c'est le nom de l'objet qui vaut.

    ![Onglet Bail d'un objet](../../../assets/screenshots/objekt-mietvertrag/01-reiter.png)

2. Sous **Annexes à usage exclusif**, cliquez sur **Ajouter une ligne** et choisissez le **Type**, par exemple cave ou galetas, puis le **Numéro** du local (par exemple K 05) et la **Surface (m²)**. Si le local est lui-même un objet de l'immeuble, choisissez-le sous **Objet du local**.

    ![Une cave comme annexe](../../../assets/screenshots/objekt-mietvertrag/02-nebenraum.png)

3. Sous **À usage commun**, cochez ce que les locataires partagent avec d'autres : buanderie, séchoir, local à vélos, jardin, local de bricolage ou toit-terrasse. Ce que le bail nomme encore, par exemple une place sur le parvis, va sous **Note pour le bail**. Enregistrez avec **Enregistrer**.

    ![Usage commun et note pour le bail](../../../assets/screenshots/objekt-mietvertrag/03-mitbenuetzung.png)

## Remarques

- Les types d'annexes et les locaux à usage commun sont des listes fixes dans les quatre langues, afin que le bail les nomme dans la langue des locataires.
- Une annexe qui est elle-même un objet doit appartenir au même immeuble ; un objet ne peut pas être sa propre annexe.
- Si les annexes et l'usage commun provenaient d'un import sous forme de texte libre, atrion les a repris une fois en lignes et en cases cochées. Ce qu'il n'a pas reconnu figure mot pour mot dans la **Note pour le bail**.
- Par l'interface : `unit_update` avec `lease_name`, `ancillary_rooms`, `shared_use` et `lease_note`.
