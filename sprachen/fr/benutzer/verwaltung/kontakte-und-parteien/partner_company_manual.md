---
modul: partner_company_manual
version: 20.0.1.0.1
quelle: f191fce9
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
| [Entreprise ou personne](firma-oder-person.md) | Contact dans **Contacts** (Personne/Entreprise) ou **Gérance › Contacts › Contacts** (interrupteur **Entreprise**) |

Un numéro de TVA ne transforme pas une personne en entreprise dans atrion : une personne privée peut aussi être assujettie à la TVA. Le formulaire sous **Gérance › Contacts › Contacts** affiche le numéro pour les personnes et les entreprises. Le type peut être défini lors d'un import et via l'interface pour programmes. S'il manque pour un nouveau contact avec un numéro de TVA, celui-ci devient une personne s'il a un prénom ou un nom de famille, sinon une entreprise.

## Paramètres

Aucun.

## Droits

Toute personne qui peut modifier des contacts.
