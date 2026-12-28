---
description: "atrion API contact_anonymise (POST /contacts/{id}/anonymise): Efface définitivement les données personnelles d'un contact (art."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_anonymise

`POST /api/atrion/v1/contacts/{id}/anonymise`

Efface définitivement les données personnelles d'un contact (art. 32 LPD) : nom, adresses, communication, comptes bancaires et historique sont vidés et le contact est archivé. Refusé tant qu'une utilisation est en cours ou qu'un délai de conservation dure. Seulement pour les personnes ayant le droit atrion Administrator, et une fois la fonction activée dans les paramètres.

| Propriété | Valeur |
|---|---|
| Outil MCP | `contact_anonymise` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `contact.anonymise` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `number` | string | oui | Le numéro du contact, pour confirmer : l'opération est irréversible. |
| `request` | uuid | oui | La demande d'effacement de la personne, avec une identité vérifiée. |
