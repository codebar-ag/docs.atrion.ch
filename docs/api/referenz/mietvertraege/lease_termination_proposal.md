---
description: "atrion API lease_termination_proposal (POST /leases/{id}/termination_proposal): Was die Kündigung eines Mietvertrags braucht, bevor sie erfasst wird: das …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_termination_proposal

`POST /api/atrion/v1/leases/{id}/termination_proposal`

Was die Kündigung eines Mietvertrags braucht, bevor sie erfasst wird: das nächstmögliche Ende ab dem Eingangstag, Kündigungsfrist, Kündigungstermine und Mindestdauer, was das Gesetz verlangt, und die verknüpften Verträge, die mit ihm enden sollten. Speichert nichts.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_termination_proposal` |
| Recht | atrion User |
| Art | lesend |
| Operation | `lease.termination_proposal` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_received` | date |  | Tag des Eingangs; bei einer einvernehmlichen Auflösung der Tag der Vereinbarung. |
| `date_received_partner` | date |  | Familienwohnung, durch die Vermieterschaft gekündigt: Tag des Eingangs bei Ehegattin, Ehegatte, Partnerin oder Partner (Art. 266n OR). |
| `date_sent` | date |  | Tag des Versands; die Kündigungsfrist zählt ab ihm, solange date_received offen ist. |
| `terminated_by` | string: `tenant`, `landlord`, `mutual`, `unknown` | ja | Wer kündigt. unknown nur, wenn der Vertrag schon beendet ist. |
