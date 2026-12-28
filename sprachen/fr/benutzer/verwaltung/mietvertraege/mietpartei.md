---
description: "Locataire dans atrion : couple, colocation ou entreprise en une seule partie, responsabilité solidaire, cautionnement et changement."
---

# Locataire et cautionnement

Chaque jour, un bail a exactement un locataire : une personne, une entreprise ou une communauté comme un couple ou une colocation.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**, pour les mandats qu'elles voient.

## Étapes

1. Ouvrez le bail et l'onglet **Locataire**. Vous voyez les membres, tous les locataires jusqu'ici et où vont les lettres et les factures.

    ![Onglet Locataire avec les membres](../../../assets/screenshots/mietpartei/01-reiter.png)

2. Si une autre partie reprend le bail, par exemple une personne après une séparation, cliquez sur **Changer de locataire**. Choisissez le nouveau locataire, la date et le motif. Le précédent se termine la veille.

    ![Changer de locataire](../../../assets/screenshots/mietpartei/02-wechsel.png)

3. Cliquez sur **Ajouter un cautionnement** et choisissez qui se porte caution, ainsi que le montant et la validité.

    ![Ajouter un cautionnement](../../../assets/screenshots/mietpartei/03-buergschaft.png)

## Remarques

- Si quelqu'un entre dans une colocation ou la quitte, modifiez les membres de la [partie](../kontakte-und-parteien/parteien.md) avec la date. Le bail reste le même.
- Les membres d'une communauté répondent solidairement. S'il en est convenu autrement, décochez **Responsabilité solidaire** dans le brouillon.
- Qui répond en tant que locataire ne peut pas aussi se porter caution.
- **Terminer** met fin à un cautionnement à une date avec le motif, par exemple parce que le bailleur le libère ; il reste dans l'historique. Vous corrigez le montant, les dates ou le motif avec **Corriger** et une note.
- Si le locataire du bail principal change, les baux liés suivent. Si vous en retirez un de la liste, il garde son locataire et n'est plus lié.
- Les lettres et les factures vont à l'adresse du locataire. Sous **Lettres à** et **Factures à**, vous choisissez à la place l'objet ou un contact.
- Par l'interface : `lease_change_tenant`, `lease_guarantee_create` et `lease_guarantee_end`.
