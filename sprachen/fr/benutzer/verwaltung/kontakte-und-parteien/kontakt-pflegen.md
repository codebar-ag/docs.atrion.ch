---
description: "Tenir un contact à jour dans atrion : modifier téléphone, e-mail et site web, ajouter d'autres numéros, saisir des adresses avec validité."
---

# Tenir un contact à jour

Compléter les données d'un contact existant, par exemple un nouveau numéro de mobile ou une adresse de correspondance.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**.

## Étapes

1. Ouvrez le contact sous **Gérance › Contacts › Contacts**. Vous modifiez nom, adresse, langue, canal de notification et les coordonnées principales **E-mail**, **Téléphone** et **Site web** directement dans le formulaire. Un **Site web** vide se trouve derrière **Autres données**.

    ![Ouvrez le contact sous Gérance › Contacts › Contacts](../../../assets/screenshots/kontakt-pflegen/01-formular.png)

2. Les autres numéros et adresses, par exemple un deuxième numéro mobile ou un fax, se saisissent dans l'onglet **Adresses et communication** sous **Autres moyens de communication** : cliquez sur **Ajouter une ligne**, choisissez le **Type** (par exemple Mobile) et saisissez le numéro ou l'adresse e-mail. Enregistrez avec **Enregistrer**.

    ![Ajoutez une ligne sous Autres moyens de communication](../../../assets/screenshots/kontakt-pflegen/02-kommunikation.png)

3. En haut du même onglet, vous saisissez d'autres adresses, par exemple pour la correspondance ou les factures, chacune avec **Valable dès** et **Valable jusqu'au**.

    ![Saisissez d'autres adresses dans le même onglet](../../../assets/screenshots/kontakt-pflegen/03-adressen.png)

## Remarques

- **E-mail**, **Téléphone** et **Site web** en haut du formulaire sont les coordonnées principales du contact. Les autres apps voient les mêmes valeurs, par exemple **Contacts** ou la fenêtre d'envoi d'un e-mail. atrion met le numéro de téléphone au format international, l'affiche par groupes (+41 44 000 01 01) et écrit l'adresse e-mail en minuscules, comme pour les autres entrées.
- Passez un numéro qui n'est plus valable en inactif au lieu de le supprimer. Il reste en gris dans la liste.
- Chaque modification apparaît dans le chatter à droite et dans l'audit.
- Un contact dont vous n'avez plus besoin, vous l'archivez. Ce n'est possible que lorsqu'il n'est plus titulaire d'un mandat non archivé et plus membre d'une partie active. Sinon atrion montre toutes les raisons d'un coup au clic sur **Archiver**.
- Ce que les contrôles de l'app [Qualité des données](../../datenqualitaet/index.md) trouvent sur un contact, par exemple un numéro de téléphone au mauvais format ou un doublon possible, vous le voyez là sous **Constats**.

## Fusionner des contacts

Si quelqu'un a été saisi deux fois, un **atrion Administrator** fait un seul contact de deux ou trois.

1. Ouvrez **Gérance › Contacts › Contacts**, sélectionnez les contacts avec les cases à gauche et cliquez en haut sur **Fusionner**.
2. Sous **Contact conservé**, choisissez le bon et cliquez sur **Fusionner**. Les autres sont supprimés.

    ![Fusionner deux contacts](../../../assets/screenshots/kontakt-pflegen/04-zusammenfuehren.png)

- Les affiliations, adresses, comptes bancaires, mandats, l'historique et la clé d'import passent au contact conservé. Le téléphone, l'e-mail et le site web des autres sont conservés comme entrées sous **Autres moyens de communication**.
- Un compte bancaire qui vient d'un contact supprimé n'est plus confirmé ensuite. Comparez l'IBAN et [confirmez-le à nouveau](../../datenqualitaet/index.md#confirmer-les-comptes-bancaires-des-mandats). Ce qui est marqué comme contesté le reste.
- Dans l'onglet **Historique**, la section repliée **Fusionnés** indique le numéro et le nom des anciens contacts ainsi que le jour. L'icône à droite dans l'en-tête de la liste affiche la source, la référence et la clé d'import. Le chatter nomme lui aussi les anciens contacts par numéro et nom. Un atrion Administrator y voit aussi l'**Ancien ID de base de données**, sous lequel l'audit et les appels d'un fournisseur d'IA les désignent encore ; par l'interface, il s'appelle `former_id`. Des renseignements et un effacement trouvent ainsi aussi ce qui figure sous l'ancien contact.
- Les personnes qui ont un compte utilisateur et votre propre entreprise figurent déjà dans atrion. Si un atrion Administrator crée un tel contact par l'interface, import compris, atrion reprend le contact existant au lieu d'en créer un second : une personne avec le même nom et la même adresse e-mail, votre propre entreprise avec le même nom et le même IDE. Sinon, un second contact est créé. Les deux figurent alors dans la liste, et vous les fusionnez.
- Un contact avec un compte utilisateur ne peut être fusionné qu'avec un contact qui a la même adresse e-mail, car c'est là qu'est envoyé un nouveau mot de passe. Avec une autre adresse, il faut le droit de gérer les comptes utilisateur.
- atrion refuse s'il ne peut pas s'agir du même contact, par exemple une personne et une entreprise. Il ne fusionne pas non plus un contact anonymisé, ni deux contacts liés entre eux : une relation l'un avec l'autre, membres de la même partie en même temps, ou l'un est la caution de l'autre. atrion indique le motif.

![L'ancien contact dans l'onglet Historique](../../../assets/screenshots/kontakt-pflegen/05-zusammengefuehrt.png)
