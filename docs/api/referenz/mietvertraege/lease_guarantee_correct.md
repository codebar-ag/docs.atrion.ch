---
description: "atrion API lease_guarantee_correct (POST /lease_guarantees/{id}/correct): Korrigiert Betrag, Daten, Beendigungsgrund oder Notiz einer falsch erfassten …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_guarantee_correct

`POST /api/atrion/v1/lease_guarantees/{id}/correct`

Korrigiert Betrag, Daten, Beendigungsgrund oder Notiz einer falsch erfassten Bürgschaft, mit einer Pflichtnotiz. Für eine andere Bürgin oder einen anderen Bürgen diese beenden und eine neue anlegen.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_guarantee_correct` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease_guarantee.correct` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `amount` | number |  | Korrigierter Betrag in CHF; 0, wenn kein Betrag vereinbart ist. |
| `correction_note` | string | ja | Warum korrigiert wird. |
| `date_end` | date oder null |  | Korrigierter letzter Tag; null öffnet ihn wieder. |
| `date_start` | date |  | Korrigierter erster Tag. |
| `end_reason` | Wert: Id oder Code (`agreed`, `lease_ended`, `replaced`, `released`, `death`, `other`) oder null |  | Korrigierter Grund des Endes. |
| `note` | string oder null |  | Korrigierte Bemerkung; null entfernt sie. |
