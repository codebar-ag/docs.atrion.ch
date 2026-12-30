---
modul: atrion_receivables
version: 20.0.1.0.0
quelle: 9f334892
description: "L'app Créances d'atrion : reprendre, extourner et consulter les soldes d'ouverture des locataires et propriétaires par mandat."
---

# App Créances

Ce que les locataires et les propriétaires doivent, ou ont payé en trop, au démarrage dans atrion.

## Objectif

Un mandat qui passe à atrion apporte des montants ouverts de la comptabilité précédente. L'app les reprend dans une écriture par mandat : une ligne par compte, avec le contact, l'immeuble et, s'il n'y en a qu'un, le bail ou la propriété par étages.

atrion ne facture pas encore les loyers. Les soldes restent donc tels que vous les avez repris, jusqu'à ce que quelqu'un comptabilise dessus.

## Installation

L'app fait partie de chaque installation d'atrion, vous ne l'installez pas séparément : la commande `odoo atrion_setup` la met en place, aussi sur une instance qui existe déjà. Elle s'appuie sur l'app [Baux](../mietvertraege/atrion_contracts.md) et sur la comptabilité d'Odoo Enterprise.

## Fonctions

| Fonction | Où |
|---|---|
| [Soldes d'ouverture](eroeffnungssaldi.md) | **Comptabilité › Transactions › Soldes d’ouverture** |
| [Exercice du mandat](../mandate/mandat-anlegen.md#remarques) | Champ **L’exercice se termine en** du mandat |

Les programmes connectés et les assistants IA travaillent avec les mêmes soldes, règles et droits par l'[API atrion](../../../api/index.md) et [MCP](../../../mcp/index.md).

## Paramètres

Aucun.

## Droits

Les personnes ayant le droit **Comptable** dans la comptabilité saisissent et extournent les soldes d'ouverture, pour les mandats qu'elles voient.
