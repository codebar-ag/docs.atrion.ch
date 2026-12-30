---
modul: atrion_privacy
version: 20.0.1.0.1
quelle: f191fce9
description: "L'app Protection des données d'atrion : renseignements sur une personne, registre des demandes avec délai, listes d'adresses et d'anniversaires."
---

# App Protection des données

Renseignements aux personnes concernées selon l'art. 25 de la loi sur la protection des données, ainsi que listes d'adresses et d'anniversaires.

## Objectif

Toute personne peut savoir quelles données vous traitez à son sujet. L'app les réunit d'un clic, classe les renseignements et retient quand la demande est arrivée et jusqu'à quand vous répondez.

## Installation

L'app fait partie de chaque installation d'atrion, vous ne l'installez pas séparément. Elle s'appuie sur l'app [Documents](../../verwaltung/dokumente/atrion_documents.md) et sur l'[API](../../../api/index.md).

## Fonctions

| Fonction | Où |
|---|---|
| [Fournir les renseignements](auskunft-erteilen.md) | **Gérance › Contacts › Protection des données** |
| [Anonymiser un contact](kontakt-anonymisieren.md) | Demande du type Effacement |
| [Listes d'adresses et d'anniversaires](adress-und-geburtstagsliste.md) | **Gérance › Contacts › Liste d'adresses** et **Liste d'anniversaires** |

## Paramètres

Sous [**Gérance › Paramètres**](../../verwaltung/atrion_settings.md), vous saisissez le lien vers votre **Déclaration de protection des données**. Il figure dans tous les renseignements. Un mandat peut avoir son propre lien : il figure alors à côté du titulaire de ce mandat.

## Droits

Les renseignements contiennent tout ce qu'atrion sait d'une personne. Ils ont donc un droit à part, **atrion Protection des données : export**.

| Tâche | Droit |
|---|---|
| Saisir les demandes, créer et consulter les renseignements | **atrion Protection des données : export** |
| Consulter le registre des demandes | **atrion Administrator** |
| Supprimer une saisie erronée tant qu'aucun renseignement n'est créé | **atrion Administrator** |
| Créer la liste d'adresses | **atrion User** |
| Créer la liste d'anniversaires | Droit aux données personnelles protégées |
