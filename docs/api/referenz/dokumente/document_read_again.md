---
description: "atrion API document_read_again (POST /documents/{id}/read_again): Liest den Text eines Dokuments neu, innert Minuten im Hintergrund, z. B. nachdem der …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_read_again

`POST /api/atrion/v1/documents/{id}/read_again`

Liest den Text eines Dokuments neu, innert Minuten im Hintergrund, z. B. nachdem der KI-Provider für Scans ausgefallen war oder das Erkennen von Scans eingeschaltet wurde. Bis dahin bleibt der bisherige Text. Abgelehnt bei Dateien, deren Text atrion nicht selbst liest, etwa aus Word oder Excel.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_read_again` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `document.read_again` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
