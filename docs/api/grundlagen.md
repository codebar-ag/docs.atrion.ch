---
description: "Die REST-API von atrion: Basis-URL, Anmeldung mit OAuth 2.0, Versionen, Suche, Probelauf, Idempotenz, Fehler und Rate-Limits."
---

# Grundlagen

Über die REST-API lesen und schreiben andere Programme in atrion, zum Beispiel eine Buchhaltung oder der Import aus einem Vorsystem. Jede Funktion von atrion ist eine **Operation**, die es gleich auch als [MCP-Werkzeug](../mcp/werkzeuge/index.md) gibt.

<div class="atrion-karten" markdown>
[**API-Referenz** Alle Operationen mit Pfad, Recht und Eingabefeldern.](referenz/index.md)
</div>

## Basis-URL und Beschreibung

Alle Pfade beginnen mit `/api/atrion/v1` auf der Adresse deiner atrion-Instanz, zum Beispiel `https://kunde.atrion.ch/api/atrion/v1/mandates`.

Die maschinenlesbare Beschreibung (OpenAPI 3.1) liefert jede Instanz unter `/api/atrion/v1/openapi.json`, mit einem Zugriffstoken wie bei jedem anderen Aufruf (siehe [Anmelden](#anmelden)). Ohne gültiges Token antwortet atrion mit `401`. Den Stand dieser Dokumentation kannst du hier herunterladen: [openapi.json](openapi.json).

## Anmelden

atrion nimmt nur Zugriffstokens an, die sein eigener OAuth-2.0-Server ausgestellt hat. Jeder Aufruf trägt das Token in der Kopfzeile:

```http
Authorization: Bearer <token>
```

atrion ist selbst der OAuth-Server: `/atrion/oauth/authorize`, `/atrion/oauth/token`, `/atrion/oauth/revoke`, Metadaten unter `/.well-known/oauth-authorization-server`. Ein Token für die REST-API hat den Scope `atrion`, eines für MCP den Scope `mcp`. Es gibt zwei Wege zu einem Token:

- **Client Credentials** für Programme ohne Person, zum Beispiel eine Schnittstelle zur Buchhaltung. Ein Administrator legt den API-Client an und erzeugt sein Client-Geheimnis, siehe [API-Client anlegen](einrichten/api-client-anlegen.md). Das Programm holt sich damit ein Token und holt ein neues, wenn es abläuft:

    ```http
    POST /atrion/oauth/token
    Authorization: Basic base64(<client-id>:<client-geheimnis>)
    Content-Type: application/x-www-form-urlencoded

    grant_type=client_credentials
    ```

    Der Client bestimmt, welche Mandate und Operationen das Token sieht.
- **Authorization Code mit PKCE** für Programme, die im Namen einer Person arbeiten. Die Person meldet sich in atrion an und stimmt zu. Den Client legst du unter [OAuth-Client anlegen](../mcp/einrichten/oauth-client-anlegen.md) an.

Ein Token sieht nie mehr, als die Person oder der Client darf. Eine Operation für **atrion Administrator** geht nur mit einem Token, dessen Benutzer diese Rolle hat. Feste API-Schlüssel nimmt atrion nicht an, auch keine, die jemand in Odoo von Hand erzeugt hat. Die OpenAPI-Beschreibung nennt beide Wege als `oauth2`.

## Versionen

Jede Operation hat eine Version. Ohne Angabe gilt die neueste. Mit der Kopfzeile `atrion-Version: 1` hältst du dein Programm auf einer Version fest; die Antwort nennt die verwendete Version.

## IDs

REST und MCP nennen jeden Datensatz mit einer UUID, zum Beispiel `/mandates/3f2c6a1e-8b4d-4c5e-9a7f-1d2e3b4c5a6f`. Das gilt für Kontakte, Adressen, Kommunikationen, Bankkonten, Parteien, Mitgliedschaften, Beziehungen, Mandate, Liegenschaften, Gebäude, Objekte, Teams, Teammitglieder, Benutzer, Firmen und die KI-Provider, -Verwendungen und -Nutzungen: in Pfaden, Feldern, Verweisen, Filtern, Ergebnissen des Sammelaufrufs und `candidates` eines möglichen Duplikats. Eine Zahl an dieser Stelle lehnt atrion ab (`422`). Die Werte der Stammdatenlisten, Verwaltungen, Länder und Schweizer Register behalten ihre Nummer.

Ein Datensatz, den du nicht sehen darfst, und einer, den es nicht gibt, ergeben dieselbe Antwort. So verrät eine ID weder, wie viele Datensätze es gibt, noch welche es gibt. Die Weboberfläche zeigt in ihren Adressen weiterhin die Nummern von Odoo.

## Suchen und blättern

Suchen geht mit `GET` auf die Liste, zum Beispiel `/mandates`:

- `filter[feld]=wert` filtert, mit Operatoren als `filter[feld][ilike]=zürich`, `filter[date_start][>=]=2025-01-01` oder `filter[state][in]=active,terminated`. Mehrere Filter gelten zusammen, auch auf demselben Feld. Jeder andere Parameter darf nur einmal vorkommen.
- `text` sucht frei im Namen, `sort=-date_start` sortiert absteigend.
- `limit` (höchstens 200) und `cursor` blättern: die Antwort enthält `next_cursor`, solange es weitere Einträge gibt. Mieterspiegel, Fristen, fehlende Dokumente und fehlende GWR-Angaben blättern gleich und nennen mit `total` auch die Anzahl.

## Schreiben

- **Probelauf:** Mit `?dry_run=true` prüft atrion alles und speichert nichts. Die Antwort `{valid, errors}` nennt alle Fehler auf einmal. Einen Probelauf merkt sich atrion nie für den `Idempotency-Key`: Jede Wiederholung prüft den heutigen Stand.
- **Grund und Notiz:** Ist ein Datensatz kein Entwurf mehr, ändern sich seine Schlüsselangaben (zum Beispiel Nummer, Adresse oder Beginn einer Liegenschaft) nur mit einem Grund im Feld `reason` der Operation `update`. Jede Korrektur der Geschichte (`correct`) braucht eine Notiz im Feld `correction_note`. Beides steht danach im Verlauf und im Audit.
- **Fehlerfassung löschen:** `POST /<liste>/{id}/delete_mistake` entfernt, was irrtümlich erfasst wurde, solange nichts darauf verweist. Dafür braucht es die Rolle **atrion Administrator**. Sonst wird nichts gelöscht, sondern archiviert.
- **Idempotenz:** Schicke bei `POST` und `PATCH` die Kopfzeile `Idempotency-Key` mit, 1 bis 128 Zeichen, zum Beispiel eine UUID. Derselbe Aufruf ergibt dann 24 Stunden lang die gespeicherte Antwort (`Idempotent-Replayed: true`), und nichts entsteht doppelt.
    - Eine andere Eingabe unter demselben Schlüssel ergibt `409` ([idempotency-conflict](errors/idempotency-conflict.md)).
    - Gespeichert werden erfolgreiche Antworten und Eingaben, die nicht zum Schema passen ([invalid-input](errors/invalid-input.md)). Nicht gespeichert werden verletzte Regeln, Konflikte, fehlende Rechte und Antworten mit einem Geheimnis: Die nächste Wiederholung läuft neu. Auch was nur liest, zum Beispiel eine Suche, liest atrion jedes Mal neu: Du siehst immer, was du jetzt sehen darfst.
    - Kommen zwei Aufrufe mit demselben Schlüssel gleichzeitig, wartet der zweite und erhält die Antwort des ersten.
    - Darfst du den Datensatz der gespeicherten Antwort nicht mehr sehen, kommt `404`; der Aufruf läuft nicht noch einmal.
- **Sammelaufruf:** `POST /batch` führt bis zu 500 Operationen in einem Aufruf aus. Jeder Eintrag kommt als `{ref, status, id, output, problem}` zurück: `output` ist, was der Endpunkt der Operation selbst zurückgibt, zum Beispiel mit den IDs der Gebäude, die ein `property.create` mit angelegt hat. Jeder Eintrag steht für sich: Schlägt einer fehl, laufen die übrigen weiter.
- **Sammelaufruf wiederholen:** Ein `Idempotency-Key` gilt für den ganzen Sammelaufruf. Schickst du ihn mit demselben Schlüssel noch einmal, laufen nur die Einträge neu, die fehlgeschlagen sind, die nur lesen oder deren Antwort ein Geheimnis enthält. `Idempotent-Replayed: true` steht in der Antwort, wenn kein Eintrag noch einmal lief, der Daten ändert.
- **Probelauf für einen Eintrag:** Trägt ein Eintrag in seiner Eingabe `dry_run: true`, prüft atrion nur ihn und antwortet mit `200` und `{valid, errors}`. Er legt nichts an, kein `$ref` kann auf ihn zeigen, und mit `valid: false` zählt er als fehlgeschlagen.
- **Verweise im Sammelaufruf:** Ein Eintrag kann auf einen früheren, erfolgreichen Eintrag verweisen. `{"$ref": "<ref>"}` wird zu dessen ID. `{"$ref": "<ref>", "pointer": "/buildings/0/id"}` wird zu dem Wert, auf den der JSON Pointer (RFC 6901, mit `~0` und `~1`, Indizes ohne führende Nullen) in dessen `output` zeigt, zum Beispiel ein Gebäude, das ein `property.create` mit angelegt hat: `{"ref": "u1", "operation": "unit.create", "input": {"property": {"$ref": "p1"}, "building": {"$ref": "p1", "pointer": "/buildings/0/id"}}}`. Das geht auch im Probelauf. Zeigt der Pointer ins Leere oder ist er keiner, schlägt der Eintrag mit `unresolved-reference` fehl, wie bei einem unbekannten Verweis, und der Fehler nennt das Feld. Die Gebäude einer Liegenschaft stehen in der Ausgabe in der Reihenfolge, in der sie angelegt wurden; nach `property.create` ist das die Reihenfolge der Eingabe.
- **Probelauf über mehrere Sammelaufrufe:** Teilst du einen Probelauf auf mehrere Sammelaufrufe mit `dry_run` auf, gib jedem dasselbe `dry_run_session` mit (ein Schlüssel mit 1 bis 64 Zeichen, nur zusammen mit `dry_run`). Ein späterer Sammelaufruf erkennt dann einen Kontakt, den ein früherer angelegt hätte, als `possible-duplicate`, wie es der echte Lauf täte. atrion vergisst die Sitzung einen Tag nach ihrem letzten Sammelaufruf.
- **Daten aus einem Vorsystem:** Jeder fachliche Datensatz hat die drei Felder `import_source`, `import_internal_key` und `import_reference`. Nur atrion Administrator setzt sie beim Anlegen und Ändern; sie stehen in der Ausgabe und lassen sich mit `=` und `in` filtern. Quelle und interner Schlüssel zusammen gibt es nur einmal: Ein zweites Anlegen mit demselben Schlüssel ergibt `409`. atrion sucht nie selbst über diese Felder; wer einen bestehenden Datensatz ändern will, findet ihn mit dem Filter und ändert ihn über seine ID. Ein Listeneintrag (Kommunikation, Bankkonto) wird nur geändert, wenn er seine `id` mitbringt, ohne `id` ist er neu.
- **Der atrion Importer** ist ein gewöhnlicher API-Client. Sein Benutzer braucht die Rolle **atrion Administrator**, damit er Importkennungen setzen, auch beendete Mandate anlegen und Mandate aktivieren, kündigen und archivieren kann. Er legt nur an und ändert nie einen bestehenden Datensatz. Je Instanz gibt es einen Import; der Importer meldet ihn mit `import_runs/start` an und schliesst ihn mit `finish` ab. Einen zweiten lehnt atrion ab, und ein abgebrochener wird nicht fortgesetzt. Kein API-Client wird Follower der Datensätze, die er anlegt.

## Grenzen der Eingabe

- Der Body einer Anfrage ist höchstens 64 MB gross, über MCP 1 MB. Mehr ergibt `413` ([too-large](errors/too-large.md)).
- Ganze Zahlen liegen zwischen -2147483647 und 2147483647. `NaN` und `Infinity` nimmt atrion nicht an.
- Grenzen einzelner Felder stehen in der OpenAPI-Beschreibung als `maxLength` und `pattern`, zum Beispiel für Adressen: eine Postleitzahl in der Schweiz und in Liechtenstein hat 4 Ziffern, sonst höchstens 10 Buchstaben und Ziffern; Strasse, Zusatz, Ort und c/o haben höchstens 128 Zeichen.
- JSON ist höchstens 64 Ebenen tief verschachtelt. Texte enthalten kein NUL-Zeichen und nur vollständige Unicode-Zeichen.
- `HEAD` antwortet wie `GET`, ohne Body. Jede Methode, die ein Pfad nicht kennt, ergibt `405`; die Kopfzeile `Allow` nennt die erlaubten.

## Fehler

Fehler kommen als `application/problem+json` (RFC 9457) mit `status`, `title`, `detail` und `instance` (der Verweis auf den Eintrag im Audit). Bei `422` listet `errors[]` jedes ungültige Feld mit `field` und `text`. `text` ist ein ganzer Satz, den du anzeigen kannst. `title`, `detail` und `text` stehen in der Sprache der Anfrage: Schicke dafür `Accept-Language`, zum Beispiel `de-CH`. `type`, `status` und die Feldnamen sind in jeder Sprache gleich. Englisch bleiben nur die Fehler, deren Wortlaut OAuth 2.0 und JSON-RPC (MCP) vorgeben.

| Status | Bedeutung |
|---|---|
| 400 | Die Anfrage ist fehlerhaft, zum Beispiel kein JSON. |
| 401 | Kein, ein ungültiges oder ein abgelaufenes Token. Ein Programm mit Client Credentials holt dann ein neues. |
| 403 | Benutzer oder Client dürfen die Operation nicht ausführen. |
| 404 | Operation oder Datensatz gibt es nicht oder sind nicht sichtbar. |
| 405 | Den Pfad gibt es, aber nicht mit dieser Methode, siehe `Allow`. |
| 409 | Konflikt, zum Beispiel ein wiederverwendeter `Idempotency-Key`, ein mögliches Duplikat oder ein Datensatz mit derselben Importkennung. |
| 413 | Der Body der Anfrage ist zu gross. |
| 422 | Eingabe oder Geschäftsregel verletzt. Eine Geschäftsregel kommt als `rule-violation` mit allen Gründen in `errors`, zum Beispiel alles, was das Archivieren eines Kontakts verhindert. |
| 429 | Zu viele Anfragen, siehe `Retry-After`. |

Jeder Fehlertyp hat eine eigene Seite mit Ursache und dem, was du tun kannst: [Fehler](errors/index.md). Die Adresse steht im Feld `type`.

## Fragen an die KI

Ein Programm fragt den KI-Provider über atrion, mit `POST /ai/ask` ([ai_ask](referenz/ki/ai_ask.md)); einen Schlüssel des Providers bekommt es nie. Dafür braucht es die Rolle **atrion Administrator** und einen Client, der schreiben darf. Bleibt die Antwort aus, nennt das Feld `reason` des Fehlers den Grund:

| `reason` | Bedeutung | Was du tun kannst |
|---|---|---|
| `too_large` | Die Frage oder ihre Antwort ist zu lang für das Modell. | Weniger auf einmal fragen. |
| `quota` | Die Verwendung hat ihre Aufrufe, Token oder Seiten des Tages gebraucht, oder das Guthaben beim Provider ist aufgebraucht. | Bei der Tagesgrenze bis zum nächsten Tag warten; `retry_after` nennt die Sekunden bis Mitternacht in der Schweiz. Bei einer Verwendung mit 0 Aufrufen pro Tag fehlt `retry_after`: Dort hilft nur eine höhere Grenze. Sonst das Guthaben beim Provider aufladen. |
| `busy` | Der Provider hat zu viel zu tun. | Später wieder fragen; `retry_after` nennt die Sekunden, wenn der Provider sie angibt. |
| `declined` | Das Modell oder sein Inhaltsfilter lehnt die Frage ab. | Die Frage ändern. |
| `unavailable` | Der Provider ist nicht erreichbar, meldet einen Fehler oder lehnt den Schlüssel ab. | Später wieder fragen; bleibt es dabei, den Provider in atrion prüfen. |

Ist die Verwendung nicht bereit, kommt [ai-not-configured](errors/ai-not-configured.md), und `reason` nennt, was fehlt. Die Tagesgrenzen stehen bei der [Verwendung](../benutzer/administration/ki/atrion_ai.md).

## Rate-Limits

Jede Antwort trägt die Kopfzeilen `RateLimit-Policy` und `RateLimit` mit verbleibenden Anfragen und Sekunden bis zum Zurücksetzen. Auch Anfragen an Pfade, die es nicht gibt, zählen. Wird eine Grenze überschritten, antwortet atrion mit `429` und `Retry-After`. Die Grenzen legst du unter [Rate-Limits](einrichten/rate-limits.md) fest.

## Protokoll

Jeder Aufruf steht im Audit-Protokoll, mit Client, Operation, Dauer und Ergebnis, siehe [API-Aufrufe nachvollziehen](einrichten/api-protokolle.md).
