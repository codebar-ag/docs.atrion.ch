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
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
