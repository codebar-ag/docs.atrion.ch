---
description: "atrion API contact_update_from_zefix (POST /contacts/{id}/update_from_zefix): Met à jour une entreprise à partir de ZEFIX, l'index central des raisons de …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_update_from_zefix

`POST /api/atrion/v1/contacts/{id}/update_from_zefix`

Met à jour une entreprise à partir de ZEFIX, l'index central des raisons de commerce des registres du commerce suisses : par son IDE, sinon par son nom lorsqu'exactement une entrée porte exactement ce nom. Écrit le nom, l'IDE, le numéro du registre du commerce, la forme juridique, l'adresse et le statut au registre ; la mise à jour est consignée sur le contact. Introuvable lorsque ZEFIX n'a pas une telle entrée ; refusé pour un interlocuteur ou lorsque l'accès ZEFIX n'est pas défini dans les paramètres.

| Propriété | Valeur |
|---|---|
| Outil MCP | `contact_update_from_zefix` |
| Droit | atrion User |
| Type | écriture |
| Opération | `contact.update_from_zefix` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
