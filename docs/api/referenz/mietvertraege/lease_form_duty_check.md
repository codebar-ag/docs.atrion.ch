---
description: "atrion API lease_form_duty_check (POST /op/lease_form_duty.check): Sagt, ob ein an einem Tag unterzeichneter Mietvertrag dieses Objekts das amtliche …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_form_duty_check

`POST /api/atrion/v1/op/lease_form_duty.check`

Sagt, ob ein an einem Tag unterzeichneter Mietvertrag dieses Objekts das amtliche Formular für den Anfangsmietzins braucht (Art. 270 Abs. 2 OR), und welches Formular das gültige ist. Ändert nichts.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_form_duty_check` |
| Recht | atrion User |
| Art | lesend |
| Operation | `lease_form_duty.check` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_signed` | date |  | Tag der Unterzeichnung des Mietvertrags; Standard heute. Er entscheidet, nicht der Beginn. |
| `unit` | uuid | ja | Objekt: seine Id. |
