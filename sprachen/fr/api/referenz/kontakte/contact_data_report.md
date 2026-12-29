---
description: "atrion API contact_data_report (POST /contacts/{id}/data_report): Crée les renseignements complets sur une personne selon l'art."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_data_report

`POST /api/atrion/v1/contacts/{id}/data_report`

Crée les renseignements complets sur une personne selon l'art. 25 de la loi sur la protection des données : responsables, toutes les données personnelles, finalités, origine, destinataires, conservation et modifications. Le PDF est classé auprès de la personne et consigné. Seulement pour les personnes ayant le droit d'exporter.

| Propriété | Valeur |
|---|---|
| Outil MCP | `contact_data_report` |
| Droit | atrion_privacy.group_person_export |
| Type | écriture |
| Opération | `contact.data_report` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `format` | string: `pdf`, `json` |  | pdf : la lettre et les renseignements en PDF, classés auprès de la personne. json : seulement les données, rien n'est classé. |
| `language` | string: `de_CH`, `fr_CH`, `it_IT`, `en_GB` |  | Langue des renseignements ; par défaut celle du contact. |
| `request` | uuid |  | La demande à laquelle il répond, avec une identité vérifiée ; le PDF classé y est lié. |
