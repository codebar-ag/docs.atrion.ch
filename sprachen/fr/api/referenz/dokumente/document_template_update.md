---
description: "atrion API document_template_update (PATCH /document_templates/{id}): Modifie des champs du modèle de document."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_update

`PATCH /api/atrion/v1/document_templates/{id}`

Modifie des champs du modèle de document. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_template_update` |
| Droit | atrion User |
| Type | écriture |
| Opération | `document_template.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `body_de` | string |  | Texte allemand en HTML. Champ : <span class="o_atrion_placeholder" data-oe-expression="KEY"></span> ; paragraphe affiché seulement si KEY a une valeur ou s'applique : <div class="o_atrion_section" data-oe-expression="KEY">…</div>. Clés : document_template.placeholders. |
| `body_en` | string |  | Texte anglais en HTML ; s'il est vide, le texte allemand est utilisé. |
| `body_fr` | string |  | Texte français en HTML ; s'il est vide, le texte allemand est utilisé. |
| `body_it` | string |  | Texte italien en HTML ; s'il est vide, le texte allemand est utilisé. |
| `document_type` | Valeur : id ou code (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) |  | Type des documents créés à partir de lui. |
| `enclosures` | Liste de Valeur : id ou code |  | Annexes qui suivent le texte : ids de document_enclosure. Le texte les mentionne avec le champ document.enclosures. |
| `layout` | string: `letter`, `contract`, `list` |  | Mise en page : letter (lettre), contract (contrat) ou list (liste). |
| `lease_types` | Liste de Valeur : id ou code (`residential`, `commercial`, `parking`, `ancillary`, `agricultural`) |  | Pour un modèle de bail : les types de bail pour lesquels il est proposé, par id ou code ; vide : tous. |
| `model` | string: `atrion.mandate`, `atrion.property`, `atrion.unit`, `atrion.lease`, `atrion.party` |  | Type d'enregistrement qui le remplit ; fixe après la validation. |
| `name` | string |  | Nom du modèle. |
| `subject_de` | string |  | Titre en allemand ; sans lui, le nom. |
| `subject_en` | string |  | Titre en anglais ; sans lui, le nom. |
| `subject_fr` | string |  | Titre en français ; sans lui, le nom. |
| `subject_it` | string |  | Titre en italien ; sans lui, le nom. |
