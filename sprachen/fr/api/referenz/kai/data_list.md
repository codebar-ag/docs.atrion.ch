---
description: "atrion API data_list (POST /op/data.list): Les valeurs d'une liste de choix d'atrion, p. ex. les types de bail, les motifs de vacance ou les clés de …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_list

`POST /api/atrion/v1/op/data.list`

Les valeurs d'une liste de choix d'atrion, p. ex. les types de bail, les motifs de vacance ou les clés de répartition, avec leurs codes et ce qui en découle. Pour «quels types existe-t-il ?» et pour le code d'un filtre.

| Propriété | Valeur |
|---|---|
| Outil MCP | `data_list` |
| Droit | atrion User |
| Type | lecture |
| Opération | `data.list` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `list` | string: `management_unit`, `master_industry`, `master_team_role`, `master_mandate_type`, `master_management_scope`, `master_termination_reason`, `master_party_type`, `master_community_type`, `master_membership_role`, `master_membership_end_reason`, `master_gender`, `master_marital_status`, `master_residence_permit`, `master_legal_form`, `master_notification_channel`, `master_communication_type`, `master_address_type`, `master_bank_usage`, `master_relation_type`, `master_relation_end_reason`, `master_property_type`, `master_ownership_form`, `master_unit_type`, `master_ancillary_room_type`, `master_shared_facility`, `master_fit_out_standard`, `master_equipment`, `master_external_number_kind`, `master_mortgage_type`, `master_allocation_key`, `master_rent_component`, `master_ancillary_cost`, `master_lease_type`, `master_lease_termination_reason`, `master_guarantee_end_reason`, `master_unit_usage`, `master_floor`, `master_vacancy_reason` | oui | Quelle liste. |
| `text` | string |  | Seulement les valeurs dont le nom contient ceci. |
