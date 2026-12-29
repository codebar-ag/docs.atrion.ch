---
description: "Trouver les documents manquants dans atrion : ce qui manque ou arrive à échéance, et le demander par e-mail."
---

# Documents manquants

atrion montre quels documents manquent, sont échus ou arrivent bientôt à échéance. Vous les demandez en quelques clics.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**, pour les mandats qu’elles voient. **atrion Administrator** décide quels documents sont requis.

## Étapes

1. Ouvrez **Gérance › Parc immobilier › Documents manquants**. La liste montre par mandat, immeuble et objet ce qui manque ou arrive à échéance. La **Vue d’ensemble** compte aussi les documents ouverts de chaque mandat.

    ![Liste des documents manquants](../../../assets/screenshots/fehlende-dokumente/01-liste.png)

2. Dans l’enregistrement lui-même, ils figurent tout en haut de l’onglet **Documents**. Cliquez sur **Demander**.

    ![Documents manquants dans l’onglet](../../../assets/screenshots/fehlende-dokumente/02-reiter.png)

3. Choisissez le contact sous **Demander à**, vérifiez le délai sous **Délai de** et cliquez sur **Demander**. Le contact reçoit un e-mail avec un lien et y dépose le document. atrion le classe au bon endroit.

    ![Demander un document](../../../assets/screenshots/fehlende-dokumente/03-anfordern.png)

4. Vous décidez quels documents sont requis sous **Données de base › Parc immobilier › Documents requis**. Le **Préavis (jours)** fixe combien de temps avant l’échéance atrion avertit.

    ![Documents requis](../../../assets/screenshots/fehlende-dokumente/04-benoetigte-dokumente.png)

## Remarques

- La liste s'ouvre avec le filtre **Mandats choisis** et montre les mandats choisis dans le sélecteur de sociétés en haut à droite ; sans choix, tous.
- Au début, chaque immeuble a besoin d’une police d’assurance et d’un extrait du registre foncier.
- Une fois le délai passé, atrion rappelle le contact une fois.
- La page derrière le lien nomme la gérance qui fait la demande et le document souhaité. Le contact peut envoyer plusieurs fichiers par le même lien, par exemple chaque page séparément. atrion les classe tous dans l'enregistrement pour lequel vous avez fait la demande ; seules les personnes qui voient le mandat les voient. Le contact ne peut pas choisir un autre enregistrement.

    ![Page derrière le lien de l'e-mail](../../../assets/screenshots/fehlende-dokumente/05-hochladen.png)

    ![Confirmation après l'envoi](../../../assets/screenshots/fehlende-dokumente/06-hochgeladen.png)

- Quand un document arrive à échéance, une personne des équipes du mandat ou de sa gérance reçoit une tâche : d'abord le gestionnaire, puis la personne responsable, puis les autres membres.
- Par l’interface : `document_missing` et `document_request`.
