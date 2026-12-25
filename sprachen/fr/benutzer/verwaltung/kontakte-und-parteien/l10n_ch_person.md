---
modul: l10n_ch_person
version: 20.0.1.18.0
quelle: 7b7a11a
description: "Données personnelles suisses : nom, sexe, naissance, lieu d'origine, état civil et autorisation de séjour avec codes officiels, et formule d'appel."
---

# Données personnelles suisses

Les données personnelles d'un contact telles que les autorités et registres suisses les connaissent, avec formule d'appel et formule de politesse en quatre langues.

## Objectif

Une gérance a besoin de plus qu'un nom de la part des locataires, propriétaires et héritiers : date de naissance, nationalité, lieu d'origine, état civil ou autorisation de séjour avec son échéance. Cette app ajoute ces données à chaque contact, avec les listes officielles des normes suisses eCH-0011 et eCH-0006. Elle ne contient rien dont seul atrion a besoin et peut être utilisée dans toute instance Odoo suisse.

## Installation

Installée automatiquement avec [atrion](../atrion.md).

## Fonctions

| Fonction | Où |
|---|---|
| [Saisir les données personnelles](kontakt-anlegen.md) | Contact dans **Gérance › Contacts › Contacts**, onglet **Personne** ; dans les autres apps aussi onglet **Personne** |
| [Consulter les données personnelles](kontakt-ansehen.md) | Contact, onglet **Personne** |
| [Consulter les listes](../../stammdaten/stammdaten-ansehen.md) | **Administration › Données de base › Contacts** : sexes, états civils, autorisations de séjour |

Ce que l'app apporte :

- **Nom :** prénom, nom, nom usuel, titre académique et complément de nom. Le nom du contact est formé du prénom et du nom.
- **Sexe** selon eCH-0011 : masculin, féminin, indéterminé.
- **Dates de naissance et de décès**, **nationalité**, **lieu d'origine** et **canton d'origine**. Qui a plusieurs lieux d'origine les saisit séparés par des virgules ; le canton d'origine se rapporte au premier.
- **État civil** selon eCH-0011, par exemple célibataire, marié, partenariat enregistré ou partenariat dissous.
- **Autorisation de séjour** selon eCH-0006 (B, C, Ci, F, G, L, N, S et autres) avec sa date d'échéance et l'indication si elle a été délivrée selon l'accord avec l'UE/AELE. Les autorisations échues peuvent être filtrées dans la recherche.
- **Formule d'appel et formule de politesse** en allemand, français, italien et anglais, selon la langue du contact, par exemple « Madame Muster ».

atrion vérifie que la date de naissance n'est pas dans le futur, que la date de décès ne la précède pas et que le canton d'origine est un canton suisse.

## Paramètres

Aucun. Les listes sont livrées avec l'app et ne peuvent pas être modifiées.

## Droits

Les dates de naissance et de décès, la nationalité, le lieu d'origine, l'état civil, l'employeur et l'autorisation de séjour sont des données personnelles sensibles. Seules les personnes du groupe **Données personnelles** les voient. Dans atrion, toutes les personnes avec le rôle **atrion User** ou **atrion Administrator** l'ont. En dehors d'atrion, l'administration attribue le groupe individuellement ; le droit de créer des contacts ne le comprend pas.
