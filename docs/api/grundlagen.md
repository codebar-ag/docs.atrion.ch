---
description: "Die REST-API von atrion: Basis-URL, Anmeldung mit API-Schlüssel oder OAuth, Versionen, Suche, Probelauf, Idempotenz, Fehler und Rate-Limits."
---

# Grundlagen

Über die REST-API lesen und schreiben andere Programme in atrion, zum Beispiel eine Buchhaltung oder der Import aus einem Vorsystem. Jede Funktion von atrion ist eine **Operation**, die es gleich auch als [MCP-Werkzeug](../mcp/werkzeuge/index.md) gibt.

<div class="atrion-karten" markdown>
[**API-Referenz** Alle Operationen mit Pfad, Recht und Eingabefeldern.](referenz/index.md)
</div>

## Basis-URL und Beschreibung

Alle Pfade beginnen mit `/api/atrion/v1` auf der Adresse deiner atrion-Instanz, zum Beispiel `https://kunde.atrion.ch/api/atrion/v1/mandates`.

Die maschinenlesbare Beschreibung (OpenAPI 3.1) liefert jede Instanz unter `/api/atrion/v1/openapi.json`, ohne Anmeldung. Den Stand dieser Dokumentation kannst du hier herunterladen: [openapi.json](openapi.json).

## Anmelden

Jeder Aufruf trägt einen Schlüssel in der Kopfzeile:

```http
Authorization: Bearer <schlüssel>
```

Es gibt zwei Arten von Schlüsseln:

- **API-Schlüssel eines API-Clients** für Programme ohne Person, zum Beispiel eine Schnittstelle zur Buchhaltung. Ein Administrator legt den Client an und erzeugt den Schlüssel, siehe [API-Client anlegen](einrichten/api-client-anlegen.md). Der Client bestimmt, welche Mandate und Operationen der Schlüssel sieht.
- **OAuth-Token** für Programme, die im Namen einer Person arbeiten. atrion ist selbst der OAuth-2.1-Server mit PKCE: `/atrion/oauth/authorize`, `/atrion/oauth/token`, `/atrion/oauth/revoke`, Metadaten unter `/.well-known/oauth-authorization-server`. Den Client legst du unter [OAuth-Client anlegen](../mcp/einrichten/oauth-client-anlegen.md) an. Ein Token für die REST-API hat den Scope `atrion`.

Ein Schlüssel sieht nie mehr, als die Person oder der Client darf. Eine Operation für **atrion Administrator** geht nur mit einem Schlüssel, dessen Benutzer diese Rolle hat.

## Versionen

Jede Operation hat eine Version. Ohne Angabe gilt die neueste. Mit der Kopfzeile `atrion-Version: 1` hältst du dein Programm auf einer Version fest; die Antwort nennt die verwendete Version.

## IDs

REST und MCP nennen jeden Datensatz mit einer UUID, zum Beispiel `/mandates/3f2c6a1e-8b4d-4c5e-9a7f-1d2e3b4c5a6f`. Das gilt für Kontakte, Adressen, Kommunikationen, Bankkonten, Parteien, Mitgliedschaften, Mandate, Teams, Benutzer, Firmen, Importläufe und die KI-Anbieter, -Verwendungen und -Nutzungen: in Pfaden, Feldern, Verweisen, Filtern, Ergebnissen des Sammelaufrufs, `candidates` eines möglichen Duplikats und der Kopfzeile `atrion-Import-Run`. Eine Zahl an dieser Stelle lehnt atrion ab (`422`). Die Werte der Stammdatenlisten, Verwaltungseinheiten, Länder und Schweizer Register behalten ihre Nummer.

Ein Datensatz, den du nicht sehen darfst, und einer, den es nicht gibt, ergeben dieselbe Antwort. So verrät eine ID weder, wie viele Datensätze es gibt, noch welche es gibt. Die Weboberfläche zeigt in ihren Adressen weiterhin die Nummern von Odoo; einen Importlauf öffnest du dort mit `/atrion/import_runs/<uuid>`.

## Suchen und blättern

Suchen geht mit `GET` auf die Liste, zum Beispiel `/mandates`:

- `filter[feld]=wert` filtert, mit Operatoren als `filter[feld][ilike]=zürich`, `filter[date_start][>=]=2025-01-01` oder `filter[state][in]=active,terminated`.
- `text` sucht frei im Namen, `sort=-date_start` sortiert absteigend.
- `limit` (höchstens 200) und `cursor` blättern: die Antwort enthält `next_cursor`, solange es weitere Einträge gibt.

## Schreiben

- **Probelauf:** Mit `?dry_run=true` prüft atrion alles und speichert nichts. Die Antwort `{valid, errors}` nennt alle Fehler auf einmal.
- **Idempotenz:** Mit der Kopfzeile `Idempotency-Key` gibt derselbe Aufruf innerhalb von 24 Stunden die gespeicherte Antwort zurück (`Idempotent-Replayed: true`). Derselbe Schlüssel mit anderer Eingabe ergibt `409`.
- **Sammelaufruf:** `POST /batch` führt bis zu 500 Operationen in einem Aufruf aus. Legt eine Operation weitere Datensätze mit an, zum Beispiel die Gebäude einer Liegenschaft, nennt das Ergebnis unter `nested` deren IDs zu ihren Importkennungen.
- **Import:** Ein Importlauf (`import_run_start`) fasst alle Schreibvorgänge mit der Kopfzeile `atrion-Import-Run` zusammen; `import_run_revert` macht ihn rückgängig. Importläufe und Importkennungen sind atrion Administrator vorbehalten. Der Importer ist ein gewöhnlicher API-Client: Der Benutzer seines Schlüssels braucht die Rolle **atrion Administrator**, damit er auch beendete Mandate anlegen und Mandate aktivieren, kündigen und archivieren kann.

## Fehler

Fehler kommen als `application/problem+json` (RFC 9457) mit `status`, `title`, `detail` und `instance` (der Verweis auf den Eintrag im Audit). Bei `422` listet `errors[]` jedes ungültige Feld mit `field` und `text`.

| Status | Bedeutung |
|---|---|
| 400 | Die Anfrage ist fehlerhaft, zum Beispiel kein JSON. |
| 401 | Kein, ein ungültiger oder ein abgelaufener Schlüssel. |
| 403 | Benutzer oder Client dürfen die Operation nicht ausführen. |
| 404 | Operation oder Datensatz gibt es nicht oder sind nicht sichtbar. |
| 409 | Konflikt, zum Beispiel ein wiederverwendeter `Idempotency-Key`. |
| 422 | Eingabe oder Geschäftsregel verletzt. |
| 429 | Zu viele Anfragen, siehe `Retry-After`. |

## Rate-Limits

Jede Antwort trägt die Kopfzeilen `RateLimit-Policy` und `RateLimit` mit verbleibenden Anfragen und Sekunden bis zum Zurücksetzen. Wird eine Grenze überschritten, antwortet atrion mit `429` und `Retry-After`. Die Grenzen legst du unter [Rate-Limits](einrichten/rate-limits.md) fest.

## Protokoll

Jeder Aufruf steht im REST-Protokoll und im Audit, mit Client, Operation, Dauer und Ergebnis, siehe [API-Protokoll](einrichten/api-protokolle.md).
