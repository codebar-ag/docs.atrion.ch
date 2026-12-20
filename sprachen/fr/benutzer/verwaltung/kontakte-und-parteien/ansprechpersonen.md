---
description: "Personnes de contact d'une entreprise dans atrion : qui travaille pour elle, avec profession, téléphone et e-mail dans l'onglet Personnes de contact."
---

# Personnes de contact d'une entreprise

Pour une entreprise, vous indiquez qui travaille pour elle et qui appeler, par exemple la gérante de la caisse de pension.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**.

## Étapes

1. Ouvrez l'entreprise sous **Gérance › Contacts › Contacts** et choisissez l'onglet **Personnes de contact**. Il n'apparaît que pour les entreprises et montre chaque personne avec profession, téléphone et e-mail.

    ![Onglet Personnes de contact d'une entreprise](../../../assets/screenshots/ansprechpersonen/01-reiter.png)

2. Cliquez sur **Ajouter une personne de contact**. atrion ouvre un nouveau contact qui appartient déjà à l'entreprise et reprend sa langue. Saisissez prénom et nom, puis dans l'onglet **Personne** sous **Profession** ce que la personne fait dans l'entreprise, par exemple Comptabilité. Enregistrez avec **Enregistrer**.

    ![Nouvelle personne de contact avec profession](../../../assets/screenshots/ansprechpersonen/02-neue-person.png)

3. De retour dans l'entreprise, la personne figure dans l'onglet **Personnes de contact**, sa profession dans la colonne **Profession**. Un clic sur le nom l'ouvre.

    ![La personne de contact dans la liste de l'entreprise](../../../assets/screenshots/ansprechpersonen/03-liste.png)

## Remarques

- Une personne de contact est un contact à part entière, avec adresse, téléphone, e-mail et historique. Vous y tenez téléphone et e-mail comme pour tout contact (voir [Tenir un contact à jour](kontakt-pflegen.md)).
- Une personne de contact archivée reste en gris dans la liste, pour que vous voyiez qui était responsable auparavant.
- Les actionnaires et propriétaires d'une entreprise ne sont pas saisis ici. À qui appartient un immeuble figure dans l'onglet **Rapports de propriété** de l'immeuble (voir [Parc immobilier](../bestand/index.md)).
- Par l'interface, vous créez une personne de contact avec `contact_create` et l'entreprise sous `company`.
