---
description: "atrion API inbox_entry_update (PATCH /inbox_entries/{id}): Ändert Felder des Eintrags des Eingangs."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_update

`PATCH /api/atrion/v1/inbox_entries/{id}`

Ändert Felder des Eintrags des Eingangs. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `inbox_entry_update` |
| Recht | atrion_inbox.group_inbox |
| Art | schreibend |
| Operation | `inbox_entry.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `building` | Wert: Id oder Code |  | Gebäude; Liegenschaft und Mandat ergeben sich daraus. |
| `date` | date |  | Datum des Dokuments. |
| `document_type` | Wert: Id oder Code (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) |  | Dokumentart: Id oder Code von atrion.document.type, z. B. termination. |
| `mandate` | Wert: Id oder Code |  | Mandat. |
| `name` | string |  | Dateiname mit Endung. Beim Ändern lässt null atrion den Namen neu bilden. |
| `new_version_of` | Wert: Id oder Code |  | Dokument, von dem diese Datei eine neue Fassung ist: Sie wird dort abgelegt und braucht nichts weiter. |
| `party` | Wert: Id oder Code |  | Partei, zu der das Dokument gehört, z. B. die Mieterschaft. |
| `property` | Wert: Id oder Code |  | Liegenschaft; ihr Mandat ergibt sich daraus. |
| `scope` | string: `mandate`, `property` |  | property oder mandate: Das Dokument betrifft das Ganze, obwohl seine Art sonst ein Objekt braucht. |
| `sender` | Wert: Id oder Code |  | Partei, die das Dokument geschickt hat. |
| `unit` | Wert: Id oder Code |  | Objekt; Gebäude, Liegenschaft und Mandat ergeben sich daraus. |
| `valid_until` | date |  | Letzter Tag, an dem das Dokument gilt. |
