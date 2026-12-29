---
description: "atrion API unit_ownership_end (POST /unit_ownerships/{id}/end): Wechselt den Eigentümer eines Objekts im Stockwerkeigentum: beendet das Eigentum an einem …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_ownership_end

`POST /api/atrion/v1/unit_ownerships/{id}/end`

Wechselt den Eigentümer eines Objekts im Stockwerkeigentum: beendet das Eigentum an einem Tag mit einem Grund, optional mit der Nachfolge ab dem Folgetag. Es bleibt im Verlauf; die Mitglieder der Stockwerkeigentümergemeinschaft folgen.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `unit_ownership_end` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `unit_ownership.end` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_end` | date | ja | Letzter Tag des Eigentums. |
| `end_reason` | Wert: Id oder Code (`sale`, `death`, `divorce`, `left`, `other`) | ja | Warum es endet: Id oder Code, z. B. Verkauf oder Tod. |
| `successor` | object |  | Käufer oder Erben, Eigentümer ab dem Tag nach date_end, im selben Schritt. |
| `successor.owner` | object | ja | Wer ab dem Folgetag Eigentümer ist, angegeben wie bei unit_ownership.create. |
| `successor.owner.contact` | object |  | Ein bestehender Kontakt (Id) oder die Daten eines neuen. |
| `successor.owner.contact.allow_duplicate` | boolean |  | Auch anlegen, wenn ein Kontakt mit demselben Namen besteht. |
| `successor.owner.contact.city` | string |  | Ort. |
| `successor.owner.contact.first_name` | string |  | Vorname einer Person. |
| `successor.owner.contact.gender` | Wert: Id oder Code (`male`, `female`, `other`) |  | Geschlecht einer Person: Id oder Code. |
| `successor.owner.contact.house_number` | string |  | Hausnummer. |
| `successor.owner.contact.id` | uuid |  | Id eines bestehenden Kontakts; weglassen, um einen anzulegen. |
| `successor.owner.contact.is_company` | boolean |  | True für eine Firma. |
| `successor.owner.contact.lang` | string |  | Korrespondenzsprache, z. B. de_CH. |
| `successor.owner.contact.last_name` | string |  | Nachname einer Person. |
| `successor.owner.contact.name` | string |  | Name einer Firma oder der volle Name einer Person. |
| `successor.owner.contact.street` | string |  | Strasse. |
| `successor.owner.contact.zip` | string |  | Postleitzahl. 4 Ziffern in der Schweiz und in Liechtenstein, sonst höchstens 10 Buchstaben und Ziffern, ohne Leerzeichen und Bindestriche gezählt. |
| `successor.owner.party` | object |  | Eine bestehende Partei (Id) oder die Daten einer neuen. |
| `successor.owner.party.allow_duplicate` | boolean |  | Auch anlegen, wenn eine Gemeinschaft mit denselben Mitgliedern besteht. |
| `successor.owner.party.community_type` | Wert: Id oder Code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Art einer neuen Gemeinschaft: Id oder Code. |
| `successor.owner.party.contact` | Wert: Id oder Code |  | Für die Art Person oder Firma: der bestehende Kontakt. |
| `successor.owner.party.date_start` | date oder null |  | Bei der Art Einzelperson oder Firma: der Tag, ab dem sie ihr eigenes Mitglied ist; null, auch der Standard: Niemand weiss es, es gilt für jeden Tag. |
| `successor.owner.party.id` | uuid |  | Id einer bestehenden Partei; weglassen, um eine anzulegen. |
| `successor.owner.party.lang` | string |  | Korrespondenzsprache, z. B. de_CH. |
| `successor.owner.party.members` | Liste von object |  | Mitglieder einer neuen Gemeinschaft. |
| `successor.owner.party.name` | string |  | Name; bei einer Gemeinschaft aus den Mitgliedern gebildet, wenn weggelassen. |
| `successor.owner.party.type` | Wert: Id oder Code (`individual`, `company`, `community`) |  | Art einer neuen Partei: Id oder Code. |
| `successor.owner_occupied` | boolean |  | Der neue Eigentümer wohnt selbst im Objekt. |
| `successor.share` | object oder null |  | Anteil als Bruch; Standard ist der beendete Anteil. |
