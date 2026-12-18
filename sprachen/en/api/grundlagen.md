---
description: "The atrion REST API: base URL, authentication with API key or OAuth, versions, search, dry run, idempotency, errors and rate limits."
---

# Basics

Through the REST API, other programs read and write in atrion, for example an accounting system or the import from a previous system. Every function of atrion is an **operation**, which also exists as an [MCP tool](../mcp/werkzeuge/index.md).

<div class="atrion-karten" markdown>
[**API reference** All operations with path, right and input fields.](referenz/index.md)
</div>

## Base URL and description

All paths start with `/api/atrion/v1` on the address of your atrion instance, for example `https://kunde.atrion.ch/api/atrion/v1/mandates`.

Every instance serves the machine-readable description (OpenAPI 3.1) at `/api/atrion/v1/openapi.json`, without authentication. You can download the version this documentation describes here: [openapi.json](openapi.json).

## Authentication

Every call carries a key in the header:

```http
Authorization: Bearer <key>
```

There are two kinds of keys:

- **API key of an API client** for programs without a person, for example an interface to accounting. An administrator creates the client and generates the key, see [Creating an API client](einrichten/api-client-anlegen.md). The client decides which mandates and operations the key sees.
- **OAuth token** for programs that work on behalf of a person. atrion itself is the OAuth 2.1 server with PKCE: `/atrion/oauth/authorize`, `/atrion/oauth/token`, `/atrion/oauth/revoke`, metadata at `/.well-known/oauth-authorization-server`. You create the client under [Creating an OAuth client](../mcp/einrichten/oauth-client-anlegen.md). A token for the REST API has the scope `atrion`.

A key never sees more than the person or client may. An operation for **atrion Administrator** only works with a key whose user has this role.

## Versions

Every operation has a version. Without one, the newest applies. With the header `atrion-Version: 1` you pin your program to a version; the response names the version used.

## IDs

REST and MCP name every record by a UUID, for example `/mandates/3f2c6a1e-8b4d-4c5e-9a7f-1d2e3b4c5a6f`. This applies to contacts, addresses, communications, bank accounts, parties, memberships, mandates, teams, users, companies, import runs and the AI providers, uses and usages: in paths, fields, references, filters, batch results, the `candidates` of a possible duplicate and the header `atrion-Import-Run`. A number there is refused (`422`). The values of the master data lists, management units, countries and Swiss registers keep their number.

A record you may not see and one that does not exist give the same answer. An ID thus tells neither how many records there are nor which ones exist. The web interface keeps showing Odoo's numbers in its addresses; you open an import run there with `/atrion/import_runs/<uuid>`.

## Searching and paging

You search with `GET` on the list, for example `/mandates`:

- `filter[field]=value` filters, with operators such as `filter[field][ilike]=zürich`, `filter[date_start][>=]=2025-01-01` or `filter[state][in]=active,terminated`.
- `text` searches freely in the name, `sort=-date_start` sorts in descending order.
- `limit` (at most 200) and `cursor` page: the response contains `next_cursor` as long as there are further entries.

## Writing

- **Dry run:** With `?dry_run=true` atrion checks everything and saves nothing. The response `{valid, errors}` names all errors at once.
- **Idempotency:** With the header `Idempotency-Key`, the same call within 24 hours returns the stored response (`Idempotent-Replayed: true`). The same key with different input gives `409`.
- **Batch:** `POST /batch` runs up to 500 operations in one call. When an operation creates further records with it, such as the buildings of a property, its result lists their ids by import key under `nested`.
- **Import:** An import run (`import_run_start`) groups all writes with the header `atrion-Import-Run`; `import_run_revert` undoes it. Import runs and import keys are reserved for atrion Administrator. The importer is an ordinary API client: the user of its key needs the **atrion Administrator** role, so that it can also create finished mandates and activate, terminate and archive mandates.

## Errors

Errors come as `application/problem+json` (RFC 9457) with `status`, `title`, `detail` and `instance` (the reference to the entry in the audit). With `422`, `errors[]` lists every invalid field with `field` and `text`.

| Status | Meaning |
|---|---|
| 400 | The request is malformed, for example not JSON. |
| 401 | No key, an invalid key or an expired key. |
| 403 | The user or client may not run the operation. |
| 404 | The operation or record does not exist or is not visible. |
| 409 | Conflict, for example a reused `Idempotency-Key`. |
| 422 | Input or business rule violated. |
| 429 | Too many requests, see `Retry-After`. |

## Rate limits

Every response carries the headers `RateLimit-Policy` and `RateLimit` with the remaining requests and seconds until the reset. If a limit is exceeded, atrion responds with `429` and `Retry-After`. You set the limits under [Rate limits](einrichten/rate-limits.md).

## Log

Every call is in the REST log and in the audit, with client, operation, duration and result, see [Tracing REST requests](einrichten/api-protokolle.md).
