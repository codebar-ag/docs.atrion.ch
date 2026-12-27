---
modul: atrion_contracts
version: 20.0.1.0.0
quelle: 091227d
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
| [Saisir un bail](mietvertrag-erfassen.md) | **Gérance › Baux › Baux** |
| [Locataire et cautionnement](mietpartei.md) | Onglet **Locataire** du bail |
| [Loyer](mietzins.md) | Onglet **Loyer** du bail, **Gérance › Baux › Loyers des baux** |
| [Base du loyer](mietzinsbasis.md) | Avec le loyer, **Gérance › Baux › Bases des loyers** |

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
| Corriger un changement de locataire | non | oui |
| Archiver les baux, supprimer une saisie erronée | non | oui |
