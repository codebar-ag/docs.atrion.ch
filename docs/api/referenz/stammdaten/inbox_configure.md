---
description: "atrion API inbox_configure (POST /op/inbox.configure): Ändert die E-Mail-Adresse des Eingangs und wessen E-Mails er annimmt."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_configure

`POST /api/atrion/v1/op/inbox.configure`

Ändert die E-Mail-Adresse des Eingangs und wessen E-Mails er annimmt. Was fehlt, bleibt, wie es ist. Nur wer die Einstellungen von Odoo verwaltet.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `inbox_configure` |
| Recht | base.group_system |
| Art | schreibend |
| Operation | `inbox.configure` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `accept` | string: `everyone`, `partners`, `employees` |  | Wessen E-Mails er annimmt; «employees» nur mit der App Personal von Odoo. |
| `address` | string oder null |  | Der Teil vor dem @, z. B. dokumente; null: Der Eingang nimmt keine E-Mails an. |
