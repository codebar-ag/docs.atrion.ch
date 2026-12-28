---
description: "atrion API lease_terminate (POST /leases/{id}/terminate): Résilie un bail actif avec les baux liés indiqués, tous ou aucun : le locataire et l'occupation de …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_terminate

`POST /api/atrion/v1/leases/{id}/terminate`

Résilie un bail actif avec les baux liés indiqués, tous ou aucun : le locataire et l'occupation de l'objet prennent fin à date_end. Un bail en brouillon dont date_end est dans le passé est activé et résilié en une étape : il n'occupe l'objet que de date_start à date_end et peut donc être saisi même si l'objet est reloué depuis ; ce que lease.activate exige est aussi requis. L'auteur de la résiliation, le jour de réception, la formule officielle et le consentement ne peuvent être inconnus ou omis que si date_end est dans le passé, avec une justification. Pour les baux liés qui continuent seuls, voir termination_hint dans la réponse. Annuler avec lease.withdraw_termination.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_terminate` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease.terminate` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_end` | date | oui | Dernier jour du bail. |
| `date_received` | date |  | Jour de la réception ; en cas d'accord mutuel, le jour de l'accord. |
| `date_received_partner` | date |  | Logement de famille résilié par le bailleur : jour de réception par le conjoint ou partenaire (art. 266n CO). |
| `date_sent` | date |  | Jour de l'envoi ; le délai de congé court dès ce jour tant que date_received est ouvert. |
| `justification` | string |  | Pourquoi le bail prend fin un autre jour qu'un terme ordinaire, ou pourquoi des détails d'une résiliation passée sont inconnus ; obligatoire dans ce cas. |
| `kind` | string: `ordinary`, `extraordinary`, `early_return` |  | Type de résiliation. |
| `linked_leases` | Liste de uuid |  | Baux liés qui prennent fin le même jour ; aucun sans indication. lease.termination_proposal les indique. |
| `official_form` | string: `yes`, `no`, `unknown` |  | Si le bailleur a utilisé la formule officielle du canton (habitations, locaux commerciaux et ce qui y est lié). no est refusé, la résiliation serait nulle. |
| `partner_consent` | string: `yes`, `no`, `unknown` |  | Logement de famille résilié par le locataire : si le conjoint ou partenaire consent. no est refusé. |
| `reason` | Valeur : id ou code (`relocation`, `dwelling_too_small`, `dwelling_too_large`, `rent_too_high`, `home_purchase`, `separation`, `care_home`, `death`, `defects`, `business_closed`, `own_use`, `renovation`, `sale`, `payment_default`, `breach_of_duty`, `important_reason`, `bankruptcy`, `other`, `unknown`) | oui | Motif : id ou code de atrion.master.lease.termination.reason. |
| `terminated_by` | string: `tenant`, `landlord`, `mutual`, `unknown` | oui | Qui résilie. unknown seulement si le bail a déjà pris fin. |
