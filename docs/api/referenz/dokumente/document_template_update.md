---
description: "atrion API document_template_update (PATCH /document_templates/{id}): Ändert Felder der Dokumentvorlage."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_update

`PATCH /api/atrion/v1/document_templates/{id}`

Ändert Felder der Dokumentvorlage. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_template_update` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `document_template.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `body_de` | string |  | Deutscher Text als HTML. Platzhalter: <span class="o_atrion_placeholder" data-oe-expression="KEY"></span>; Abschnitt, der nur erscheint, wenn KEY einen Wert hat oder zutrifft: <div class="o_atrion_section" data-oe-expression="KEY">…</div>. Schlüssel: document_template.placeholders. |
| `body_en` | string |  | Englischer Text als HTML; ohne ihn gilt der deutsche. |
| `body_fr` | string |  | Französischer Text als HTML; ohne ihn gilt der deutsche. |
| `body_it` | string |  | Italienischer Text als HTML; ohne ihn gilt der deutsche. |
| `document_type` | Wert: Id oder Code (`rental_contract`, `initial_rent_form`, `rent_change`, `termination`, `handover_protocol`, `house_rules`, `management_contract`, `power_of_attorney`, `service_contract`, `insurance`, `work_report`, `quote`, `invoice`, `statement`, `bank_document`, `tax`, `meeting_minutes`, `regulations`, `land_register`, `plan`, `permit`, `certificate`, `photo`, `correspondence`, `other`, `data_report`) |  | Art der Dokumente, die daraus entstehen. |
| `enclosures` | Liste von Wert: Id oder Code |  | Beilagen, die dem Text folgen: Ids von document_enclosure. Der Text nennt sie mit dem Platzhalter document.enclosures. |
| `layout` | string: `letter`, `contract`, `list` |  | Layout: letter (Brief), contract (Vertrag) oder list (Liste). |
| `lease_types` | Liste von Wert: Id oder Code (`residential`, `commercial`, `parking`, `ancillary`, `agricultural`) |  | Bei einer Vorlage für Mietverträge: die Vertragsarten, für die sie angeboten wird, als Id oder Code; leer: alle. |
| `model` | string: `atrion.mandate`, `atrion.property`, `atrion.unit`, `atrion.lease`, `atrion.party` |  | Art des Datensatzes, der sie füllt; nach der Freigabe fest. |
| `name` | string |  | Name der Vorlage. |
| `subject_de` | string |  | Titel auf Deutsch; ohne ihn der Name. |
| `subject_en` | string |  | Titel auf Englisch; ohne ihn der Name. |
| `subject_fr` | string |  | Titel auf Französisch; ohne ihn der Name. |
| `subject_it` | string |  | Titel auf Italienisch; ohne ihn der Name. |
