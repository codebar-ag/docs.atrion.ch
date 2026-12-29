---
modul: atrion_contracts
version: 20.0.1.0.0
quelle: 2d5c7859
description: "L'app Baux d'atrion : un bail par objet avec son locataire, ses conditions, ses baux liés et ses cautionnements."
---

# App Baux

Les baux dès le brouillon, avec locataire, conditions, cautionnement et baux liés.

## Objectif

L'app tient chaque bail d'un mandat avec tout ce qui en fait partie. Aucun objet n'a deux baux en même temps, et l'historique reste traçable.

## Installation

L'app est fournie avec [atrion](../atrion.md), vous ne l'installez pas séparément.

## Fonctions

| Fonction | Où |
|---|---|
| [Saisir un bail](mietvertrag-erfassen.md) | **Gérance › Baux › Saisir un bail** |
| [Locataire et cautionnement](mietpartei.md) | Onglet **Locataire** du bail |
| [Loyer](mietzins.md) | Onglet **Loyer** du bail, **Gérance › Baux › Loyers des baux** |
| [Base du loyer](mietzinsbasis.md) | Avec le loyer, **Gérance › Baux › Bases des loyers** |
| [Garantie de loyer](kaution.md) | Onglet **Garantie de loyer** du bail, **Gérance › Baux › Garanties de loyer** |
| [Option TVA](mwst-option.md) | Onglet **Conditions** du bail, onglet **Finances** de l'immeuble |
| [Résilier un bail](mietvertrag-kuendigen.md) | Bouton **Résilier** du bail |
| [Remettre les baux à la prochaine gérance](../bestand/index.md#terminer-un-immeuble) | En terminant l'immeuble ou le mandat, filtre **Gestion remise** |
| [État locatif](mieterspiegel.md) | **Gérance › Baux › État locatif**, bouton sur le mandat et l'immeuble |
| [Imprimer un bail](mietvertrag-drucken.md) | Bouton **Imprimer le bail** du bail |

Le bouton **Baux** d'un mandat, d'un immeuble, d'un objet et d'un contact ouvre les baux correspondants.

Les programmes connectés et les assistants IA travaillent avec les mêmes baux et les mêmes droits par l'[API atrion](../../../api/index.md) et [MCP](../../../mcp/index.md).

## Paramètres

L'app n'a pas de paramètres propres. Les types de bail se trouvent sous **Données de base › Parc immobilier › Types de bail**. La liste est verrouillée, car atrion en déduit les délais.

## Droits

Qui voit un mandat voit ses baux.

| Tâche | atrion User | atrion Administrator |
|---|---|---|
| Consulter, saisir et activer les baux | oui | oui |
| Changer de locataire, tenir les cautionnements | oui | oui |
| Supprimer un brouillon saisi soi-même | oui | oui |
| Corriger un loyer, un changement de locataire ou un cautionnement, avec une note | oui | oui |
| Remettre des baux à la prochaine gérance | non | oui |
| Archiver les baux, supprimer une saisie erronée | non | oui |
