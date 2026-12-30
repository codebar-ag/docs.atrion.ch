---
description: "atrion API mandate_create (POST /mandates): Legt ein Mandat an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_create

`POST /api/atrion/v1/mandates`

Legt ein Mandat an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `mandate.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_end` | date |  | Ende der Bewirtschaftung. Beim Anlegen angegeben, beginnt das Mandat als gekündigt: Es bleibt bis dahin aktiv, und ein vergangenes Datum macht es sofort archivierbar. Braucht termination_reason; nur atrion Administrator. Später nur über mandate.terminate. |
| `date_start` | date |  | Beginn der Bewirtschaftung; Standard heute. Ist das Mandat aktiv, ändert er sich nur mit einem Grund. |
| `fiscal_year_end_month` | string: `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12` |  | Monat, dessen letzter Tag das Geschäftsjahr abschliesst: 1 bis 12, als Text; Standard 12. Ist das Mandat aktiv, ändert er sich nur mit einem Grund. |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Korrespondenzsprache. |
| `legal_owner` | object |  | Wem die Liegenschaft gehört, immer eine Partei: genau eines von party (eine Person, Firma oder Gemeinschaft) und contact, der für seine eigene Personen- oder Firmenpartei steht (gefunden oder angelegt). Eine spätere Änderung wird im Verlauf festgehalten. |
| `legal_owner.contact` | object |  | Ein bestehender Kontakt (Id) oder die Daten eines neuen. |
| `legal_owner.contact.allow_duplicate` | boolean |  | Auch anlegen, wenn ein Kontakt mit demselben Namen besteht. |
| `legal_owner.contact.city` | string |  | Ort. |
| `legal_owner.contact.first_name` | string |  | Vorname einer Person. |
| `legal_owner.contact.gender` | Wert: Id oder Code (`male`, `female`, `other`) |  | Geschlecht einer Person: Id oder Code. |
| `legal_owner.contact.house_number` | string |  | Hausnummer. |
| `legal_owner.contact.id` | uuid |  | Id eines bestehenden Kontakts; weglassen, um einen anzulegen. |
| `legal_owner.contact.is_company` | boolean |  | True für eine Firma. |
| `legal_owner.contact.lang` | string |  | Korrespondenzsprache, z. B. de_CH. |
| `legal_owner.contact.last_name` | string |  | Nachname einer Person. |
| `legal_owner.contact.name` | string |  | Name einer Firma oder der volle Name einer Person. |
| `legal_owner.contact.street` | string |  | Strasse. |
| `legal_owner.contact.zip` | string |  | Postleitzahl. 4 Ziffern in der Schweiz und in Liechtenstein, sonst höchstens 10 Buchstaben und Ziffern, ohne Leerzeichen und Bindestriche gezählt. |
| `legal_owner.party` | object |  | Eine bestehende Partei (Id) oder die Daten einer neuen. |
| `legal_owner.party.allow_duplicate` | boolean |  | Auch anlegen, wenn eine Gemeinschaft mit denselben Mitgliedern besteht. |
| `legal_owner.party.community_type` | Wert: Id oder Code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Art einer neuen Gemeinschaft: Id oder Code. |
| `legal_owner.party.contact` | Wert: Id oder Code |  | Für die Art Person oder Firma: der bestehende Kontakt. |
| `legal_owner.party.date_start` | date oder null |  | Bei der Art Einzelperson oder Firma: der Tag, ab dem sie ihr eigenes Mitglied ist; null, auch der Standard: Niemand weiss es, es gilt für jeden Tag. |
| `legal_owner.party.id` | uuid |  | Id einer bestehenden Partei; weglassen, um eine anzulegen. |
| `legal_owner.party.lang` | string |  | Korrespondenzsprache, z. B. de_CH. |
| `legal_owner.party.members` | Liste von object |  | Mitglieder einer neuen Gemeinschaft. |
| `legal_owner.party.name` | string |  | Name; bei einer Gemeinschaft aus den Mitgliedern gebildet, wenn weggelassen. |
| `legal_owner.party.type` | Wert: Id oder Code (`individual`, `company`, `community`) |  | Art einer neuen Partei: Id oder Code. |
| `management_scope` | Wert: Id oder Code (`full`, `administrative`, `technical`) |  | Verwaltungsart: Id oder Code von atrion.master.management.scope; Standard full. |
| `management_unit` | Wert: Id oder Code |  | Verwaltung: Id oder Code von atrion.management.unit. Pflicht, wenn mehr als eine aktiv ist; Standard: die einzige aktive. |
| `number` | string |  | Mandatsnummer, z. B. 1001; aus der Nummernfolge vorgeschlagen, wenn weggelassen. Ändert nur im Entwurf. |
| `retention_years` | integer |  | Wie viele Jahre seine Dokumente nach dem Ende mindestens aufbewahrt werden; 10 oder mehr, Standard 10. |
| `teams` | Liste von Wert: Id oder Code |  | Teams, die das Mandat betreuen, neben denen seiner Verwaltung; ihre Mitglieder sehen es. Die ganze Liste der Ids; einzeln: team.attach und team.detach. |
| `termination_reason` | Wert: Id oder Code (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) |  | Warum das Mandat endet: Id oder Code von atrion.master.termination.reason; beim Anlegen nur zusammen mit date_end. |
| `type` | Wert: Id oder Code (`rental`, `condominium`, `cooperative`) | ja | Mandatsart: Id oder Code von atrion.master.mandate.type; änderbar nur im Entwurf. |
| `vat_liable` | boolean |  | Die Buchhaltung des Mandats ist für die Mehrwertsteuer registriert (mit vat_number). |
| `vat_liable_start` | date |  | Ab diesem Tag mehrwertsteuerpflichtig; braucht vat_liable. |
| `vat_number` | string |  | MWST-Nummer der Mandatsfirma. |
| `vat_option` | boolean |  | Standard für neue Liegenschaften: ab Beginn ihrer Verwaltung für die Mehrwertsteuer optiert. |
| `vat_period` | string: `month`, `quarter`, `half_year`, `year` |  | Wie oft die MWST-Abrechnung fällig ist: month, quarter (Standard), half_year oder year. |
