---
description: "atrion API lease_file_initial_form (POST /leases/{id}/file_initial_form): Füllt das amtliche Formular für den Anfangsmietzins aus (Art. 270 Abs. 2 OR), das …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_file_initial_form

`POST /api/atrion/v1/leases/{id}/file_initial_form`

Füllt das amtliche Formular für den Anfangsmietzins aus (Art. 270 Abs. 2 OR), das am Tag der Unterzeichnung gilt, und legt es beim Mietvertrag und seiner Mietpartei ab. Abgelehnt mit allem, was fehlt; nie nur teilweise ausgefüllt. Es muss noch unterschrieben und übergeben werden (lease.hand_over_initial_form).

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_file_initial_form` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease.file_initial_form` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `language` | string: `de`, `fr` |  | Sprache des Formulars, wo der Kanton mehrere hat; Standard die erste. |
