---
description: "atrion API unit_ownership_create (POST /unit_ownerships): Legt einen Eigentümer eines Objekts an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_ownership_create

`POST /api/atrion/v1/unit_ownerships`

Legt einen Eigentümer eines Objekts an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `unit_ownership_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `unit_ownership.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_start` | date |  | Eigentümer ab; Standard heute. |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `note` | string |  | Hinweis. |
| `owner` | object | ja | Wer Eigentümer ist: genau eines von party (eine bestehende über die Id oder die Daten einer neuen Person, Firma oder Gemeinschaft) und contact, der für seine eigene Personen- oder Firmenpartei steht (gefunden oder angelegt). |
| `owner.contact` | object |  | Ein bestehender Kontakt (Id) oder die Daten eines neuen. |
| `owner.contact.allow_duplicate` | boolean |  | Auch anlegen, wenn ein Kontakt mit demselben Namen besteht. |
| `owner.contact.city` | string |  | Ort. |
| `owner.contact.first_name` | string |  | Vorname einer Person. |
| `owner.contact.gender` | Wert: Id oder Code (`male`, `female`, `other`) |  | Geschlecht einer Person: Id oder Code. |
| `owner.contact.house_number` | string |  | Hausnummer. |
| `owner.contact.id` | uuid |  | Id eines bestehenden Kontakts; weglassen, um einen anzulegen. |
| `owner.contact.is_company` | boolean |  | True für eine Firma. |
| `owner.contact.lang` | string |  | Korrespondenzsprache, z. B. de_CH. |
| `owner.contact.last_name` | string |  | Nachname einer Person. |
| `owner.contact.name` | string |  | Name einer Firma oder der volle Name einer Person. |
| `owner.contact.street` | string |  | Strasse. |
| `owner.contact.zip` | string |  | Postleitzahl. 4 Ziffern in der Schweiz und in Liechtenstein, sonst höchstens 10 Buchstaben und Ziffern, ohne Leerzeichen und Bindestriche gezählt. |
| `owner.party` | object |  | Eine bestehende Partei (Id) oder die Daten einer neuen. |
| `owner.party.allow_duplicate` | boolean |  | Auch anlegen, wenn eine Gemeinschaft mit denselben Mitgliedern besteht. |
| `owner.party.community_type` | Wert: Id oder Code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Art einer neuen Gemeinschaft: Id oder Code. |
| `owner.party.contact` | Wert: Id oder Code |  | Für die Art Person oder Firma: der bestehende Kontakt. |
| `owner.party.date_start` | date oder null |  | Bei der Art Einzelperson oder Firma: der Tag, ab dem sie ihr eigenes Mitglied ist; null, auch der Standard: Niemand weiss es, es gilt für jeden Tag. |
| `owner.party.id` | uuid |  | Id einer bestehenden Partei; weglassen, um eine anzulegen. |
| `owner.party.lang` | string |  | Korrespondenzsprache, z. B. de_CH. |
| `owner.party.members` | Liste von object |  | Mitglieder einer neuen Gemeinschaft. |
| `owner.party.name` | string |  | Name; bei einer Gemeinschaft aus den Mitgliedern gebildet, wenn weggelassen. |
| `owner.party.type` | Wert: Id oder Code (`individual`, `company`, `community`) |  | Art einer neuen Partei: Id oder Code. |
| `owner_occupied` | boolean |  | Der Eigentümer wohnt selbst im Objekt; false, wenn es an andere vermietet ist. |
| `share` | object |  | Anteil als Bruch wie im Grundbuch, z. B. ein Parkplatz zu 1/12; Standard 1/1. An jedem Tag ergeben die Anteile eines Objekts zusammen höchstens das Ganze. |
| `share.denominator` | integer | ja | Untere Zahl, z. B. 3. |
| `share.numerator` | integer | ja | Obere Zahl, z. B. 1. |
| `unit` | Wert: Id oder Code | ja | Objekt im Eigentum: seine Id; ein Objekt einer Liegenschaft, deren Mandat von der Art Stockwerkeigentum ist. |
