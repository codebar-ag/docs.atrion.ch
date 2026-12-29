---
description: "atrion API mandate_terminate (POST /mandates/{id}/terminate): Kündigt ein aktives Mandat auf date_end, den letzten Tag seiner Verwaltung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_terminate

`POST /api/atrion/v1/mandates/{id}/terminate`

Kündigt ein aktives Mandat auf date_end, den letzten Tag seiner Verwaltung. Keine Liegenschaft bleibt darin verwaltet: Beende sie zuerst oder mit end_properties. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_terminate` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `mandate.terminate` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_end` | date | ja | Letzter Tag der Verwaltung. |
| `end_properties` | boolean |  | True: Die Liegenschaften, die noch im Entwurf oder aktiv sind, enden mit dem Mandat an date_end. Ohne diese Angabe wird ein Mandat mit solchen Liegenschaften abgelehnt, und die Antwort nennt sie. |
| `hand_over_leases` | boolean |  | Mit end_properties, wie bei property.end: true übergibt die weiterlaufenden Mietverträge an die nächste Bewirtschaftung; ohne diese Angabe verhindern sie die Kündigung. |
| `termination_date` | date | ja | Tag, an dem gekündigt wurde. |
| `termination_reason` | Wert: Id oder Code (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) | ja | Warum das Mandat endet: Id oder Code; unknown für importierte Altdaten. |
