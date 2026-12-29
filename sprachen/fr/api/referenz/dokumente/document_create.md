---
description: "atrion API document_create (POST /documents): Crée un document."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_create

`POST /api/atrion/v1/documents`

Crée un document. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `document.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `content` | string |  | Le fichier en base64. Lors d'une modification, il devient la nouvelle version ; les précédentes sont conservées. |
| `date` | date |  | Date du document ; par défaut aujourd'hui. |
| `links` | Liste de object | oui | Enregistrements d'un mandat auxquels appartient le document ; le premier est le principal. |
| `media_type` | string |  | Type de média du fichier, p. ex. application/pdf ; utilisé seulement si le fichier lui-même n'indique pas ce qu'il est. |
| `name` | string | oui | Nom du fichier avec son extension, p. ex. Hausordnung.pdf. |
| `sender` | Valeur : id ou code |  | Partie qui a envoyé le document : son id. |
| `type` | Valeur : id ou code (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) | oui | Type de document : id ou code de atrion.document.type, p. ex. house_rules. |
| `valid_until` | date |  | Dernier jour de validité du document. |
