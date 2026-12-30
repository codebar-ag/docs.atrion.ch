---
description: "atrion API lease_update (PATCH /leases/{id}): Ändert Felder des Mietvertrags."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_update

`PATCH /api/atrion/v1/leases/{id}`

Ändert Felder des Mietvertrags. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_update` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `agreements` | string |  | Besondere Vereinbarungen (HTML). |
| `correspondence_contact` | Wert: Id oder Code |  | Mit correspondence_to contact: Id des Kontakts. Er gilt für die Mietpartei, für die er angegeben wurde. |
| `correspondence_to` | string: `party`, `unit`, `contact` |  | Wohin Briefe gehen: party (Adresse der Mietpartei, Standard), unit (Adresse der Liegenschaft, vom Beginn bis zum Ende des Vertrags; davor und danach die Adresse der Mietpartei) oder contact. |
| `date_fixed_end` | date |  | Befristet bis; null: unbefristet. |
| `date_signed` | date |  | Wann der Mietvertrag unterzeichnet wurde. |
| `date_start` | date |  | Erster Tag des Mietvertrags. |
| `family_home` | boolean |  | Wohnung einer Familie: Eine Kündigung braucht die Zustimmung beider Ehegatten oder Partner. |
| `furnished_room` | boolean |  | Ein möbliertes Zimmer, das allein vermietet ist: zwei Wochen Kündigungsfrist genügen (Art. 266e OR). |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `index_clause` | boolean |  | Indexmiete: Der Mietzins folgt dem Landesindex der Konsumentenpreise (Art. 269b OR). Der Indexstand, auf dem er beruht, steht im Mietzins (index_month, index_base_month, index_value). False entfernt die Klausel mit ihren Bedingungen. |
| `index_clause_below` | boolean |  | Ob der Mietzins unter den ersten sinken darf. |
| `index_clause_flat_rates` | boolean |  | Ob auch die Pauschalen der Nebenkosten dem Index folgen. |
| `index_clause_interval` | integer |  | Mindestzahl Monate zwischen zwei Anpassungen; 0: nichts vereinbart. |
| `index_clause_max_rent` | number |  | Höchster Nettomietzins pro Monat in CHF; 0: nichts vereinbart. |
| `index_clause_month` | integer |  | Monat des Jahres, in dem der Mietzins angepasst wird, 1 bis 12; 0: jeder Monat. |
| `index_clause_notice` | integer |  | Wie lange im Voraus eine Anpassung mitgeteilt wird, in index_clause_notice_unit; 0: nichts vereinbart. |
| `index_clause_notice_unit` | string: `days`, `months` |  | Einheit von index_clause_notice: Tage oder Monate; ohne Angabe Monate. |
| `index_clause_share` | number |  | Überwälzter Anteil der Teuerung in Prozent, höchstens 100; ohne Angabe 100 bei einer neuen Klausel. |
| `index_clause_threshold` | number |  | Punkte, um die sich der Index ändern muss, bevor der Mietzins angepasst wird; 0: nichts vereinbart. |
| `initial_form_first_letting` | boolean |  | Das Objekt war noch nie vermietet: Es gibt keinen bisherigen Mietzins. |
| `initial_form_improvements` | boolean |  | Der Mietzins steigt wegen wertvermehrender Verbesserungen. |
| `initial_form_increase_reason` | string |  | Pflicht, wenn der Anfangsmietzins höher ist als der bisherige, und bei einer Erstvermietung. In der Sprache des Formulars. |
| `initial_form_previous_advance` | number |  | Bisherige Nebenkosten akonto in CHF pro Monat. Gilt nur, solange atrion keinen Mietzins eines früheren Mietvertrags hat. |
| `initial_form_previous_cost_level` | date |  | Tag, bis zu dem Kostensteigerungen im bisherigen Mietzins ausgeglichen sind. Gilt nur, solange atrion keinen Mietzins eines früheren Mietvertrags hat. |
| `initial_form_previous_flat` | number |  | Bisherige Nebenkosten pauschal in CHF pro Monat. Gilt nur, solange atrion keinen Mietzins eines früheren Mietvertrags hat. |
| `initial_form_previous_index` | Wert: Id oder Code |  | Konsumentenpreisindex des bisherigen Mietzinses: Id von price_index. Gilt nur, solange atrion keinen Mietzins eines früheren Mietvertrags hat. |
| `initial_form_previous_net` | number |  | Bisherige Nettomiete in CHF pro Monat; 0: nicht bekannt. Gilt nur, solange atrion keinen Mietzins eines früheren Mietvertrags hat. |
| `initial_form_previous_rate` | number |  | Referenzzinssatz des bisherigen Mietzinses in Prozent; 0: nicht bekannt. Gilt nur, solange atrion keinen Mietzins eines früheren Mietvertrags hat. |
| `initial_form_previous_since` | date |  | Erster Tag des bisherigen Mietzinses. Gilt nur, solange atrion keinen Mietzins eines früheren Mietvertrags hat. |
| `initial_form_previous_until` | date |  | Letzter Tag des bisherigen Mietzinses; Standard der Tag vor dem Mietvertrag. Gilt nur, solange atrion keinen Mietzins eines früheren Mietvertrags hat. |
| `initial_form_reservations` | string |  | Für spätere Erhöhungen, aus dem früheren Vertrag oder der letzten Anpassung. |
| `initial_form_subsidies` | string: `no`, `yes` |  | Nur wenn der Mietzins wegen wertvermehrender Verbesserungen steigt: ob öffentliche Förderbeiträge flossen. |
| `invoice_contact` | Wert: Id oder Code |  | Mit invoice_to contact: Id des Kontakts. |
| `invoice_to` | string: `party`, `unit`, `contact` |  | Wohin Rechnungen gehen: party (Rechnungsadresse der Mietpartei, sonst wohin die Briefe gehen, Standard), unit oder contact. |
| `joint_liability` | boolean |  | Ob die Mitglieder einer Gemeinschaft (Paar, Wohngemeinschaft) je für den ganzen Mietzins haften; Standard true. |
| `main_lease` | Wert: Id oder Code |  | Der Mietvertrag, zu dem dieser gehört, z. B. jener der Wohnung bei einem Parkplatz: seine Id. Gleiches Mandat und gleiche Mietpartei; ohne Angabe wird die Mietpartei von ihm übernommen. |
| `min_end_landlord` | date |  | Mindestdauer: der früheste Tag, auf den die Vermieterschaft den Vertrag beenden kann. |
| `min_end_tenant` | date |  | Mindestdauer: der früheste Tag, auf den die Mietpartei den Vertrag beenden kann. |
| `note` | string |  | Interne Notiz. |
| `notice_dates` | Liste von string |  | Tage des Jahres, auf die der Vertrag kündbar ist, MM-TT, z. B. 03-31; null: jedes Monatsende. |
| `notice_months` | integer |  | Kündigungsfrist in Monaten; von der Vertragsart vorgeschlagen. |
| `notice_weeks` | integer |  | Kündigungsfrist in Wochen statt in Monaten. |
| `option_count` | integer |  | Wie oft sie ausgeübt werden kann; 0: nicht angegeben. |
| `option_date` | date |  | Der Tag, ab dem die Option den Mietvertrag verlängert. |
| `option_kind` | string: `real`, `not_real` |  | Option der Mietpartei, den Mietvertrag zu verlängern: real (echte Option, zu den bekannten Bedingungen) oder not_real (unechte Option, die Bedingungen werden dann vereinbart); null: keine, was ihre Bedingungen entfernt. |
| `option_months` | integer |  | Monate, um die die Option den Mietvertrag jeweils verlängert; 0: nicht angegeben. |
| `option_until` | date |  | Letzter Tag, an dem die Mietpartei die Option ausüben kann. |
| `persons` | integer |  | Anzahl Personen. |
| `previous_tenant_number` | string |  | Nummer der Mietpartei im bisherigen System, nur für die Suche. |
| `purpose` | string |  | Gebrauchszweck. |
| `reason` | string |  | Warum die Stammdaten ändern. Pflicht, sobald der Datensatz kein Entwurf mehr ist und eines davon ändert: date_start, joint_liability, type, unit, vat_option_end, vat_option_start. Gespeichert nur, wenn sich eines davon ändert. |
| `separately_terminable` | boolean |  | Ob ein verknüpfter Vertrag ohne seinen Hauptvertrag enden kann. |
| `tenant` | object |  | Die Mietpartei: genau eines von party (eine bestehende über die Id oder die Daten einer neuen Person, Firma oder Gemeinschaft) und contact, der für seine eigene Partei als Person oder Firma steht (gefunden oder angelegt). Darf im Entwurf fehlen; nach der Aktivierung wechselt die Mietpartei mit lease.change_tenant. |
| `tenant.contact` | object |  | Ein bestehender Kontakt (Id) oder die Daten eines neuen. |
| `tenant.contact.allow_duplicate` | boolean |  | Auch anlegen, wenn ein Kontakt mit demselben Namen besteht. |
| `tenant.contact.city` | string |  | Ort. |
| `tenant.contact.first_name` | string |  | Vorname einer Person. |
| `tenant.contact.gender` | Wert: Id oder Code (`male`, `female`, `other`) |  | Geschlecht einer Person: Id oder Code. |
| `tenant.contact.house_number` | string |  | Hausnummer. |
| `tenant.contact.id` | uuid |  | Id eines bestehenden Kontakts; weglassen, um einen anzulegen. |
| `tenant.contact.is_company` | boolean |  | True für eine Firma. |
| `tenant.contact.lang` | string |  | Korrespondenzsprache, z. B. de_CH. |
| `tenant.contact.last_name` | string |  | Nachname einer Person. |
| `tenant.contact.name` | string |  | Name einer Firma oder der volle Name einer Person. |
| `tenant.contact.street` | string |  | Strasse. |
| `tenant.contact.zip` | string |  | Postleitzahl. 4 Ziffern in der Schweiz und in Liechtenstein, sonst höchstens 10 Buchstaben und Ziffern, ohne Leerzeichen und Bindestriche gezählt. |
| `tenant.party` | object |  | Eine bestehende Partei (Id) oder die Daten einer neuen. |
| `tenant.party.allow_duplicate` | boolean |  | Auch anlegen, wenn eine Gemeinschaft mit denselben Mitgliedern besteht. |
| `tenant.party.community_type` | Wert: Id oder Code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Art einer neuen Gemeinschaft: Id oder Code. |
| `tenant.party.contact` | Wert: Id oder Code |  | Für die Art Person oder Firma: der bestehende Kontakt. |
| `tenant.party.date_start` | date oder null |  | Bei der Art Einzelperson oder Firma: der Tag, ab dem sie ihr eigenes Mitglied ist; null, auch der Standard: Niemand weiss es, es gilt für jeden Tag. |
| `tenant.party.id` | uuid |  | Id einer bestehenden Partei; weglassen, um eine anzulegen. |
| `tenant.party.lang` | string |  | Korrespondenzsprache, z. B. de_CH. |
| `tenant.party.members` | Liste von object |  | Mitglieder einer neuen Gemeinschaft. |
| `tenant.party.name` | string |  | Name; bei einer Gemeinschaft aus den Mitgliedern gebildet, wenn weggelassen. |
| `tenant.party.type` | Wert: Id oder Code (`individual`, `company`, `community`) |  | Art einer neuen Partei: Id oder Code. |
| `type` | Wert: Id oder Code (`residential`, `commercial`, `parking`, `ancillary`, `agricultural`) |  | Vertragsart: Id oder Code von atrion.master.lease.type; ohne Angabe aus Art und Nutzung des Objekts vorgeschlagen. |
| `unit` | Wert: Id oder Code |  | Das eine vermietete Objekt: seine Id. Eine Wohnung und ihr Parkplatz sind zwei Mietverträge. |
| `vat_option_end` | date |  | Für die MWST optiert bis zu diesem Tag; leer, solange sie dauert. Sie endet auf jeden Fall mit dem Mietvertrag und mit der Option der Liegenschaft. |
| `vat_option_start` | date |  | Für die MWST optiert ab diesem Tag (Art. 22 MWSTG); null: nicht optiert. Ohne Angabe bei einem neuen Vertrag: sein Beginn, wenn die Liegenschaft an diesem Tag optiert ist. Nur solange die Liegenschaft optiert ist; nie bei einem Wohnmietvertrag oder dem, was dazugehört. |
