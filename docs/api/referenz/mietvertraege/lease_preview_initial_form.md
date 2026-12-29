---
description: "atrion API lease_preview_initial_form (POST /leases/{id}/preview_initial_form): Füllt das amtliche Formular für den Anfangsmietzins eines Mietvertrags aus …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_preview_initial_form

`POST /api/atrion/v1/leases/{id}/preview_initial_form`

Füllt das amtliche Formular für den Anfangsmietzins eines Mietvertrags aus und gibt das PDF zurück oder alles, was fehlt. Speichert nichts; lease.file_initial_form legt es ab.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_preview_initial_form` |
| Recht | atrion User |
| Art | lesend |
| Operation | `lease.preview_initial_form` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `language` | string: `de`, `fr` |  | Sprache des Formulars, wo der Kanton mehrere hat; Standard die erste. |
