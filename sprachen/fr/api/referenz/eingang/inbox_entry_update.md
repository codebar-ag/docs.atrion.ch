---
description: "atrion API inbox_entry_update (PATCH /inbox_entries/{id}): Modifie des champs de l'entrée de l'application Entrée."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_update

`PATCH /api/atrion/v1/inbox_entries/{id}`

Modifie des champs de l'entrée de l'application Entrée. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `inbox_entry_update` |
| Droit | atrion_inbox.group_inbox |
| Type | écriture |
| Opération | `inbox_entry.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `building` | Valeur : id ou code |  | Bâtiment ; son immeuble et son mandat en découlent. |
| `date` | date |  | Date du document. |
| `document_type` | Valeur : id ou code (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) |  | Type de document : id ou code d'atrion.document.type, p. ex. termination. |
| `mandate` | Valeur : id ou code |  | Mandat. |
| `name` | string |  | Nom du fichier avec son extension. Lors d'une modification, null laisse atrion former à nouveau le nom. |
| `new_version_of` | Valeur : id ou code |  | Document dont ce fichier est une nouvelle version : il y est classé et n'a besoin de rien d'autre. |
| `party` | Valeur : id ou code |  | Partie à laquelle appartient le document, p. ex. le locataire. |
| `property` | Valeur : id ou code |  | Immeuble ; son mandat en découle. |
| `scope` | string: `mandate`, `property` |  | property ou mandate : le document concerne l'ensemble, bien que son type demande normalement un objet. |
| `sender` | Valeur : id ou code |  | Partie qui a envoyé le document. |
| `unit` | Valeur : id ou code |  | Objet ; son bâtiment, son immeuble et son mandat en découlent. |
| `valid_until` | date |  | Dernier jour de validité du document. |
