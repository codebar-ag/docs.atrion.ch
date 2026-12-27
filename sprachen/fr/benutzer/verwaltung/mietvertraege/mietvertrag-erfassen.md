---
description: "Saisir un bail dans atrion : objet, locataire et conditions, lier la place de parc et activer les deux."
---

# Saisir un bail

Vous choisissez l'objet, le locataire et le début du bail ; atrion propose le type de bail, le délai et les termes de résiliation.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**, pour les mandats qu'elles voient.

## Étapes

1. Ouvrez **Gérance › Baux › Baux** et cliquez sur **Nouveau**. Choisissez l'**Objet**, le **Locataire** et le **Début du bail**. Pour une durée déterminée, indiquez **Durée déterminée jusqu'au**. Enregistrez avec **Enregistrer** : le bail a maintenant un numéro et reste un brouillon.

    ![Bail en brouillon](../../../assets/screenshots/mietvertrag-erfassen/01-entwurf.png)

2. Dans l'onglet **Conditions**, vérifiez le délai de résiliation, les termes de résiliation et la durée minimale. Cochez **Logement de la famille** si c'est le cas.

    ![Conditions d'un bail](../../../assets/screenshots/mietvertrag-erfassen/02-konditionen.png)

3. Si une place de parc ou un local de bricolage en fait partie, saisissez un bail à part et choisissez le bail de l'appartement sous **Bail principal** dans l'onglet **Objet**.

    ![Bail d'une place de parc avec son bail principal](../../../assets/screenshots/mietvertrag-erfassen/03-verknuepft.png)

4. Ouvrez le bail de l'appartement et cliquez sur **Activer**. Les baux liés sont activés en même temps, tous ou aucun.

    ![Bail actif avec une place de parc liée](../../../assets/screenshots/mietvertrag-erfassen/04-aktiv.png)

## Remarques

- S'il manque quelque chose lors de l'activation, atrion affiche tout en une fois.
- À l'activation, la vacance de l'objet se termine la veille du début du bail. Si l'objet est déjà loué, atrion indique le bail existant.
- Le numéro se compose du numéro de l'objet et d'un numéro courant : **12/101-3** est le troisième bail de l'objet 12/101. Il n'est jamais réattribué.
- Dès **Actif**, l'objet, le type de bail et le début du bail sont verrouillés. Vous les modifiez avec **Modifier les données de base** en indiquant le motif.
- Lors de l'activation, le bail reprend la désignation, les locaux annexes et l'usage commun [de l'objet](../bestand/objekt-mietvertrag.md). Les modifications ultérieures de l'objet ne changent pas le bail, sauf si vous cliquez sur **Reprendre à nouveau de l'objet**.
- Le numéro de locataire de l'ancien système figure sous **Ancien numéro de locataire** ; la recherche trouve le bail grâce à lui.
- Un atrion Administrator retire un brouillon saisi par erreur avec **Supprimer la saisie erronée**.
- Par l'interface : `lease_create`, `lease_update` et `lease_activate`.
