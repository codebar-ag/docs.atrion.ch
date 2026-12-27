---
description: "atrion API lease_guarantee_correct (POST /lease_guarantees/{id}/correct): Korrigiert Betrag, Daten oder Bemerkung einer falsch erfassten Bürgschaft, mit …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_guarantee_correct

`POST /api/atrion/v1/lease_guarantees/{id}/correct`

Korrigiert Betrag, Daten oder Bemerkung einer falsch erfassten Bürgschaft, mit einem Vermerk, der Pflicht ist. Für eine andere Bürgin oder einen anderen Bürgen diese beenden und eine neue anlegen.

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
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `amount` | number |  | Korrigierter Betrag in CHF; 0, wenn kein Betrag vereinbart ist. |
| `date_start` | date |  | Korrigierter erster Tag. |
| `date_end` | date oder null |  | Korrigierter letzter Tag; null öffnet ihn wieder. |
| `note` | string oder null |  | Korrigierte Bemerkung; null entfernt sie. |
| `correction_note` | string | ja | Warum korrigiert wird. |
