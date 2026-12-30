---
description: "atrion API lease_move_out (POST /leases/{id}/move_out): Enregistre le départ d'un bail résilié : le jour de la restitution et la nouvelle adresse, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_move_out

`POST /api/atrion/v1/leases/{id}/move_out`

Enregistre le départ d'un bail résilié : le jour de la restitution et la nouvelle adresse, enregistrée comme adresse de correspondance avec son premier jour auprès des contacts du locataire. Indiquée à nouveau, elle remplace l'adresse saisie auparavant.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_move_out` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease.move_out` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `address_from` | date |  | Premier jour de la nouvelle adresse ; par défaut le jour de la restitution, sinon la fin du bail. |
| `contacts` | Liste de uuid |  | Contacts du locataire auxquels appartient la nouvelle adresse ; par défaut tous. |
| `date_returned` | date |  | Jour de la restitution de l'objet, aujourd'hui ou avant. |
| `new_address` | object |  | Où habite le locataire après son départ. |
| `new_address.canton` | Valeur : id ou code |  | Canton : son id ou son sigle, p. ex. ZH. |
| `new_address.care_of` | string |  | c/o. |
| `new_address.city` | string | oui | Localité. |
| `new_address.country` | Valeur : id ou code |  | Pays : son id ou son code ISO 3166, p. ex. CH ; par défaut CH. |
| `new_address.house_number` | string |  | Numéro de maison. |
| `new_address.house_number_suffix` | string |  | Complément, par exemple a. |
| `new_address.po_box` | string |  | Numéro de la case postale. |
| `new_address.po_box_only` | boolean |  | True pour une case postale sans numéro : la lettre indique seulement « Case postale ». Avec un numéro dans po_box, c'est lui qui compte. |
| `new_address.street` | string |  | Rue ; elle ne peut manquer qu'avec une case postale. |
| `new_address.street2` | string |  | Deuxième ligne d'adresse. |
| `new_address.zip` | string | oui | NPA. 4 chiffres en Suisse et au Liechtenstein, ailleurs au plus 10 lettres et chiffres, sans compter les espaces et les traits d'union. |
