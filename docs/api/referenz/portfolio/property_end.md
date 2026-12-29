---
description: "atrion API property_end (POST /properties/{id}/end): Beendet eine Liegenschaft im Entwurf oder aktiv an einem Tag, mit einem Grund: Ihre Belegung und ihr …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_end

`POST /api/atrion/v1/properties/{id}/end`

Beendet eine Liegenschaft im Entwurf oder aktiv an einem Tag, mit einem Grund: Ihre Belegung und ihr Eigentum enden am selben Tag; ein Ende in der Zukunft ist bis dahin nur erfasst. property.reactivate nimmt das Ende zurück; archiviert wird sie danach. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `property_end` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `property.end` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_end` | date | ja | Letzter Tag der Verwaltung der Liegenschaft. Ein vergangener Tag beendet sie sofort. Bei heute oder einem späteren Tag behält sie bis und mit diesem Tag ihren Status und wird wie gewohnt bewirtschaftet, nur beginnt nach diesem Tag nichts mehr; in der Nacht darauf endet sie. Nochmals angegeben, verschiebt sich der Tag. |
| `hand_over_leases` | boolean |  | True: Die Mietverträge, die dann nach date_end weiterlaufen, gehen an die nächste Bewirtschaftung. Sie enden hier an date_end ohne Kündigung (Mietvertrag: handed_over); Verträge im Entwurf oder mit späterem Beginn werden archiviert. Ohne diese Angabe verhindern solche Verträge das Ende, und die Antwort nennt sie. |
| `reason` | string | ja | Warum es endet, z. B. Verkauf oder Abbruch. |
