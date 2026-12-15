---
description: "atrion API bank_lookup_iban (POST /op/bank.lookup_iban): Trouve la banque d'un IBAN suisse ou liechtensteinois dans le répertoire des banques de SIX : …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# bank_lookup_iban

`POST /api/atrion/v1/op/bank.lookup_iban`

Trouve la banque d'un IBAN suisse ou liechtensteinois dans le répertoire des banques de SIX : l'entrée de son IID, la banque dont les données s'appliquent (la successeure d'une banque fusionnée, la titulaire d'un QR-IID) et un avis pour les QR-IBAN et les banques fusionnées, non valables ou inconnues. Ne modifie rien.

| Propriété | Valeur |
|---|---|
| Outil MCP | `bank_lookup_iban` |
| Droit | atrion User |
| Type | lecture |
| Opération | `bank.lookup_iban` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `iban` | string | oui | IBAN ou QR-IBAN, avec ou sans espaces. |
