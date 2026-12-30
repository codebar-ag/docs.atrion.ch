---
description: "Saisir les soldes d'ouverture dans atrion : ce que locataires et propriétaires doivent ou ont payé en trop à la date de référence."
---

# Soldes d'ouverture

Vous reprenez les montants ouverts des locataires et des propriétaires d'un mandat depuis la comptabilité précédente.

!!! note "atrion ne facture pas encore les loyers"

    Les soldes restent tels que vous les avez repris, jusqu'à ce que quelqu'un comptabilise dessus. Un solde d'ouverture montre donc l'état à la date de référence, et non celui d'aujourd'hui.

## Qui peut le faire

Les personnes ayant le droit **Comptable** dans la comptabilité, pour les mandats qu'elles voient.

## Étapes

1. Ouvrez **Comptabilité › Transactions › Soldes d’ouverture**. La liste montre pour chaque mandat l'écriture avec sa date et, si elle est extournée, par quoi. Cliquez sur **Saisir les soldes d’ouverture**.

    ![Liste des soldes d'ouverture](../../../assets/screenshots/eroeffnungssaldi/01-liste.png)

2. Choisissez le mandat et la **Date de référence** : les soldes valent à la fin de ce jour. Saisissez une ligne par compte avec le contact, l'immeuble et le **Solde**. Si le solde concerne exactement un bail ou exactement une propriété par étages, choisissez-le aussi. **Compte précédent** contient le numéro de la comptabilité précédente.

    ![Saisir les soldes d'ouverture](../../../assets/screenshots/eroeffnungssaldi/02-erfassen.png)

3. Comparez le total sous la liste avec la comptabilité précédente et cliquez sur **Saisir les soldes d’ouverture**. atrion comptabilise toutes les lignes dans une seule écriture et l'ouvre.

    ![Écriture avec les soldes d'ouverture](../../../assets/screenshots/eroeffnungssaldi/03-buchung.png)

## Corriger des soldes erronés

Vous ne modifiez pas des soldes déjà comptabilisés. Vous les extournez et les saisissez à nouveau.

1. Ouvrez l'écriture, cliquez sur **Extourner les soldes d’ouverture** et indiquez le motif. Les deux écritures restent. Ce qui était déjà compensé avec les soldes est de nouveau ouvert.

    ![Extourner les soldes d'ouverture](../../../assets/screenshots/eroeffnungssaldi/04-stornieren.png)

2. Cliquez dans la liste sur **Saisir les soldes d’ouverture** et choisissez le mandat : les lignes précédentes réapparaissent. Corrigez ce qui était faux et saisissez-les.

## Remarques

- Un solde positif signifie que le contact doit le montant. Un solde négatif signifie qu'il a payé en trop. Zéro n'est pas possible.
- Tous les soldes figurent au compte **1100**, les avoirs aussi. La contre-écriture figure au compte des bénéfices non distribués.
- Chaque mandat a au plus une reprise valable. S'il y en a déjà une, atrion indique son écriture.
- L'immeuble appartient au mandat. Le contact est ou était locataire du bail choisi ou propriétaire de l'objet choisi.
- Si la comptabilité du mandat est déjà clôturée à la date de référence, atrion refuse. Une extourne ne précède jamais le jour de l'écriture.
- Si quelque chose ne va pas, atrion indique les erreurs ensemble et ne comptabilise rien.
- Par l'interface : `opening_balance_create`, sur demande avec un total de contrôle (`total`) et pour simple vérification (`dry_run`), et `opening_balance_reverse`.
