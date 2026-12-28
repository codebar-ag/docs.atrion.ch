---
description: "All error types of the atrion REST API with HTTP status, cause and what your program can do about them."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Errors

Every error of the REST API names the address of one of these pages in the field `type`. Your program best tells errors apart by `type`, not by the text.

Errors come as `application/problem+json` (RFC 9457). `instance` is the number of the request: it leads to the entry in the audit. The MCP tools report the same types.

| Type | Status | Meaning |
|---|---|---|
| [`bad-request`](bad-request.md) | 400 | The body of the request is not valid JSON. |
| [`unauthorized`](unauthorized.md) | 401 | The access token is missing, invalid or expired. |
| [`forbidden`](forbidden.md) | 403 | The user or the client may not run this operation. |
| [`insufficient-scope`](insufficient-scope.md) | 403 | The token is valid, but not for this interface. |
| [`not-found`](not-found.md) | 404 | The record does not exist, or you may not see it. |
| [`unknown-operation`](unknown-operation.md) | 404 | This path, this operation or this version does not exist. |
| [`method-not-allowed`](method-not-allowed.md) | 405 | The path exists, but not with this HTTP method. |
| [`conflict`](conflict.md) | 409 | The request contradicts a record that already exists. |
| [`idempotency-conflict`](idempotency-conflict.md) | 409 | The same `Idempotency-Key` already came with another input. |
| [`possible-duplicate`](possible-duplicate.md) | 409 | There is already a contact or a party that could be the same one. |
| [`ai-not-configured`](ai-not-configured.md) | 409 | The use of AI is not ready in atrion. |
| [`too-large`](too-large.md) | 413 | The body of the request is larger than the server accepts. |
| [`invalid-input`](invalid-input.md) | 422 | One or more fields do not match the schema of the operation. |
| [`rule-violation`](rule-violation.md) | 422 | The input is well-formed, but a rule of atrion does not allow it. |
| [`unresolved-reference`](unresolved-reference.md) | 422 | A `$ref` in the batch call points to nothing. |
| [`rate-limited`](rate-limited.md) | 429 | A limit for requests within a period has been reached. |
| [`internal`](internal.md) | 500 | Something unexpected happened in atrion. |
| [`ai-unavailable`](ai-unavailable.md) | 502 | The AI provider is set up but does not answer at the moment. |
| [`ai-no-answer`](ai-no-answer.md) | 502 | The AI provider answered, but the answer cannot be used. |
