---
description: "Der Bestand in atrion: Liegenschaften und Gebäude eines Mandats mit Nummer, Adresse, EGRID, EGID, Mehrwertsteuer-Option und Lebenslauf."
---

# Bestand

Im Menü **Bestand › Liegenschaften** führst du die Liegenschaften deiner Mandate. Eine Liegenschaft gehört zu genau einem Mandat; du siehst nur die Liegenschaften der Mandate, die du oben rechts im Firmenwechsler gewählt hast.

Zu einer Liegenschaft gehören:

- die **Nummer**: atrion schlägt die nächste freie Nummer vor (ab 1, der Startwert lässt sich unter **Einstellungen › atrion › Bestand** ändern), du kannst sie überschreiben; jede Nummer gibt es nur einmal,
- der **Name**: ohne Eingabe setzt atrion Strasse und Hausnummer ein,
- die **Adresse**: Strasse, Hausnummer, PLZ und Ort; Gemeinde und Kanton ergänzt atrion aus dem Ortsverzeichnis,
- die **Art** (Wohnen, Gewerbe, gemischt, Parkierung, Bauland) und die **EGRID** aus dem Grundbuch (CH und 12 Ziffern),
- das **Analytikkonto**: atrion legt es mit der Liegenschaft im Plan «Liegenschaften» der Mandatsfirma an (Code = Nummer, Name = Nummer und Name) und führt Nummer und Name nach; hat es Buchungen, bleibt die Liegenschaft im Mandat,
- die **Mehrwertsteuer-Option** mit Beginn und Ende sowie **Verkehrswert** und **Steuerwert**.

## Gebäude

Zu jeder Liegenschaft gehört mindestens ein Gebäude. Das erste entsteht mit der Liegenschaft und übernimmt ihre Adresse; weitere fügst du im Reiter **Gebäude** der Liegenschaft oder unter **Bestand › Gebäude** hinzu, zum Beispiel eines je Hausnummer. Ein Gebäude hat Name, Adresse, die **EGID** aus dem Gebäude- und Wohnungsregister (jede nur einmal), Gruppe (Überbauung, Block), Baujahr, Renovationsjahr, Geschosse, Versicherungswert und Volumen. Es hat keinen eigenen Status: ist die Liegenschaft aktiv, sind Adresse und EGID schreibgeschützt. Das letzte Gebäude einer Liegenschaft lässt sich nicht archivieren.

## Objekte

Objekte sind Wohnungen, Büros, Läden, Parkplätze und alles weitere, das vermietet wird. Du findest sie im Reiter **Objekte** der Liegenschaft und unter **Bestand › Objekte**. atrion schlägt die nächste freie Nummer in der Liegenschaft vor; zusammen mit der Liegenschaftsnummer heisst das Objekt zum Beispiel **12/101**. In der Suche findest du es auch mit «12-101» oder «12 101». Den Namen bildet atrion aus Art, Zimmern, Geschoss und Lage, etwa «3.5-Zimmer-Wohnung, 2. OG links» oder «Einstellplatz 14». Hat die Liegenschaft genau ein Gebäude, wird es vorbelegt; nur Objekte im Freien wie ein Aussenparkplatz brauchen keines. Die Nutzung kommt aus der Objektart, die EWID aus dem GWR gibt es nur bei Wohnungen, Einfamilienhäusern und Studios. Ein Gebäude mit aktiven Objekten lässt sich nicht archivieren. Über die Schnittstelle legst du mit `unit_create_many` bis 500 Objekte auf einmal an.

## Status

Eine neue Liegenschaft ist im Status **Entwurf**. Ein atrion Administrator führt sie mit den Schaltflächen weiter:

- **Aktivieren**: das Mandat muss aktiv sein; fehlt etwas, zeigt atrion alles auf einmal.
- **Beenden**: letzter Tag der Verwaltung und Grund, zum Beispiel Verkauf oder Abbruch.
- **Archivieren**: im Entwurf oder nach dem Ende; das Analytikkonto wird inaktiv.
- **Fehlerfassung löschen**: nur im Entwurf und ohne Buchungen, mit dem Analytikkonto.

Ab dem Status **Aktiv** sind Nummer, Name, Adresse, Art, EGRID und Beginn im Formular schreibgeschützt. Du änderst sie mit **Stammdaten ändern** und gibst den Grund an; er steht danach im Verlauf. Sonst wird eine Liegenschaft nie gelöscht, sondern archiviert.

Über die Schnittstelle stehen dieselben Funktionen bereit: REST unter `/api/atrion/v1/properties` und die MCP-Werkzeuge `property_search`, `property_read`, `property_create`, `property_update`, `property_activate`, `property_end` und `property_archive` sowie `building_search`, `building_read`, `building_create`, `building_update` und `building_archive`.
