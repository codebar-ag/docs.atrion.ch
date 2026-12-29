---
modul: atrion_lease_forms
version: 20.0.1.0.0
quelle: 2d5c7859
description: "L'app Formules de loyer initial d'atrion : sait où la formule officielle est obligatoire, la remplit et la classe avec le bail."
---

# App Formules de loyer initial

Formules officielles des cantons pour le loyer initial selon l'art. 270 al. 2 CO.

## Objectif

Pour chaque bail, l'app vérifie si la formule officielle est obligatoire au lieu de l'objet. Elle remplit le PDF du canton, le classe et rappelle de le remettre.

## Installation

L'app fait partie de chaque installation d'atrion, vous ne l'installez pas séparément. Elle s'appuie sur les apps [Baux](atrion_contracts.md) et [Documents](../dokumente/atrion_documents.md).

## Fonctions

| Fonction | Où |
|---|---|
| [Formule de loyer initial](formular-anfangsmietzins.md) | Onglet **Conditions** du bail |

## Paramètres

Aucun. Les formules et l'obligation sont fournies avec atrion.

## Droits

Les personnes ayant le rôle **atrion User** ou **atrion Administrator** remplissent les formules, pour les mandats qu'elles voient.
