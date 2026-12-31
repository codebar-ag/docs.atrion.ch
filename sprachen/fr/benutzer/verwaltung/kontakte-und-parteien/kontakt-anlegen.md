---
description: "Créer un contact dans atrion : saisir personne ou entreprise, nom, adresse, langue et canal de notification. Pas à pas avec images."
---

# Créer un contact

Saisir une personne ou une entreprise comme contact dans atrion, par exemple un propriétaire.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**.

## Étapes

1. Ouvrez **Gérance › Contacts › Contacts**. La liste montre chaque contact avec numéro, nom, NPA, localité, e-mail et téléphone. Cliquez sur **Nouveau**.

    ![Ouvrez Gérance › Contacts › Contacts](../../../assets/screenshots/kontakt-anlegen/01-liste.png)

2. Pour une personne, laissez l'interrupteur **Entreprise** désactivé et saisissez **Prénom** et **Nom** dans l'onglet **Personne** ; pour une entreprise, activez-le et saisissez le nom en haut. En dessous, vous saisissez **Adresse**, **Langue**, **Canal de notification** et d'autres données, et enregistrez avec **Enregistrer**.

    ![Pour une personne, laissez l'interrupteur Entreprise désactivé et saisissez prénom et nom](../../../assets/screenshots/kontakt-anlegen/02-formular.png)

## Remarques

- atrion compose la formule d'appel, par exemple « Chère Nina », à partir du genre, du titre et du nom.
- Vous saisissez **E-mail**, **Téléphone** et **Site web** directement dans le formulaire, les autres numéros et adresses (facture, correspondance) dans l'onglet **Adresses et communication**, les coordonnées bancaires dans l'onglet **Banque**. Vous pouvez [afficher](../../im-alltag/finden-und-ordnen/spalten-anpassen.md) les colonnes **Valable jusqu'au** et **Utilisation**.
- Les champs rarement utilisés se trouvent derrière **Autres données** : pour l'adresse le complément, c/o, la case postale, le canton et le pays, à côté le site web, les étiquettes et le terme de recherche. Dès qu'un champ est rempli, vous le voyez toujours, le canton et le pays dès que l'adresse est à l'étranger. Il en va de même pour le bail, l'immeuble, le bâtiment et l'objet.
- Si une case postale n'a pas de numéro, cochez **Case postale sans numéro** et laissez **Case postale** vide : le bloc d'adresse n'indique alors que « Case postale », dans la langue du contact. Si le champ contient un numéro, c'est lui qui compte. Une adresse avec case postale n'a pas besoin de rue.
- La date de naissance, la nationalité et d'autres données personnelles ne sont visibles que pour les personnes disposant du droit correspondant.
- atrion attribue le numéro de contact (par exemple K-10028) à l'enregistrement.
- Si le nom et la localité, la date de naissance ou l'IDE correspondent à un contact existant, le formulaire avertit et le nomme, en haut et à l'endroit même où vous saisissez le nom. S'il s'agit du même, ouvrez-le au lieu d'en créer un second. Si vous enregistrez malgré tout, l'audit le consigne.

    ![Avertissement : ce contact existe déjà](../../../assets/screenshots/kontakt-anlegen/03-doppelt.png)

- Un NPA en Suisse ou au Liechtenstein a 4 chiffres, dans les autres pays au plus 10 lettres et chiffres. La rue, le complément d'adresse, la localité et c/o ont chacun au plus 128 caractères. Si c'est plus long, atrion n'enregistre pas et nomme le champ. La même règle vaut pour les immeubles et les bâtiments, et par l'interface.
