---
description: "atrion API document_target_update (PATCH /document_targets/{id}): Modifie des champs du document requis."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_target_update

`PATCH /api/atrion/v1/document_targets/{id}`

Modifie des champs du document requis. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_target_update` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `document_target.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `kind` | string: `mandate`, `property`, `unit` |  | Type d'enregistrement qui doit avoir le document : mandat, immeuble ou objet. |
| `notice_days` | integer |  | Jours avant la fin de validité à partir desquels le document est considéré comme arrivant à échéance ; par défaut 60. |
| `type` | Valeur : id ou code (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) |  | Type de document : id ou code d'atrion.document.type, p. ex. insurance. |
