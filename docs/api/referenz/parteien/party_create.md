---
description: "atrion API party_create (POST /parties): Legt eine Partei an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_create

`POST /api/atrion/v1/parties`

Legt eine Partei an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `party_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `party.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `allow_duplicate` | boolean |  | Auch anlegen, wenn ein mögliches Duplikat besteht (sonst 409 possible-duplicate mit den Kandidaten). |
| `bank_accounts` | Liste von object |  | Die vollständige Liste: Einträge mit Id werden geändert, ohne Id hinzugefügt, fehlende archiviert. |
| `canton` | Wert: Id oder Code |  | Status |
| `care_of` | string |  | c/o |
| `city` | string |  | Ort |
| `communications` | Liste von object |  | Die vollständige Liste: Einträge mit Id werden geändert, ohne Id hinzugefügt, fehlende archiviert. |
| `community_type` | Wert: Id oder Code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Art der Gemeinschaft: Id oder Code von atrion.master.community.type; nur für die Art Gemeinschaft. |
| `contact` | uuid |  | Für die Art Person oder Firma: der bestehende Kontakt. Ohne ihn wird aus name ein neuer Kontakt angelegt. |
| `country` | Wert: Id oder Code |  | Land: seine Id oder sein ISO-3166-Code, z. B. CH; Standard CH. |
| `date_start` | date oder null |  | Bei Einzelperson oder Firma: der Tag, ab dem sie ihr eigenes Mitglied ist; null, auch der Standard: Niemand weiss es, es gilt für jeden Tag. |
| `decedent` | Wert: Id oder Code |  | Bei einer Erbengemeinschaft: die verstorbene Person (Kontakt); die Gemeinschaft wird nach ihr benannt. |
| `email` | string |  | Haupt-E-Mail-Adresse des Adresskontakts, in Kleinbuchstaben gespeichert; weitere unter communications. |
| `house_number` | string |  | Haus |
| `house_number_suffix` | string |  | Zum Beispiel a in 12a. |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Korrespondenzsprache. |
| `members` | Liste von object |  | Mitglieder einer neuen Gemeinschaft. |
| `name` | string |  | Name. Eine Gemeinschaft jeder Art kann einen eigenen erhalten: Er bleibt, wenn Mitglieder oder Adressen ändern. Fehlt er oder ist er null, wird der Name aus ihrer Art und ihren aktuellen Mitgliedern gebildet, bei Stockwerkeigentümern aus der Adresse ihrer Liegenschaft. Eine Person oder Firma trägt den Namen ihres Kontakts: Gib ihn nur an, um eine ohne contact anzulegen, und ändere ihn beim Kontakt. |
| `note` | string |  | Bemerkung zur Partei. Sie steht beim Adresskontakt: Eine Gemeinschaft hat eine eigene, eine Person oder Firma teilt sie mit ihrem Kontakt (note des Kontakts). |
| `notification_channel` | Wert: Id oder Code (`post`, `email`, `portal`) |  | Wie Briefe und Mitteilungen den Kontakt erreichen. |
| `phone` | string |  | Haupttelefonnummer des Adresskontakts, als E.164 gespeichert; weitere unter communications. |
| `po_box` | string |  | Nummer des Postfachs. |
| `po_box_only` | boolean |  | True für ein Postfach ohne Nummer: Im Brief steht nur «Postfach». Mit einer Nummer in po_box zählt diese. |
| `street` | string |  | Strassenname |
| `street2` | string |  | Strasse2 |
| `type` | Wert: Id oder Code (`individual`, `company`, `community`) | ja | Art der Partei: ID oder Code von atrion.master.party.type. Sie lässt sich nur ändern, solange die Partei keine Mitglieder und kein Mandat hat. |
| `website` | string |  | Hauptwebsite des Adresskontakts; weitere unter communications. |
| `zip` | string |  | Postleitzahl. 4 Ziffern in der Schweiz und in Liechtenstein, sonst höchstens 10 Buchstaben und Ziffern, ohne Leerzeichen und Bindestriche gezählt. |
