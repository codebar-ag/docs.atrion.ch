---
description: "atrion API kai_ask (POST /op/kai.ask): Interroge Kai, l'expert de la gérance immobilière suisse."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_ask

`POST /api/atrion/v1/op/kai.ask`

Interroge Kai, l'expert de la gérance immobilière suisse. Kai répond à partir de ses connaissances, des données d'atrion que la personne voit, des règles internes de ses gérances, de la documentation d'atrion et d'internet, et indique la source de chaque affirmation ainsi que le canton d'une règle cantonale. La question est envoyée au fournisseur d'IA de Kai ; elle reste chez la personne qui l'a posée et dans le journal d'audit. Dès qu'une conversation a lu des documents, des e-mails ou d'autres textes de l'extérieur, Kai ne cherche plus sur internet pour les questions d'un programme. Pour répondre vous-même à partir des passages, utilisez kai.search.

| Propriété | Valeur |
|---|---|
| Outil MCP | `kai_ask` |
| Droit | atrion_kai.group_kai |
| Type | écriture |
| Opération | `kai.ask` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `about` | object |  | L'enregistrement dont traite une nouvelle conversation : Kai le lit à chaque question, et le canton de son immeuble compte. |
| `about.id` | uuid | oui | Id de l'enregistrement. |
| `about.resource` | string: `lease`, `unit`, `property`, `contact` | oui | Ce qu'est l'enregistrement. |
| `canton` | string: `AG`, `AI`, `AR`, `BE`, `BL`, `BS`, `FR`, `GE`, `GL`, `GR`, `JU`, `LU`, `NE`, `NW`, `OW`, `SG`, `SH`, `SO`, `SZ`, `TG`, `TI`, `UR`, `VD`, `VS`, `ZG`, `ZH` |  | Le canton dont les règles comptent, dans cette conversation dès maintenant. Par défaut, le canton de l'immeuble dans about, sinon celui sous Kai › Configuration. Le canton d'un immeuble dont traite la question prime toujours. |
| `conversation` | uuid |  | Conversation que cette question poursuit. |
| `country` | string: `CH` |  | Quel droit s'applique. Sans canton : tout le pays ; Kai répond alors selon le droit fédéral et dit où cela dépend du canton. |
| `municipality` | string: `2881`, `2821`, `2763`, `2882`, `2846`, `2886`, `2887`, `2828`, `2889`, `2829`, `2891`, `2892`, `2831`, `2858`, `2859`, `2861`, `2863`, `2834`, `2869` |  | Numéro OFS de la commune dont les règles comptent, dès maintenant pour cette conversation. La commune d'un immeuble dont parle la question compte avant elle ; une commune nommée dans la question s'ajoute. Sans commune, aucune règle communale ne compte. |
| `text` | string | oui | La question. |
| `wait` | boolean |  | True : la réponse arrive avec cet appel, après deux minutes au plus. False : l'appel répond aussitôt avec l'état waiting ; la réponse se lit avec kai.conversation. |
