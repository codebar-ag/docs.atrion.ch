---
modul: l10n_ch_address
version: 20.0.1.33.0
quelle: f191fce9
description: "Adresses suisses : c/o, case postale, complément du numéro, bloc d'adresse selon les règles de La Poste, types d'adresse avec validité et déménagements."
---

# Adresses suisses

Des adresses telles que La Poste Suisse les demande, avec plusieurs adresses par contact et leur validité.

## Objectif

Les lettres d'une gérance vont aux adresses de correspondance, les factures aux adresses de facturation, les versements à d'autres adresses, et les locataires déménagent. Cette app donne à chaque contact le bloc d'adresse selon les règles de La Poste et d'autres adresses avec type et validité. Elle ne contient rien dont seul atrion a besoin et peut être utilisée dans toute instance Odoo suisse.

## Installation

Installée automatiquement avec [atrion](../atrion.md). À l'installation, chaque contact existant reçoit son bloc d'adresse.

## Fonctions

| Fonction | Où |
|---|---|
| [Saisir une adresse](kontakt-anlegen.md) | Contact dans **Gérance › Contacts › Contacts** ; dans **Contacts** onglet **Adresse suisse** |
| [Gérer d'autres adresses](kontakt-pflegen.md) | Contact, onglet **Adresses et communication** |
| [Consulter les types d'adresse](../../stammdaten/stammdaten-ansehen.md) | **Données de base › Contacts › Types d'adresse** |

Ce que l'app apporte :

- **Champs d'adresse :** complément du numéro (12a), c/o, case postale avec ou sans numéro.
- **Bloc d'adresse** selon les règles de La Poste : nom, complément de nom, c/o, rue, case postale sur l'avant-dernière ligne, NPA et localité, le pays pour les adresses à l'étranger. Le mot pour la case postale suit la langue du contact (Postfach, Case postale, Casella postale). Si le bloc a plus de six lignes, atrion affiche un avertissement. Avec **Bloc d'adresse saisi manuellement**, le bloc reste tel que vous le saisissez.
- **Types d'adresse :** correspondance, facture, livraison, versement et autre. Odoo trouve les adresses de facturation et de livraison comme d'habitude.
- **Validité :** chaque adresse a un valable dès et un valable jusqu'au. Les adresses de correspondance et de versement d'un contact ne se chevauchent jamais ; il peut avoir autant d'adresses de facturation, de livraison et autres que nécessaire. S'il n'y a pas d'adresse de facturation valable, l'adresse de correspondance s'applique, sinon l'adresse principale.
- **Déménagement :** la nouvelle adresse s'applique dès une date, l'ancienne est conservée comme adresse terminée.

## Paramètres

Aucun. Les types d'adresse sont livrés avec l'app et ne peuvent pas être modifiés.

## Droits

Toutes les personnes autorisées à modifier les contacts.
