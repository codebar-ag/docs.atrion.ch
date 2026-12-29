---
description: "L'API REST d'atrion : URL de base, authentification avec OAuth 2.0, versions, recherche, essai à blanc, idempotence, erreurs et limites de requêtes."
---

# Principes

Via l'API REST, d'autres programmes lisent et écrivent dans atrion, par exemple une comptabilité ou l'import depuis un ancien système. Chaque fonction d'atrion est une **opération**, qui existe aussi comme [outil MCP](../mcp/werkzeuge/index.md).

<div class="atrion-karten" markdown>
[**Référence de l'API** Toutes les opérations avec chemin, droit et champs d'entrée.](referenz/index.md)
</div>

## URL de base et description

Tous les chemins commencent par `/api/atrion/v1` à l'adresse de votre instance atrion, par exemple `https://kunde.atrion.ch/api/atrion/v1/mandates`.

Chaque instance fournit la description lisible par machine (OpenAPI 3.1) sous `/api/atrion/v1/openapi.json`, avec un jeton d'accès comme pour tout autre appel (voir [Authentification](#authentification)). Sans jeton valide, atrion répond par `401`. Vous pouvez télécharger ici la version que décrit cette documentation : [openapi.json](openapi.json).

## Authentification

atrion n'accepte que les jetons d'accès émis par son propre serveur OAuth 2.0. Chaque appel porte le jeton dans l'en-tête :

```http
Authorization: Bearer <jeton>
```

atrion est lui-même le serveur OAuth : `/atrion/oauth/authorize`, `/atrion/oauth/token`, `/atrion/oauth/revoke`, métadonnées sous `/.well-known/oauth-authorization-server`. Un jeton pour l'API REST a la portée `atrion`, un jeton pour MCP la portée `mcp`. Il y a deux façons d'obtenir un jeton :

- **Client credentials** pour les programmes sans personne, par exemple une interface avec la comptabilité. Un administrateur crée le client API et génère son secret client, voir [Créer un client API](einrichten/api-client-anlegen.md). Le programme obtient ainsi un jeton et en obtient un nouveau lorsqu'il expire :

    ```http
    POST /atrion/oauth/token
    Authorization: Basic base64(<client-id>:<client-secret>)
    Content-Type: application/x-www-form-urlencoded

    grant_type=client_credentials
    ```

    Le client détermine quels mandats et quelles opérations le jeton voit.
- **Authorization code avec PKCE** pour les programmes qui travaillent au nom d'une personne. La personne se connecte à atrion et donne son consentement. Vous créez le client sous [Créer un client OAuth](../mcp/einrichten/oauth-client-anlegen.md).

Un jeton ne voit jamais plus que ce que la personne ou le client peut voir. Une opération pour **atrion Administrator** ne fonctionne qu'avec un jeton dont l'utilisateur a ce rôle. atrion n'accepte pas de clés API fixes, pas même celles que quelqu'un a générées à la main dans Odoo. La description OpenAPI désigne les deux façons comme `oauth2`.

## Versions

Chaque opération a une version. Sans indication, la plus récente s'applique. Avec l'en-tête `atrion-Version: 1`, vous fixez votre programme sur une version ; la réponse indique la version utilisée.

## ID

REST et MCP désignent chaque enregistrement par un UUID, par exemple `/mandates/3f2c6a1e-8b4d-4c5e-9a7f-1d2e3b4c5a6f`. Cela vaut pour les contacts, adresses, communications, comptes bancaires, parties, affiliations, relations, mandats, immeubles, bâtiments, objets, équipes, membres des équipes, utilisateurs, sociétés ainsi que les fournisseurs, utilisations et consommations d'IA : dans les chemins, champs, références, filtres, résultats de l'appel groupé et `candidates` d'un doublon possible. Un nombre à cet endroit est refusé (`422`). Les valeurs des listes de données de base, unités de gestion, pays et registres suisses gardent leur numéro.

Un enregistrement que vous ne pouvez pas voir et un enregistrement inexistant donnent la même réponse. Un ID ne révèle donc ni combien d'enregistrements existent ni lesquels. L'interface web continue d'afficher les numéros d'Odoo dans ses adresses.

## Rechercher et paginer

Vous recherchez avec `GET` sur la liste, par exemple `/mandates` :

- `filter[champ]=valeur` filtre, avec des opérateurs comme `filter[champ][ilike]=zürich`, `filter[date_start][>=]=2025-01-01` ou `filter[state][in]=active,terminated`. Plusieurs filtres s'appliquent ensemble, même sur le même champ. Tout autre paramètre ne peut figurer qu'une fois.
- `text` recherche librement dans le nom, `sort=-date_start` trie par ordre décroissant.
- `limit` (au maximum 200) et `cursor` paginent : la réponse contient `next_cursor` tant qu'il reste des entrées. L'état locatif, les échéances, les documents manquants et les données RegBL manquantes se parcourent de la même façon et indiquent aussi le nombre avec `total`.

## Écrire

- **Essai à blanc :** avec `?dry_run=true`, atrion vérifie tout et n'enregistre rien. La réponse `{valid, errors}` nomme toutes les erreurs à la fois. atrion ne garde jamais un essai pour l'`Idempotency-Key` : chaque répétition vérifie l'état du jour.
- **Motif et note :** lorsqu'un enregistrement n'est plus un brouillon, ses champs clés (par exemple le numéro, l'adresse ou le début d'un immeuble) ne changent qu'avec un motif dans le champ `reason` de l'opération `update`. Chaque correction de l'historique (`correct`) exige une note dans le champ `correction_note`. Les deux figurent ensuite dans l'historique et dans l'audit.
- **Supprimer la saisie erronée :** `POST /<liste>/{id}/delete_mistake` retire ce qui a été saisi par erreur, tant que rien n'y renvoie. Il faut le rôle **atrion Administrator**. Sinon, rien n'est supprimé, tout est archivé.
- **Idempotence :** envoyez avec `POST` et `PATCH` l'en-tête `Idempotency-Key`, de 1 à 128 caractères, par exemple un UUID. Pendant 24 heures, le même appel renvoie alors la réponse enregistrée (`Idempotent-Replayed: true`), et rien n'est créé en double.
    - D'autres entrées sous la même clé donnent `409` ([idempotency-conflict](errors/idempotency-conflict.md)).
    - atrion enregistre les réponses réussies et les entrées qui ne correspondent pas au schéma ([invalid-input](errors/invalid-input.md)). Il n'enregistre pas les règles non respectées, les conflits, les droits manquants ni les réponses contenant un secret : la répétition suivante s'exécute à nouveau. Ce qui ne fait que lire, par exemple une recherche, est aussi relu à chaque fois : vous voyez toujours ce que vous avez le droit de voir maintenant.
    - Si deux appels avec la même clé arrivent en même temps, le second attend et reçoit la réponse du premier.
    - Si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée, vous recevez `404` ; l'appel ne s'exécute pas une nouvelle fois.
- **Lot :** `POST /batch` exécute jusqu'à 500 opérations en un seul appel. Chaque entrée revient sous la forme `{ref, status, id, output, problem}` : `output` est ce que renvoie le point d'accès de l'opération elle-même, par exemple avec les identifiants des bâtiments qu'un `property.create` a créés avec l'immeuble. Chaque entrée est indépendante : si l'une échoue, les autres continuent.
- **Répéter un lot :** une `Idempotency-Key` vaut pour tout le lot. Si vous le renvoyez avec la même clé, seules s'exécutent à nouveau les entrées qui ont échoué, qui ne font que lire ou dont la réponse contient un secret. `Idempotent-Replayed: true` figure dans la réponse si aucune entrée qui modifie des données ne s'est exécutée à nouveau.
- **Essai pour une seule entrée :** si une entrée porte `dry_run: true` dans ses données, atrion ne fait que la vérifier et répond `200` avec `{valid, errors}`. Elle ne crée rien, aucun `$ref` ne peut la désigner et, avec `valid: false`, elle compte comme échouée.
- **Références dans un lot :** une entrée peut faire référence à une entrée antérieure réussie. `{"$ref": "<ref>"}` devient son ID. `{"$ref": "<ref>", "pointer": "/buildings/0/id"}` devient la valeur désignée par le JSON Pointer (RFC 6901, avec `~0` et `~1`, index sans zéros initiaux) dans son `output`, par exemple un bâtiment créé avec un `property.create` : `{"ref": "u1", "operation": "unit.create", "input": {"property": {"$ref": "p1"}, "building": {"$ref": "p1", "pointer": "/buildings/0/id"}}}`. Cela fonctionne aussi à titre d'essai. Si le pointeur ne désigne rien ou n'en est pas un, l'entrée échoue avec `unresolved-reference`, comme pour une référence inconnue, et l'erreur nomme le champ. Les bâtiments d'un immeuble figurent dans la sortie dans l'ordre de leur création ; après `property.create`, c'est l'ordre de l'entrée.
- **Essai sur plusieurs lots :** si vous répartissez un essai (`dry_run`) sur plusieurs lots, donnez à chacun le même `dry_run_session` (une clé de 1 à 64 caractères, uniquement avec `dry_run`). Un lot ultérieur refuse alors comme `possible-duplicate` un contact qu'un lot précédent aurait créé, comme le ferait l'exécution réelle. atrion oublie la session un jour après son dernier lot.
- **Données d'un ancien système :** chaque enregistrement métier a les trois champs `import_source`, `import_internal_key` et `import_reference`. Seul atrion Administrator les définit à la création et à la modification ; ils figurent dans la sortie et se filtrent avec `=` et `in`. Source et clé interne ensemble n'existent qu'une fois : créer un deuxième enregistrement avec la même clé donne `409`. atrion ne recherche jamais lui-même par ces champs ; pour modifier un enregistrement existant, trouvez-le avec le filtre et modifiez-le par son ID. Une entrée de liste (communication, compte bancaire) n'est modifiée que si elle porte son `id` ; sans `id`, elle est nouvelle.
- **L'importateur atrion** est un client API ordinaire. Son utilisateur a besoin du rôle **atrion Administrator** pour pouvoir définir les clés d'import, créer aussi des mandats terminés et activer, résilier et archiver des mandats. Il ne fait que créer et ne modifie jamais un enregistrement existant. Il y a un seul import par instance ; l'importateur l'annonce avec `import_runs/start` et le clôt avec `finish`. atrion en refuse un deuxième, et un import interrompu n'est pas poursuivi. Aucun client API ne devient abonné des enregistrements qu'il crée.

## Limites des entrées

- Le corps d'une requête fait au plus 64 Mo, via MCP 1 Mo. Au-delà, atrion répond `413` ([too-large](errors/too-large.md)).
- Les nombres entiers sont compris entre -2147483647 et 2147483647. atrion n'accepte ni `NaN` ni `Infinity`.
- Les limites des champs figurent dans la description OpenAPI sous `maxLength` et `pattern`, par exemple pour les adresses : un NPA en Suisse et au Liechtenstein a 4 chiffres, ailleurs au plus 10 lettres et chiffres ; la rue, le complément, la localité et c/o ont au plus 128 caractères.
- Le JSON est imbriqué sur 64 niveaux au plus. Les textes ne contiennent pas de caractère NUL et uniquement des caractères Unicode complets.
- `HEAD` répond comme `GET`, sans corps. Toute méthode qu'un chemin ne connaît pas donne `405` ; l'en-tête `Allow` indique celles qui sont permises.

## Erreurs

Les erreurs arrivent en `application/problem+json` (RFC 9457) avec `status`, `title`, `detail` et `instance` (la référence à l'entrée dans l'audit). Avec `422`, `errors[]` liste chaque champ invalide avec `field` et `text`. `text` est une phrase entière que vous pouvez afficher. `title`, `detail` et `text` sont dans la langue de la requête : envoyez pour cela `Accept-Language`, par exemple `fr-CH`. `type`, `status` et les noms de champs sont les mêmes dans toutes les langues. Seules les erreurs dont le texte est fixé par OAuth 2.0 et JSON-RPC (MCP) restent en anglais.

| Statut | Signification |
|---|---|
| 400 | La requête est mal formée, par exemple pas du JSON. |
| 401 | Pas de jeton, jeton invalide ou expiré. Un programme avec client credentials en obtient alors un nouveau. |
| 403 | L'utilisateur ou le client ne peut pas exécuter l'opération. |
| 404 | L'opération ou l'enregistrement n'existe pas ou n'est pas visible. |
| 405 | Le chemin existe, mais pas avec cette méthode, voir `Allow`. |
| 409 | Conflit, par exemple une `Idempotency-Key` réutilisée, un doublon possible ou un enregistrement avec la même clé d'import. |
| 413 | Le corps de la requête est trop grand. |
| 422 | Entrée ou règle métier violée. Une règle métier arrive comme `rule-violation` avec tous les motifs dans `errors`, par exemple tout ce qui empêche d'archiver un contact. |
| 429 | Trop de requêtes, voir `Retry-After`. |

Chaque type d'erreur a sa propre page avec la cause et ce que vous pouvez faire : [Erreurs](errors/index.md). Son adresse se trouve dans le champ `type`.

## Questions à l'IA

Un programme interroge le fournisseur d'IA par atrion, avec `POST /ai/ask` ([ai_ask](referenz/ki/ai_ask.md)) ; il ne reçoit jamais de clé du fournisseur. Il lui faut le rôle **atrion Administrator** et un client qui peut écrire. Sans réponse, le champ `reason` de l'erreur indique le motif :

| `reason` | Signification | Ce que vous pouvez faire |
|---|---|---|
| `too_large` | La question ou sa réponse est trop longue pour le modèle. | Demander moins à la fois. |
| `quota` | L'utilisation a épuisé ses appels, jetons ou pages du jour, ou le crédit auprès du fournisseur est épuisé. | Pour la limite du jour, attendre le lendemain ; `retry_after` indique les secondes jusqu'à minuit en Suisse. Pour une utilisation à 0 appel par jour, `retry_after` manque : seule une limite plus élevée aide. Sinon, recharger le crédit auprès du fournisseur. |
| `busy` | Le fournisseur a trop à faire. | Redemander plus tard ; `retry_after` donne les secondes si le fournisseur les indique. |
| `declined` | Le modèle ou son filtre de contenu refuse la question. | Modifier la question. |
| `unavailable` | Le fournisseur est injoignable, signale une erreur ou refuse la clé. | Redemander plus tard ; si cela persiste, vérifier le fournisseur dans atrion. |

Si l'utilisation n'est pas prête, vous recevez [ai-not-configured](errors/ai-not-configured.md), et `reason` indique ce qui manque. Les limites du jour se règlent dans l'[utilisation](../benutzer/administration/ki/atrion_ai.md).

## Limites de requêtes

Chaque réponse porte les en-têtes `RateLimit-Policy` et `RateLimit` avec les requêtes restantes et les secondes jusqu'à la remise à zéro. Si une limite est dépassée, atrion répond par `429` et `Retry-After`. Vous fixez les limites sous [Limites de requêtes](einrichten/rate-limits.md).

## Journal

Chaque appel figure dans le journal d'audit, avec client, opération, durée et résultat, voir [Retracer les appels API](einrichten/api-protokolle.md).
