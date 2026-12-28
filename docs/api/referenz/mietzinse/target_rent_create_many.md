---
description: "atrion API target_rent_create_many (POST /op/target_rent.create_many): Legt bis zu 500 Soll-Mietzinse auf einmal an, alle oder keinen, z. B. jene einer …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_create_many

`POST /api/atrion/v1/op/target_rent.create_many`

Legt bis zu 500 Soll-Mietzinse auf einmal an, alle oder keinen, z. B. jene einer Liegenschaft oder einer Übernahme aus einem anderen System. Jeder Fehler nennt das Objekt und das Feld, z. B. rents[3].components[0].amount; mit dry_run wird nur geprüft, und alle Fehler kommen zurück. Aus Rimo: nettoneu ist die Komponente net, nkneu advance_ancillary; bei onlybtoneu ist btoneu net.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `target_rent_create_many` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `target_rent.create_many` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `rents` | Liste von object | ja | Bis zu 500 Soll-Mietzinse, jeder wie bei target_rent.create. |
