---
description: "atrion API lease_capture (POST /op/lease.capture): Erfasst einen Mietvertrag in einem Durchgang: ein Vertrag je Objekt, verknüpft mit dem ersten, mit dem …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_capture

`POST /api/atrion/v1/op/lease.capture`

Erfasst einen Mietvertrag in einem Durchgang: ein Vertrag je Objekt, verknüpft mit dem ersten, mit dem ersten Mietzins, der MWST-Option und den Bürgschaften, der Mietpartei und der Kaution. Alles oder nichts wird gespeichert; mit dry_run wird nur geprüft, und alle Fehler kommen mit ihrer Stelle zurück, z. B. leases[1].date_start. Ist ein Objekt beim Beginn vermietet, wird es abgelehnt, mit dem Vertrag, der es vermietet. Mit den Ids von Verträgen im Entwurf fährt es bei diesen fort: Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_capture` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease.capture` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `activate` | boolean |  | Die Mietverträge sofort aktivieren; false: sie bleiben im Entwurf. |
| `deposit` | object |  | Die Kaution, mit den Feldern von lease_deposit.create; eine neue braucht type und amount_agreed. Sie steht beim ersten Vertrag; hat dieser schon eine nicht freigegebene, wird sie geändert, und was weggelassen ist, bleibt, wie es ist. |
| `deposit.account_number` | string |  | IBAN oder Kontonummer; eine IBAN wird geprüft. |
| `deposit.amount_agreed` | number |  | Vereinbarter Betrag in CHF, grösser als 0. Bei Wohnraum betragen alle noch nicht freigegebenen Kautionen zusammen höchstens drei Bruttomietzinse der abgedeckten Verträge (Art. 257e Abs. 2 OR); mehr wird ohne over_limit_reason abgelehnt. Anteilscheine zählen nicht mit. |
| `deposit.amount_paid` | number |  | Bisher geleisteter Betrag in CHF, höchstens der vereinbarte. Eine neue Zahlung mit lease_deposit.pay eintragen. |
| `deposit.covers_linked` | boolean |  | Ob sie auch die anderen hier angegebenen Verträge abdeckt; Standard true bei einer neuen Kaution. |
| `deposit.date_paid` | date |  | Tag der letzten Zahlung oder der Garantie; null, wenn amount_paid an einem Tag geleistet wurde, den niemand kennt, z. B. bei einer übernommenen Kaution. Eine neue Zahlung mit lease_deposit.pay eintragen. |
| `deposit.import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `deposit.import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `deposit.import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `deposit.institution` | Wert: Id oder Code |  | Bank oder Versicherung, eine Partei: ihre Id. |
| `deposit.note` | string |  | Interne Notiz. |
| `deposit.over_limit_reason` | string |  | Warum die Kaution bei Wohnraum über dem Höchstbetrag liegt, z. B. aus einer früheren Vereinbarung oder mit der Liegenschaft übernommen. Damit wird eine solche Kaution gespeichert; jede Kaution, die über dem Höchstbetrag erfasst oder geändert wird, braucht ihren eigenen Grund. Nie für eine neue Vereinbarung. |
| `deposit.policy_number` | string |  | Nummer der Police oder der Garantie. |
| `deposit.reason` | string |  | Warum die Stammdaten ändern. Pflicht, sobald der Datensatz kein Entwurf mehr ist und eines davon ändert: amount_agreed, amount_paid, date_paid, type. Gespeichert nur, wenn sich eines davon ändert. |
| `deposit.type` | string: `cash`, `account`, `guarantee`, `insurance`, `share` |  | Art: cash (Barkaution), account (Kautionskonto), guarantee (Bankgarantie), insurance (Kautionsversicherung) oder share (Anteilschein einer Wohnbaugenossenschaft: Kapital der Genossenschaft, keine Sicherheit). Geld oder Wertpapiere gehören auf eine Bank, auf den Namen der Mietpartei (Art. 257e Abs. 1 OR), auch eine Barkaution. |
| `leases` | Liste von object | ja | Die Mietverträge, einer je Objekt: zuerst der Hauptvertrag, z. B. der Wohnung, dann jene, die dazugehören, z. B. des Parkplatzes. |
| `tenant` | object |  | Die eine Mietpartei all dieser Verträge: genau eines von party, contact und contacts. Darf fehlen, solange sie im Entwurf sind. |
| `tenant.community_type` | Wert: Id oder Code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Art der Gemeinschaft mehrerer Kontakte: Id oder Code, z. B. couple, cohabitation oder flatshare. |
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
| `tenant.contacts` | Liste von object |  | Die Personen, die zusammen mieten, bestehende oder neue. Eine steht für sich; zwei oder mehr werden eine Gemeinschaft der Art community_type oder jene, die sie schon bilden. |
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
