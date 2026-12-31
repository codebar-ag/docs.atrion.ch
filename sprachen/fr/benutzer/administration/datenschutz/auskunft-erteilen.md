---
description: "Répondre à une demande de renseignements dans atrion : saisir la demande, vérifier l'identité et créer les renseignements en PDF."
---

# Fournir les renseignements

Une personne veut savoir quelles données vous avez à son sujet. Vous avez 30 jours pour répondre.

<figure class="atrion-abbildung" markdown="0">
--8<-- "auskunft-ablauf.svg"
</figure>

## Qui peut le faire

Les personnes ayant le droit **atrion Protection des données : export**.

## Étapes

1. Ouvrez **Gérance › Contacts › Protection des données** et saisissez la demande avec la personne et la date sous **Reçue le**. atrion fixe **À traiter jusqu'au** et le rappelle à la personne responsable par une activité.

    ![Demande d'une personne](../../../assets/screenshots/auskunft-erteilen/01-begehren.png)

2. Cliquez sur **Vérifier l'identité** et indiquez comment vous avez reconnu la personne, par exemple avec une pièce d'identité.

    ![Vérifier l'identité de la personne](../../../assets/screenshots/auskunft-erteilen/02-identitaet.png)

3. Cliquez sur **Créer les renseignements**, choisissez la langue, puis **Créer et classer**. Vous pouvez télécharger le PDF tout de suite ; il se trouve aussi dans les documents de la personne.

    ![Créer et classer les renseignements](../../../assets/screenshots/auskunft-erteilen/03-auskunft.png)

4. Remettez les renseignements, cliquez sur **Clôturer** et choisissez comment ils sont parvenus à la personne.

    ![Clôturer la demande](../../../assets/screenshots/auskunft-erteilen/04-abschliessen.png)

## Remarques

- Les renseignements indiquent les données personnelles, adresses, coordonnées bancaires, affiliations, utilisations, l'origine, les destinataires, la conservation et les modifications des données.
- Un bail qui n'a jamais commencé y figure avec la mention « n'a pas eu lieu ». Si vous avez [fusionné](../../verwaltung/kontakte-und-parteien/kontakt-pflegen.md#fusionner-des-contacts) des contacts, les renseignements contiennent aussi les modifications, les anciens noms et les appels d'IA des contacts supprimés.
- Pour chaque destinataire, les renseignements nomment l'État et, hors de Suisse, la garantie. Vous saisissez les deux sur le client API et le fournisseur d'IA : **Traitement des données en** et **Garantie à l'étranger**. Si un destinataire ne s'engage que pour une zone, choisissez **Zone au lieu d’un État**. Pour OpenAI, Mistral et Anthropic, atrion propose le lieu. S'il manque quelque chose, atrion affiche **État ou garantie manquants**.
- Les autres membres d'une communauté n'y figurent qu'avec leur nom et leur rôle.
- Sans demande, vous créez les renseignements directement sur le contact : dans le menu **⋮** à côté du nom, avec **Créer les renseignements**.
- Si vous ne donnez pas de renseignements, choisissez **Refuser** et indiquez le motif.
- Une demande traitée est archivée, jamais supprimée.
