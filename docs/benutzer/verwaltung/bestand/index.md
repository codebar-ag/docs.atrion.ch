---
description: "Der Bestand in atrion: die Liegenschaften eines Mandats mit Nummer, Adresse, Art, EGRID, Mehrwertsteuer-Option und Werten."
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

Eine neue Liegenschaft ist im Status **Entwurf**. Status, Archivieren und Ende ändern sich nur über die Schaltflächen, nie direkt im Feld. Gelöscht wird eine Liegenschaft nicht, sie wird archiviert.

Über die Schnittstelle stehen dieselben Funktionen bereit: REST unter `/api/atrion/v1/properties` und die MCP-Werkzeuge `property_search`, `property_read`, `property_create` und `property_update`.
