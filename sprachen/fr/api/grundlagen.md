---
description: "L'API REST d'atrion : URL de base, authentification par clé API ou OAuth, versions, recherche, essai à blanc, idempotence, erreurs et limites de requêtes."
---

# Principes

Via l'API REST, d'autres programmes lisent et écrivent dans atrion, par exemple une comptabilité ou l'import depuis un ancien système. Chaque fonction d'atrion est une **opération**, qui existe aussi comme [outil MCP](../mcp/werkzeuge/index.md).

<div class="atrion-karten" markdown>
[**Référence de l'API** Toutes les opérations avec chemin, droit et champs d'entrée.](referenz/index.md)
</div>

## URL de base et description

Tous les chemins commencent par `/api/atrion/v1` à l'adresse de votre instance atrion, par exemple `https://kunde.atrion.ch/api/atrion/v1/mandates`.

Chaque instance fournit la description lisible par machine (OpenAPI 3.1) sous `/api/atrion/v1/openapi.json`, sans authentification. Vous pouvez télécharger ici la version que décrit cette documentation : [openapi.json](openapi.json).

## Authentification

Chaque appel porte une clé dans l'en-tête :

```http
Authorization: Bearer <clé>
```

Il existe deux sortes de clés :

- **Clé API d'un client API** pour les programmes sans personne, par exemple une interface vers la comptabilité. Un administrateur crée le client et génère la clé, voir [Créer un client API](einrichten/api-client-anlegen.md). Le client décide quels mandats et quelles opérations la clé voit.
- **Jeton OAuth** pour les programmes qui travaillent au nom d'une personne. atrion est lui-même le serveur OAuth 2.1 avec PKCE : `/atrion/oauth/authorize`, `/atrion/oauth/token`, `/atrion/oauth/revoke`, métadonnées sous `/.well-known/oauth-authorization-server`. Vous créez le client sous [Créer un client OAuth](../mcp/einrichten/oauth-client-anlegen.md). Un jeton pour l'API REST a la portée `atrion`.

Une clé ne voit jamais plus que ce que la personne ou le client peut voir. Une opération pour **atrion Administrator** ne fonctionne qu'avec une clé dont l'utilisateur a ce rôle.

## Versions

Chaque opération a une version. Sans indication, la plus récente s'applique. Avec l'en-tête `atrion-Version: 1`, vous fixez votre programme sur une version ; la réponse indique la version utilisée.

## ID

REST et MCP désignent chaque enregistrement par un UUID, par exemple `/mandates/3f2c6a1e-8b4d-4c5e-9a7f-1d2e3b4c5a6f`. Cela vaut pour les contacts, adresses, communications, comptes bancaires, parties, affiliations, mandats, équipes, utilisateurs, sociétés, exécutions d'import ainsi que les fournisseurs, utilisations et consommations d'IA : dans les chemins, champs, références, filtres, résultats de l'appel groupé, `candidates` d'un doublon possible et l'en-tête `atrion-Import-Run`. Un nombre à cet endroit est refusé (`422`). Les valeurs des listes de données de base, unités de gestion, pays et registres suisses gardent leur numéro.

Un enregistrement que tu ne peux pas voir et un enregistrement inexistant donnent la même réponse. Un ID ne révèle donc ni combien d'enregistrements existent ni lesquels. L'interface web continue d'afficher les numéros d'Odoo dans ses adresses ; tu y ouvres une exécution d'import avec `/atrion/import_runs/<uuid>`.

## Rechercher et paginer

Vous recherchez avec `GET` sur la liste, par exemple `/mandates` :

- `filter[champ]=valeur` filtre, avec des opérateurs comme `filter[champ][ilike]=zürich`, `filter[date_start][>=]=2025-01-01` ou `filter[state][in]=active,terminated`.
- `text` recherche librement dans le nom, `sort=-date_start` trie par ordre décroissant.
- `limit` (au maximum 200) et `cursor` paginent : la réponse contient `next_cursor` tant qu'il reste des entrées.

## Écrire

- **Essai à blanc :** avec `?dry_run=true`, atrion vérifie tout et n'enregistre rien. La réponse `{valid, errors}` nomme toutes les erreurs à la fois.
- **Idempotence :** avec l'en-tête `Idempotency-Key`, le même appel dans les 24 heures renvoie la réponse enregistrée (`Idempotent-Replayed: true`). La même clé avec d'autres entrées donne `409`.
- **Lot :** `POST /batch` exécute jusqu'à 500 opérations en un seul appel. Lorsqu'une opération crée d'autres enregistrements, par exemple les bâtiments d'un immeuble, son résultat indique leurs identifiants par clé d'importation sous `nested`.
- **Import :** une exécution d'import (`import_run_start`) regroupe toutes les écritures avec l'en-tête `atrion-Import-Run` ; `import_run_revert` l'annule. Les exécutions d'import et les clés d'import sont réservées à atrion Administrator. L'importateur est un client API ordinaire : l'utilisateur de sa clé a besoin du rôle **atrion Administrator**, afin de pouvoir aussi créer des mandats terminés et activer, résilier et archiver des mandats.

## Erreurs

Les erreurs arrivent en `application/problem+json` (RFC 9457) avec `status`, `title`, `detail` et `instance` (la référence à l'entrée dans l'audit). Avec `422`, `errors[]` liste chaque champ invalide avec `field` et `text`.

| Statut | Signification |
|---|---|
| 400 | La requête est mal formée, par exemple pas du JSON. |
| 401 | Pas de clé, clé invalide ou expirée. |
| 403 | L'utilisateur ou le client ne peut pas exécuter l'opération. |
| 404 | L'opération ou l'enregistrement n'existe pas ou n'est pas visible. |
| 409 | Conflit, par exemple une `Idempotency-Key` réutilisée. |
| 422 | Entrée ou règle métier violée. |
| 429 | Trop de requêtes, voir `Retry-After`. |

## Limites de requêtes

Chaque réponse porte les en-têtes `RateLimit-Policy` et `RateLimit` avec les requêtes restantes et les secondes jusqu'à la remise à zéro. Si une limite est dépassée, atrion répond par `429` et `Retry-After`. Vous fixez les limites sous [Limites de requêtes](einrichten/rate-limits.md).

## Journal

Chaque appel figure dans le journal REST et dans l'audit, avec client, opération, durée et résultat, voir [Retracer les requêtes REST](einrichten/api-protokolle.md).
