---
modul: l10n_ch_company
version: 20.0.1.18.0
quelle: 7b7a11a
description: "Données d'entreprise suisses : IDE avec chiffre de contrôle, numéro du registre du commerce et formes juridiques officielles."
---

# Données d'entreprise suisses

Les données d'entreprise d'un contact telles que le registre du commerce et le registre IDE les connaissent.

## Objectif

Propriétaires, artisans et assurances sont souvent des entreprises. Cette app donne à chaque contact le numéro d'identification des entreprises (IDE), le numéro du registre du commerce et la forme juridique de la liste officielle de l'Office fédéral de la statistique. Elle ne contient rien dont seul atrion a besoin et peut être utilisée dans toute instance Odoo suisse.

## Installation

Installée automatiquement avec [atrion](../atrion.md).

## Fonctions

| Fonction | Où |
|---|---|
| [Saisir les données d'entreprise](kontakt-anlegen.md) | Contact dans **Gérance › Contacts › Contacts**, onglet **Entreprise** ; dans les autres apps à côté de la fonction |
| [Consulter les données d'entreprise](kontakt-ansehen.md) | Contact, onglet **Entreprise** |
| [Consulter les formes juridiques](../../stammdaten/stammdaten-ansehen.md) | **Administration › Données de base › Contacts › Formes juridiques** |

Ce que l'app apporte :

- **IDE** au format CHE-123.456.789. atrion vérifie le chiffre de contrôle et accepte aussi le numéro sans points ni trait d'union. Si un contact a un numéro TVA suisse (CHE-123.456.789 TVA) et pas encore d'IDE, atrion le reprend. L'IDE est enregistré là où Odoo en a aussi besoin pour la facture électronique.
- **Numéro du registre du commerce**, par exemple CH-020.3.012.345-6.
- **Forme juridique** de la liste officielle de 38 formes juridiques avec leur code à quatre chiffres, par exemple la société anonyme (0106). Pour chacune, on voit si elle est inscrite au registre du commerce.

Dans la recherche des contacts, tu trouves une entreprise par son IDE et regroupes par forme juridique.

## Paramètres

Aucun. La liste des formes juridiques est livrée avec l'app et ne peut pas être modifiée.

## Droits

Toutes les personnes autorisées à modifier les contacts.
