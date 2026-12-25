---
modul: partner_company_manual
version: 20.0.1.0.1
quelle: a41c528
description: "Entreprise ou personne : tenir chaque contact dans atrion comme entreprise ou comme personne, y compris une association ou une entreprise sans numéro de TVA."
---

# Entreprise ou personne

Chaque contact peut être tenu comme entreprise ou comme personne, même sans numéro de TVA.

## Objectif

Odoo ne fait d'un contact une entreprise que s'il a un numéro de TVA. Dans la gérance immobilière, il existe pourtant beaucoup d'entreprises sans numéro : associations, fondations, communautés de propriétaires par étages ou petites entreprises sous le seuil fiscal. Avec cette app, vous choisissez vous-même si un contact est une entreprise ou une personne.

## Installation

Installée automatiquement avec [atrion](../atrion.md). Les contacts existants conservent leur réglage lors de l'installation.

## Fonctions

| Fonction | Où |
|---|---|
| [Entreprise ou personne](firma-oder-person.md) | Contact dans **Gérance › Contacts › Contacts** (interrupteur **Entreprise**) ou dans une autre app (Personne/Entreprise) |

Si un contact reçoit un numéro de TVA, il devient automatiquement une entreprise, comme auparavant. Le type peut aussi être défini lors d'un import et via l'interface pour programmes.

## Paramètres

Aucun.

## Droits

Toute personne qui peut modifier des contacts.
