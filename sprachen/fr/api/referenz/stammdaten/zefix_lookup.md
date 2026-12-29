---
description: "atrion API zefix_lookup (POST /op/zefix.lookup): Les détails d'une entrée ZEFIX par son IDE, avec l'adresse du siège et, pour une entreprise reprise, celles …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# zefix_lookup

`POST /api/atrion/v1/op/zefix.lookup`

Les détails d'une entrée ZEFIX par son IDE, avec l'adresse du siège et, pour une entreprise reprise, celles qui lui succèdent. Utilise l'accès défini dans atrion ; ne modifie rien.

| Propriété | Valeur |
|---|---|
| Outil MCP | `zefix_lookup` |
| Droit | atrion User |
| Type | lecture |
| Opération | `zefix.lookup` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `uid` | string | oui | IDE, CHE-123.456.789. |
