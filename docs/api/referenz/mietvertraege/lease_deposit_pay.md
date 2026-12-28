---
description: "atrion API lease_deposit_pay (POST /lease_deposits/{id}/pay): Trägt ein, dass die Mietpartei die Kaution oder einen Teil davon geleistet hat: eine Zahlung, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_pay

`POST /api/atrion/v1/lease_deposits/{id}/pay`

Trägt ein, dass die Mietpartei die Kaution oder einen Teil davon geleistet hat: eine Zahlung, die Garantie oder die Police. Der Status folgt daraus: partly_paid oder paid.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_deposit_pay` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease_deposit.pay` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `amount` | number | ja | Diese Zahlung in CHF, grösser als 0; sie kommt zum bisher Geleisteten hinzu. |
| `date` | date |  | Tag der Zahlung; Standard heute, nie in der Zukunft. |
