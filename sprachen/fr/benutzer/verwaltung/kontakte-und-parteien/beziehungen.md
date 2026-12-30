---
description: "Relations entre contacts dans atrion : curatelle, procuration, mariage et plus, avec type, base, étendue et destinataire du courrier."
---

# Relations entre contacts

Entre deux contacts, vous indiquez qui représente qui ou qui va ensemble, par exemple une curatelle de l'APEA, une procuration, une exécution testamentaire ou un mariage. Avec **Courrier à**, vous décidez si les lettres vont à la personne, à sa représentation ou aux deux.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator** voient et ajoutent des relations, les terminent et les corrigent.

## Étapes

1. Ouvrez le contact représenté sous **Gérance › Contacts › Contacts** et choisissez l'onglet **Relations**. Il montre chaque relation avec son type, l'autre personne, **Courrier à**, **Depuis**, **Jusqu'au** et **Base**.

    ![Onglet Relations d'un contact](../../../assets/screenshots/beziehungen/01-reiter.png)

2. Cliquez sur **Ajouter une relation**. Choisissez le **Type** et la **Représentation**, c'est-à-dire la personne qui représente le contact ou qui lui est liée, ainsi que la date **Depuis**. Sous **Base**, vous indiquez sur quoi repose la relation, par exemple « Décision APEA du 12.02.2027 ».

    ![Dialogue Ajouter une relation](../../../assets/screenshots/beziehungen/02-dialog.png)

3. atrion reprend **Courrier à** et **Étendue** du type ; vous pouvez les modifier pour cette relation. Confirmez avec **Ajouter**. La relation figure ensuite chez les deux contacts, chacun avec sa propre désignation, par exemple « Curatelle (APEA) » chez l'un et « Personne sous curatelle » chez l'autre.

    ![La nouvelle relation dans l'onglet Relations](../../../assets/screenshots/beziehungen/03-liste.png)

## Courrier à

| Choix | Ce que fait atrion |
|---|---|
| **Personne** | Les lettres vont au contact ; la relation ne change rien au courrier |
| **Représentation** | Les lettres vont à la représentation : sous le nom du contact figurent « c/o », le nom de la représentation et le type, puis son adresse |
| **les deux** | Le contact reçoit les lettres, la représentation une copie |

L'**Étendue** indique si la représentation reçoit le **courrier seulement** ou **représente juridiquement** le contact, comme pour une curatelle ou une procuration.

## Types

Les types sont fixes : curatelle (APEA), tutelle, représentation légale (parents), personne mandatée, exécution testamentaire, conjoint(e), partenariat enregistré et partenaire de vie. Chaque côté est désigné selon le genre de son contact, par exemple « Épouse » et « Époux ». En cas de curatelle ou de tutelle, le contact montre en haut, à côté de son nom, une marque, par exemple « sous curatelle ».

## Remarques

- Une relation n'est jamais supprimée. Lorsqu'elle prend fin, cliquez sur **Terminer** dans sa ligne, choisissez le dernier jour et un **Motif de fin**, par exemple « Levée par l'autorité » ou « Décès ». Elle reste en gris dans la liste.
- Vous corrigez une saisie erronée avec **Corriger** : type, depuis, jusqu'au et motif de fin, avec une note sous **Pourquoi corriger ?** pour l'historique.
- Si vous ouvrez le contact du représentant, le même onglet indique qui il représente et à quel titre.
- Deux relations du même type entre les mêmes contacts ne peuvent pas courir en même temps, et un contact ne peut pas être en relation avec lui-même.
- Par l'interface : `relation_create`, `relation_end` et `relation_correct`.
