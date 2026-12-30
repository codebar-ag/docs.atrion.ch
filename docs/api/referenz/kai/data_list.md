---
description: "atrion API data_list (POST /op/data.list): Die Werte einer Auswahlliste von atrion, z. B. Vertragsarten, Leerstandsgründe oder Verteilschlüssel, mit ihren …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_list

`POST /api/atrion/v1/op/data.list`

Die Werte einer Auswahlliste von atrion, z. B. Vertragsarten, Leerstandsgründe oder Verteilschlüssel, mit ihren Codes und dem, was daraus folgt. Für «Welche Arten gibt es?» und für den Code eines Filters.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `data_list` |
| Recht | atrion User |
| Art | lesend |
| Operation | `data.list` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `list` | string: `management_unit`, `master_industry`, `master_team_role`, `master_mandate_type`, `master_management_scope`, `master_termination_reason`, `master_party_type`, `master_community_type`, `master_membership_role`, `master_membership_end_reason`, `master_gender`, `master_marital_status`, `master_residence_permit`, `master_legal_form`, `master_notification_channel`, `master_communication_type`, `master_address_type`, `master_bank_usage`, `master_relation_type`, `master_relation_end_reason`, `master_property_type`, `master_ownership_form`, `master_unit_type`, `master_ancillary_room_type`, `master_shared_facility`, `master_fit_out_standard`, `master_equipment`, `master_external_number_kind`, `master_mortgage_type`, `master_allocation_key`, `master_rent_component`, `master_ancillary_cost`, `master_lease_type`, `master_lease_termination_reason`, `master_guarantee_end_reason`, `master_unit_usage`, `master_floor`, `master_vacancy_reason` | ja | Welche Liste. |
| `text` | string |  | Nur Werte, deren Name das enthält. |
