---
description: "Das Portfolio in atrion: Liegenschaften und Gebäude eines Mandats mit Nummer, Adresse, EGRID, EGID, Mehrwertsteuer-Option und Lebenslauf."
---

# Portfolio

Im Menü **Portfolio › Liegenschaften** führst du die Liegenschaften deiner Mandate. Liegenschaften, Gebäude und Objekte zeigst du als Liste oder als Karten; auf dem Handy öffnen sie sich als Karten mit Nummer, Name, Adresse und den wichtigsten Zahlen. Eine Liegenschaft gehört zu genau einem Mandat. Welche Mandate du sehen darfst, bestimmen allein deine Rechte, zum Beispiel die Verwaltungen, in denen du eingetragen bist (siehe [Wer sieht was](../../administration/berechtigungen/wer-sieht-was.md)).

Der Firmenwechsler oben rechts setzt in den Listen nur einen Suchfilter. Wählst du dort ein Mandat (es erscheint als «Nummer · Name»), öffnen sich die Listen unter **Portfolio** mit dem Filter **Gewählte Mandate** und zeigen nur dieses Mandat, dessen Liegenschaften, Gebäude, Objekte und Eigentum; eine neue Liegenschaft gehört vorbelegt zu diesem Mandat. Ein Klick auf den Namen wählt nur dieses Mandat; mehrere wählst du über die Kästchen und **Bestätigen**. Nimmst du den Filter in der Suche mit **×** weg, siehst du alles aus allen Mandaten, die du sehen darfst. Hast du oben rechts kein Mandat gewählt, sondern nur die Verwaltungsfirma, oder alle Einträge angehakt, zeigen die Listen alles, und bei einer neuen Liegenschaft wählst du unter allen deinen Mandaten. Im Mandat führen die Schaltflächen **Liegenschaften**, **Objekte** und **Leere Objekte** direkt ins Portfolio. Über die Schnittstelle gibt es keinen Firmenwechsler; dort filterst du mit `mandate`.

Zu einer Liegenschaft gehören:

- die **Nummer**: atrion schlägt die nächste freie Nummer vor (ab 1, den Startwert änderst du unter **Verwaltung › Einstellungen**), du kannst sie überschreiben; jede Nummer gibt es nur einmal,
- der **Name**: ohne Eingabe setzt atrion Strasse und Hausnummer ein,
- die **Adresse**: Strasse, Hausnummer mit Zusatz (zum Beispiel 12a), PLZ und Ort; sobald du die PLZ tippst, schlägt atrion Ort und Kanton vor wie bei einem Kontakt, die Gemeinde ergänzt atrion aus dem Ortsverzeichnis,
- die **Art** (Wohnen, Gewerbe, gemischt, Parkierung, Bauland) und die **EGRID** aus dem Grundbuch (CH und 12 Ziffern),
- das **Analytikkonto**: atrion legt es mit der Liegenschaft im Plan «Liegenschaften» der Mandatsfirma an (Code = Nummer, Name = Nummer und Name) und führt Nummer und Name nach; hat es Buchungen, bleibt die Liegenschaft im Mandat,
- die **Mehrwertsteuer-Option** mit Beginn und Ende sowie **Verkehrswert** und **Steuerwert**.

## Gebäude

Zu jeder Liegenschaft gehört mindestens ein Gebäude. Das erste entsteht mit der Liegenschaft und übernimmt ihre Adresse; weitere fügst du im Reiter **Gebäude** der Liegenschaft oder unter **Portfolio › Gebäude** hinzu, zum Beispiel eines je Hausnummer. Ein neues Gebäude im Reiter **Gebäude** übernimmt die Adresse der Liegenschaft; du änderst nur, was anders ist, etwa die Hausnummer. Für den Hausnummerzusatz blendest du dort mit dem Symbol rechts im Kopf der Liste die Spalte **Zusatz** ein. Ein Gebäude hat Name, Adresse (mit Hausnummerzusatz und Kanton wie die Liegenschaft), die **EGID** aus dem Gebäude- und Wohnungsregister (jede nur einmal), Gruppe (Überbauung, Block), Baujahr, Renovationsjahr, Geschosse, Versicherungswert und Volumen. Es hat keinen eigenen Status: ist die Liegenschaft aktiv, sind Adresse und EGID eines gespeicherten Gebäudes schreibgeschützt; du änderst sie mit **Stammdaten ändern** und gibst den Grund an. Das letzte Gebäude einer Liegenschaft lässt sich nicht archivieren. Unter **Bemerkung** im Reiter **Werte** notierst du, was nur ihr intern wissen müsst; sie steht nie im Mietvertrag oder in einem Brief.

## Objekte

Objekte sind Wohnungen, Büros, Läden, Parkplätze und alles weitere, das vermietet wird. Du findest sie im Reiter **Objekte** der Liegenschaft und unter **Portfolio › Objekte**, wo du auch neue anlegst, im Entwurf und bei einer aktiven Liegenschaft. atrion schlägt die nächste freie Nummer in der Liegenschaft vor; zusammen mit der Liegenschaftsnummer heisst das Objekt zum Beispiel **12/101**. In der Suche findest du es auch mit «12-101» oder «12 101». Den Namen bildet atrion aus Art, Zimmern, Geschoss und Lage, etwa «3.5-Zimmer-Wohnung, 2. OG links» oder «Einstellplatz 14». Hat die Liegenschaft genau ein Gebäude, wird es vorbelegt; nur Objekte im Freien wie ein Aussenparkplatz brauchen keines. Zu jedem neuen Objekt gehört sein [Soll-Mietzins](soll-mietzins.md). Die Nutzung kommt aus der Objektart, die EWID aus dem GWR gibt es nur bei Wohnungen, Einfamilienhäusern und Studios. Ein Gebäude mit aktiven Objekten lässt sich nicht archivieren. Kennt das GWR die Wohnungen eines Gebäudes, legst du sie mit **Objekte aus dem GWR anlegen** auf einmal an (siehe [GWR](#gwr)). Über die Schnittstelle legst du mit `unit_create_many` bis 500 Objekte auf einmal an. Was nur ihr intern wissen müsst, notierst du unter **Bemerkung**; sie steht nie im Mietvertrag oder in einem Brief.

Den Soll-Mietzins, was der Mietvertrag ausser dem Objekt nennt und welche Nummern andere dem Objekt geben, führst du in eigenen Reitern des Objekts:

<div class="atrion-karten" markdown>
[**Soll-Mietzins** Nettomiete und Nebenkosten je Objekt, für viele Objekte auf einmal und als Liste.](soll-mietzins.md)
[**Objekt für den Mietvertrag** Bezeichnung, Nebenräume, Mitbenützung und Notiz für den Mietvertrag.](objekt-mietvertrag.md)
[**Externe Nummern** Nummern der Ablesefirma, für Strom, Gas, Wasser und die Glasfaserdose (OTO).](externe-nummern.md)
[**Ausbau und Ausstattung** Ausbaustandard, Balkon, Geschirrspüler und mehr, auch als Filter.](ausstattung.md)
</div>

## Schlüssel

Der Reiter **Schlüssel und Nummern** im Objekt zeigt, mit welchem Anteil das Objekt die Kosten seiner Liegenschaft trägt. atrion bringt zwei Verteilschlüssel mit: **Fläche** und **Wertquote**. Jeder Schlüssel übernimmt seinen Wert aus dem Objekt: die Fläche erfasst du einmal unter **Lage und Grösse**, die **Wertquote** steht oben im Reiter **Schlüssel und Nummern**. Die Wertquote änderst du dort, solange die Liegenschaft im Entwurf ist, danach mit **Stammdaten ändern**.

Die Tabelle zeigt je Schlüssel, woher sein Wert kommt (**Vorgabe aus**), den **Wert heute** und unter **Übersteuert**, seit wann eine Übersteuerung gilt. Übersteuerte Zeilen sind gelb. Der Balken **Anteil an der Liegenschaft** zeigt, welchen Teil das Objekt heute trägt, zum Beispiel «12.4 % von 612 m²».

Der Reiter **Schlüssel** in der Liegenschaft zeigt alle Objekte zusammen: je Schlüssel ein Balken mit einem Stück pro Objekt, so breit wie sein Anteil. Ein Klick auf ein Stück öffnet das Objekt. Darunter steht eine Tabelle mit Wert und Anteil in Prozent je Objekt, in denselben Farben. Ergeben die Wertquoten zusammen weniger als 1000 ‰, ist der Rest grau, zum Beispiel «fehlt 50 ‰». Übersteuerungen von heute zählen mit und sind gelb. Der Reiter erscheint, sobald ein Objekt einen Wert hat.

Muss der Anteil eines Objekts von der Vorgabe abweichen, erfasst du unter **Übersteuerungen** eine Zeile mit **Schlüssel**, **Wert**, **Ab**, **Bis** und **Grund**.

- Eine neue Übersteuerung desselben Schlüssels beendet die laufende am Vortag. Endet eine Übersteuerung, gilt wieder die Vorgabe. Der Verlauf bleibt erhalten.
- Ein Wert ist nie negativ, und **Bis** liegt nicht vor **Ab**.
- Eine Übersteuerung wird nicht gelöscht, sondern bekommt ein Datum **Bis**. Eine Fehlerfassung löscht nur ein atrion Administrator.
- Die Verteilschlüssel siehst du unter **Stammdaten › Portfolio › Verteilschlüssel**. Die Liste ist gesperrt; weitere Schlüssel, zum Beispiel für TV, Heizung oder Lift, kommen später dazu.
- Über die Schnittstelle: `unit_read` gibt mit `allocation_keys` jeden Schlüssel mit Wert heute, Vorgabe und ob er übersteuert ist. Mit `key_overrides` an `unit_create`, `unit_create_many` und `unit_update` erfasst du Übersteuerungen; Einträge mit `id` ändern eine, die Schnittstelle löscht keine. Die Schlüssel liest du mit `master_allocation_key_search`.

## Eigentum

Im Reiter **Eigentum** der Liegenschaft erfasst du mit **Partei als Eigentümerin hinzufügen**, wem die Liegenschaft gehört: eine Partei (Person, Firma oder Gemeinschaft), ihr Anteil als Bruch wie im Grundbuch, zum Beispiel 1/3 oder 50/1000, ab wann und ob sie die **Vermieterschaft** in den Mietverträgen ist. An jedem Tag gilt: die Anteile ergeben zusammen höchstens das Ganze (drei Drittel sind genau 100 %; das Prozent rechnet atrion, du blendest es mit dem Symbol rechts im Kopf der Liste ein), es gibt höchstens eine Vermieterschaft und dieselbe Partei steht nur einmal da. Weniger als 100 % ist erlaubt; die Liegenschaft zeigt dann «Eigentum nicht vollständig (90 %)», und der Filter **Eigentum unvollständig** findet sie. Endet die Liegenschaft, endet offenes Eigentum am selben Tag. Über die Schnittstelle legst du mit `ownership_create` auch eine neue Partei an, wie beim Mandat.

Bei einem Verkauf oder Erbgang wählst du in der Zeile **Beenden**: letzter Tag, Grund und optional die Nachfolge, die ab dem Folgetag Eigentum hat, mit demselben Anteil und derselben Vermieterschaft, sofern du nichts änderst. Bei zwei Erbberechtigten erfasst du die zweite Person danach mit **Partei als Eigentümerin hinzufügen**. Eine Fehlerfassung korrigierst du mit **Korrigieren** (Anteil, Daten, Vermieterschaft, Grund) und einer Notiz; die Regeln je Tag gelten weiter. Gibt es die Partei noch nicht, wählst du im Dialog unter **Oder Kontakt wählen** einen Kontakt oder legst dort einen neuen an; atrion bildet daraus die Partei. Jede Partei zeigt im Reiter **Eigentum** ihre Liegenschaften. Über die Schnittstelle: `ownership_end` und `ownership_correct`.

## Stockwerkeigentum

Gehört die Liegenschaft zu einem Mandat der Art **Stockwerkeigentum**, besitzt die Stockwerkeigentümergemeinschaft die Liegenschaft, und jedes Objekt hat zusätzlich eigene Eigentümer. Die Wertquote bleibt am Objekt (Reiter **Schlüssel und Nummern**); zusammen ergeben die Wertquoten einer Liegenschaft 1000 ‰.

**Im Objekt**, Reiter **Eigentum**:

- **Eigentümer hinzufügen**: Partei (Person, Firma oder Gemeinschaft, zum Beispiel ein Ehepaar), **Anteil** als Bruch, ab wann, ob sie **Wohnt selbst** im Objekt, und eine **Bemerkung**. Ein Objekt kann mehrere Eigentümer haben, zum Beispiel ein Parkplatz zu 1/12. An jedem Tag ergeben die Anteile eines Objekts höchstens 100 %. Statt einer Partei wählst du unter **Oder Kontakt wählen** auch einen Kontakt, auch einen neuen. Fehlt dem Objekt die **Wertquote**, gibst du sie gleich mit ein.
- **Eigentümer wechseln** (Symbol mit zwei Pfeilen in der Zeile): letzter Tag, **Grund des Endes** (zum Beispiel Verkauf oder Erbgang) und die **Nachfolge**, die ab dem Folgetag übernimmt, mit Anteil und **Wohnt selbst**. Bei mehreren Erben erfasst du die weiteren danach mit **Eigentümer hinzufügen**. Der bisherige Eigentümer bleibt grau in der Liste.
- **Korrigieren** (Stift in der Zeile): Anteil, Daten und **Wohnt selbst** einer Fehlerfassung. Unter **Warum wird korrigiert?** nennst du den Grund für den Verlauf.

![Eigentümer eines Objekts mit Anteilen als Bruch](../../../assets/screenshots/eigentum/02-objekt.png)

![Eigentümer wechseln](../../../assets/screenshots/eigentum/03-eigentuemer-wechseln.png)

![Eigentum eines Objekts korrigieren](../../../assets/screenshots/eigentum/04-korrigieren.png)

Eigentümer von Objekten werden nie gelöscht, ausser mit einer Liegenschaft, die als Fehlerfassung gelöscht wird. Alle Eigentümer findest du unter **StWE › Eigentümer**, mit den Filtern **Gewählte Mandate**, **Heute gültig** und **Wohnt selbst**. **StWE › Liegenschaften** zeigt alle Liegenschaften im Stockwerkeigentum mit der Summe der Wertquoten und der Zahl der Objekte ohne Eigentümer; was noch fehlt, ist gelb.

**In der Liegenschaft**, Reiter **Eigentum**, unter **Stockwerkeinheiten**: Die Hausansicht zeigt die Geschosse von oben nach unten, je Objekt die Eigentümer und die Wertquote; ein Objekt ohne Eigentümer ist markiert. Darunter steht eine Liste mit Nummer, Name, Wertquote, Eigentümer, seit wann, Adresse und Verwendung: **Selbst bewohnt** oder sonst der Status des Objekts, zum Beispiel **Leerstand**. Solange Objekte ohne Eigentümer da sind, erfasst du sie mit **Eigentümer Objekt für Objekt hinzufügen** der Reihe nach: **Hinzufügen und nächstes Objekt** öffnet gleich das nächste. Die Schaltfläche **Wertquoten** oben zeigt die Summe der Wertquoten der aktiven Objekte; ergibt sie nicht 1000 ‰, ist sie gelb und heisst **⚠ Wertquoten**. Die Prüfung **Wertquoten** in der App [Datenqualität](../../datenqualitaet/index.md) findet solche Liegenschaften jede Woche.

![Reiter Eigentum einer Liegenschaft im Stockwerkeigentum](../../../assets/screenshots/eigentum/01-liegenschaft.png)

**Die Mitglieder der Stockwerkeigentümergemeinschaft** pflegst du nicht von Hand: Sie ergeben sich aus den Eigentümern der Objekte. Wer ein Objekt besitzt, wird an diesem Tag Mitglied; wer keines mehr besitzt, scheidet aus, mit dem Grund Verkauf. In der Partei steht, woher die Mitglieder kommen, und atrion lehnt Änderungen von Hand ab.

- Endet die Liegenschaft, enden auch die Eigentümer ihrer Objekte. Wird ein Objekt archiviert, enden seine Eigentümer an seinem letzten Tag.
- Eine Partei, die ein Objekt besitzt, lässt sich nicht archivieren.
- Über die Schnittstelle: `unit_ownership_search` (mit `at` für den Stichtag), `unit_ownership_read`, `unit_ownership_create`, `unit_ownership_end` (mit Nachfolge) und `unit_ownership_correct`.

## Finanzierung

Im Reiter **Finanzen** der Liegenschaft hältst du unter **Finanzierung** ihre Hypotheken fest, nur zur Information: atrion bucht dabei nichts. Jede Hypothek ist eine Zeile mit **Geldgeber** (eine Partei, zum Beispiel die Bank), **Art** (Festhypothek, variable Hypothek oder SARON-Hypothek), **Betrag**, **Zinssatz (%)**, **Ab** und **Bis**, dazu **Bemerkung** und, mit dem Symbol rechts im Kopf der Liste eingeblendet, **Kündigungsfrist (Monate)** und **Grundpfand**. Unter der Liste steht die Summe der Beträge, daneben **Hypotheken heute**: die Summe der Hypotheken, die heute laufen.

- Eine zurückbezahlte oder abgelöste Hypothek bekommt ein Datum **Bis**. Sie bleibt grau in der Liste, so bleibt der Verlauf erhalten.
- Der Betrag muss grösser als 0 sein, der Zinssatz liegt zwischen -5 und 25 %, die Kündigungsfrist ist nicht negativ, und **Bis** liegt nicht vor **Ab**. Ohne Kündigungsfrist bleibt das Feld leer.
- Hypotheken erfassen und ändern darfst du als atrion User, solange die Liegenschaft im Entwurf oder aktiv ist. Eine Fehlerfassung löscht nur ein atrion Administrator. Du siehst nur die Hypotheken der Mandate, die du sehen darfst.
- Zins und Amortisation kommen später mit der Buchhaltung.
- Über die Schnittstelle: `property_update` mit `mortgages`. Einträge mit `id` ändern eine Hypothek, Einträge ohne `id` kommen dazu; die Schnittstelle löscht keine Hypothek. Die Arten liest du mit `master_mortgage_type_search`.

## Leerstand und Belegung

Jedes Objekt ist vom Anlegen bis zum Aufheben an jedem Tag genau einmal belegt. Entweder belegt es ein aktiver [Mietvertrag](../mietvertraege/index.md), oder es ist ein **Leerstand** mit Grund: Erstvermietung, Umbau, Leerstand, nicht vermietbar oder Eigennutzung. Beim Anlegen beginnt der erste Leerstand am Beginn der Liegenschaft (im Entwurf) oder heute; der Grund ist «Leerstand», bei einem Neubau wählst du «Erstvermietung». Aktivierst du einen Mietvertrag, endet der Leerstand am Tag vor dem Mietbeginn. Nach dem Vertragsende beginnt er wieder. Du änderst ihn also nur, wo kein Vertrag läuft.

Der Reiter **Belegung** des Objekts zeigt alle Zeiträume, den Grund eines Leerstands in der Spalte **Leerstand**. **Art**, **Befristet bis**, **Frei ab** und **Dauer (Tage)** blendest du mit dem Symbol rechts im Kopf der Liste ein.

- **Leerstand ändern** im Objekt: ab einem Datum mit neuem Grund, optional befristet bis und frei ab, zum Beispiel «ab 1.4. Umbau bis 30.6.». Der laufende Leerstand endet am Vortag; das Datum darf in der Zukunft liegen.
- **Korrigieren** in der Belegung: Grund, Beginn, befristet bis und frei ab einer Fehlerfassung, mit Notiz für den Verlauf. Die vorherige Belegung folgt dem neuen Beginn, es entsteht keine Lücke.
- **Archivieren** (atrion Administrator): im Dialog **Objekt archivieren** mit dem letzten Tag, gestern oder früher, und dem Grund; bestätigt wird wieder mit **Archivieren**. Die Belegung endet an diesem Tag, das Objekt ist danach «beendet» und archiviert. Der Grund steht im Objekt unter **Grund des Endes**. Hast du das Objekt mit einem anderen zusammengelegt oder geteilt, wählst du im Dialog unter **Nachfolgeobjekte** die neuen. Diese nennen das alte danach unter **Ersetzt**, obwohl es archiviert ist.

Den **Status** eines Objekts setzt niemand von Hand: atrion leitet ihn jede Nacht aus der Belegung ab (**Leerstand**, **Vertrag in Vorbereitung**, **Vermietet**, **Gekündigt**, **Selbst bewohnt**, **Eigennutzung**, nach dem Archivieren **Beendet**). Mit dem Grund Eigennutzung steht das Objekt auf **Eigennutzung**, nicht auf Leerstand, und zählt nicht als leer. Die leeren Objekte findest du unter **Portfolio › Objekte** mit dem Filter **Leerstand**, die selbst genutzten mit dem Filter **Eigennutzung**; die Liste zeigt bei jedem leeren Objekt den Leerstandsgrund. Die Kennzahl **Leere Objekte** an Liegenschaft und Mandat zählt nur Gründe, die in die Leerstandsquote zählen (Erstvermietung und Leerstand). Endet die Liegenschaft, enden die Belegungen ihrer Objekte am selben Tag, und ihre Objekte sind ab dem nächsten Tag «beendet», auch bevor sie archiviert sind. Der Filter **Beendet** zeigt sie. Ein neuer Leerstand beginnt dabei nicht.

## GWR

Die EGID der Gebäude und die EWID der Wohnungen holst du aus dem eidgenössischen Gebäude- und Wohnungsregister (GWR), statt sie abzutippen.

- **Im GWR suchen** im Gebäude: atrion sucht das Gebäude über die Adresse (oder über die EGID, falls schon eingetragen) und zeigt die Treffer, der beste zuerst. Mit **Übernehmen** in einer Zeile setzt atrion EGID, Baujahr und Geschosse; was das GWR nicht kennt, bleibt, wie es ist.
- **EWID vorschlagen** im Gebäude, sobald es eine EGID hat: atrion vergleicht die Wohnungen im GWR mit den Objekten ohne EWID, nach Geschoss, Zimmern, Fläche, Wohnungsnummer und Lage (links, rechts, Mitte). Ist eine Zuordnung eindeutig, übernimmt atrion die EWID sofort und meldet, wie viele Objekte eine bekommen haben. Die übrigen stehen mit ihrem Vorschlag als Befunde der Prüfung **Fehlende GWR-Kennungen** in der App [Datenqualität](../../datenqualitaet/befunde-bearbeiten.md).
- **Objekte aus dem GWR anlegen** im Gebäude, sobald es eine EGID hat und die Liegenschaft im Entwurf oder aktiv ist: atrion fragt zuerst die [Soll-Mietzinse](soll-mietzins.md) ab und legt für jede Wohnung, die das GWR für das Gebäude kennt und die noch kein Objekt hat, eine Wohnung an, mit EWID, Geschoss, Zimmern, Fläche und den Wohnungsnummern. Nummer und Name vergibt atrion wie bei jedem neuen Objekt. Prüfe danach Objektart, Name und Bezeichnung im Mietvertrag, zum Beispiel bei einem Studio. Ein zweiter Klick legt nichts doppelt an.
- Gebäude ohne EGID und Objekte ohne EWID findest du unter **Portfolio › Gebäude** mit dem Filter **Ohne EGID** und unter **Portfolio › Objekte** mit dem Filter **Ohne EWID**. Die App [Datenqualität](../../datenqualitaet/index.md) sucht für sie regelmässig im GWR und listet sie mit Vorschlag als Befunde der Prüfung **Fehlende GWR-Kennungen**. Dort übernimmst du den besten Vorschlag mit **Übernehmen** oder verwirfst ihn mit **Verwerfen**. Ein verworfener Vorschlag bleibt verworfen, wenn die Prüfung wieder läuft; er kommt erst zurück, wenn du das Gebäude von Hand mit **Im GWR suchen** nachschlägst. Weitere Prüfungen vergleichen Gebäude, Objekte und EGRID mit dem GWR. Angebundene Programme lesen die ganze Prüfliste mit dem besten Vorschlag je Eintrag über `gwr_missing` und übernehmen oder verwerfen Vorschläge mit `gwr_take` und `quality_finding_ignore`. Eine EWID, die im Gebäude inzwischen vergeben ist, übernimmt atrion nicht ein zweites Mal.

Antwortet das GWR nicht, ändert atrion nichts und sagt es dir; Antworten merkt sich atrion einen Tag lang.

## Felder kurz erklärt

| Reiter | Feld | Was es bedeutet |
|---|---|---|
| Objekt, oben | **Lage** | Links, Mitte, rechts und so weiter; fliesst in den Namen ein |
| Objekt, oben | **Fläche (m²)** | Die vermietbare Fläche; der Verteilschlüssel **Fläche** übernimmt sie |
| Objekt, **Schlüssel und Nummern** | **EWID** | Eidgenössischer Wohnungsidentifikator, 1 bis 999, innerhalb der EGID des Gebäudes |
| Objekt, **Schlüssel und Nummern** | **Physische** und **Administrative Wohnungsnummer** | Die Wohnungsnummern, wie sie das GWR führt. Eine zusammengelegte oder geteilte Wohnung bekommt nach der Regel des Bundesamts für Statistik eine neue EWID und eine neue administrative Nummer |
| Objekt, **Mietvertrag** | **Bezeichnung im Mietvertrag** | Leer gilt der Name des Objekts |
| Objekt, **Mietvertrag** | **Nebenräume** und **Mitbenützung** | Räume, die die Mieterschaft allein benützt, zum Beispiel ein Kellerabteil, und Räume, die sie teilt, zum Beispiel die Waschküche |
| Objekt, **Schlüssel und Nummern** | **Wertquote (‰)** | Anteil am Stockwerkeigentum in Promille |
| Liegenschaft, **Eigentum** | **Eigentumsform** | Wie im Grundbuch. atrion schlägt sie aus den Parteien vor, denen die Liegenschaft heute gehört: eine Partei Alleineigentum, mehrere Miteigentum, eine Erbengemeinschaft oder einfache Gesellschaft Gesamteigentum. Sagt das Grundbuch etwas anderes, änderst du sie |
| Liegenschaft, **Finanzen** | **Echt optiert (Art. 22 MWSTG)** | Die Mieten werden mit einer echten Option versteuert |
| Liegenschaft, **Finanzen** | **Ganze Liegenschaft optiert (100 %)** | Die Option gilt für alle Objekte, der Vorsteueranteil ist 100 % |
| **Verlauf**, **Import** | **Importquelle**, **Alte Nummer**, **Interne Importkennung** | Woher ein importierter Datensatz kommt: das Altsystem, die Nummer, die dort sichtbar war, und seine Kennung im Altsystem. Der Abschnitt steht zugeklappt unter den Änderungen, nur bei importierten Datensätzen |
| **Verlauf**, **System** | ID, erstellt und geändert | Wer den Datensatz wann angelegt und zuletzt geändert hat |
| **Verlauf** | | Jede Änderung mit Person, Kanal, Wert vorher und nachher, die neueste zuerst. Eine Änderung erscheint etwa eine Minute nach dem Speichern |

## Status

Eine neue Liegenschaft ist im Status **Entwurf**. Ein atrion Administrator führt sie mit den Schaltflächen weiter:

- **Aktivieren**: das Mandat muss aktiv sein; fehlt etwas, zeigt atrion alles auf einmal.
- **Aktivierung anfragen** (atrion User): du bittest um die Aktivierung. atrion legt dafür je eine Aufgabe für die verantwortlichen Personen der Teams des Mandats und seiner Verwaltung an, die atrion Administrator sind, sonst für alle atrion Administratoren. Solange die Anfrage offen ist, kommt keine zweite dazu.
- **Beenden**: letzter Tag der Bewirtschaftung und Grund, zum Beispiel Verkauf oder Abbruch. Liegt der Tag noch vor dir, bleibt die Liegenschaft bis dahin im gleichen Status. Das geht auch im Entwurf, etwa für eine Liegenschaft, die schon im bisherigen System nicht mehr bewirtschaftet wurde. Siehe [Liegenschaft beenden](#liegenschaft-beenden).
- **Ende zurücknehmen**: vor dem letzten Tag und danach, solange die Liegenschaft nicht archiviert ist.
- **Archivieren**: im Entwurf oder nach dem Ende; das Analytikkonto wird inaktiv.
- **Fehlerfassung löschen**: nur im Entwurf und ohne Buchungen, mit dem Analytikkonto.

Ab dem Status **Aktiv** sind Nummer, Name, Adresse, Art, EGRID und Beginn im Formular schreibgeschützt. Du änderst sie mit **Stammdaten ändern** und gibst den Grund an; er steht danach im Verlauf. Auch REST und MCP verlangen ihn: Sie schicken ihn als `reason` mit. Dasselbe gilt für die gespeicherten Gebäude (EGID, Adresse) und Objekte (Nummer, Gebäude, Art, Nutzung, EWID, Wertquote) einer aktiven Liegenschaft; neue fügst du jederzeit hinzu. Sonst wird eine Liegenschaft nie gelöscht, sondern archiviert.

Über die Schnittstelle stehen dieselben Funktionen bereit: REST unter `/api/atrion/v1/properties` und die MCP-Werkzeuge `property_search`, `property_read`, `property_create`, `property_update`, `property_activate`, `property_end`, `property_reactivate` und `property_archive` sowie `building_search`, `building_read`, `building_create`, `building_update` und `building_archive`, für Objekte `unit_search`, `unit_read`, `unit_create`, `unit_create_many`, `unit_update` und `unit_archive` (Filter `at` für den Stichtag) und für die Belegung `occupancy_search`, `occupancy_read`, `occupancy_split_vacancy` und `occupancy_correct`, für das GWR `building_gwr_lookup`, `unit_gwr_suggest`, `gwr_missing`, `gwr_take` und `quality_finding_ignore`.

## Liegenschaft beenden

Bewirtschaftet ihr eine Liegenschaft nicht mehr, zum Beispiel nach einem Verkauf, beendest du sie. Die Mietparteien bleiben wohnen: Du kündigst ihre Mietverträge nicht, sondern übergibst sie der nächsten Bewirtschaftung. Dafür brauchst du die Rolle **atrion Administrator**.

1. Öffne die Liegenschaft unter **Verwaltung › Portfolio › Liegenschaften** und klicke **Beenden**.
2. Trage unter **Ende der Bewirtschaftung** den letzten Tag ein, dazu den **Grund**.
3. Laufen Mietverträge länger, nennt sie der Dialog unter **Mietverträge, die weiterlaufen**, und du siehst, wie viele Kautionen auch zu übergeben sind. Setze das Häkchen **An die nächste Bewirtschaftung übergeben**.

    ![Eine Liegenschaft auf einen kommenden Tag beenden](../../../assets/screenshots/liegenschaft-beenden/01-dialog.png)

4. Klicke **Beenden**.

Bis und mit dem letzten Tag bewirtschaftest du die Liegenschaft wie gewohnt: Sie bleibt im Status **Aktiv** oder **Entwurf**, und du kannst Mietverträge kündigen, neue erfassen und Mietzinse anpassen. Nur was erst nach diesem Tag beginnt, lehnt atrion ab. In der Nacht darauf beendet atrion die Liegenschaft von selbst. Ein Tag, der schon vorbei ist, beendet sie sofort. Verschiebt sich der Tag, klickst du noch einmal **Beenden** und trägst den neuen ein.

![Liegenschaft mit erfasstem Ende und dem Knopf Ende zurücknehmen](../../../assets/screenshots/liegenschaft-beenden/02-ende-erfasst.png)

Welche Liegenschaften bald enden, zeigt **Verwaltung › Portfolio › Liegenschaften** mit dem Filter **Ende erfasst**.

![Liegenschaften mit dem Filter Ende erfasst](../../../assets/screenshots/liegenschaft-beenden/03-filter.png)

Mit dem Ende geschieht Folgendes:

| Was | Was damit geschieht |
|---|---|
| Laufende Mietverträge | Sie enden bei dir am letzten Tag, ohne Kündigung, und stehen auf **Bewirtschaftung übergeben**. |
| Mietverträge im Entwurf oder mit späterem Beginn | atrion archiviert sie. |
| Kautionen | Sie bleiben erfasst. atrion fordert dich nicht auf, sie freizugeben, denn sie gehen an die nächste Bewirtschaftung. |
| Objekte und Eigentum | Sie enden am selben Tag. Es entsteht kein Leerstand. |
| Soll-Mietzinse, die erst später gelten | atrion archiviert sie. |

Alle übergebenen Mietverträge zeigt **Verwaltung › Mietverträge › Mietverträge** mit dem Filter **Bewirtschaftung übergeben**, auch die archivierten.

![Mietvertrag mit dem Status Bewirtschaftung übergeben](../../../assets/screenshots/liegenschaft-beenden/04-uebergeben.png)

**War das Ende ein Irrtum?** Klicke in der Liegenschaft **Ende zurücknehmen** und bestätige. Das geht vor dem letzten Tag und danach. Eigentum, Belegung, geplante Leerstände, Soll-Mietzinse und die übergebenen Mietverträge laufen weiter wie vorher; was du seither korrigiert hast, bleibt korrigiert, und ein seither archiviertes Objekt bleibt archiviert.

**Kündigt eine Mietpartei nach der Übergabe?** Ist die Liegenschaft noch nicht archiviert, sind es drei Schritte: Nimm das Ende der Liegenschaft zurück, ändere den Mietvertrag, beende die Liegenschaft wieder und übergib dabei die Mietverträge. Ist sie archiviert, ändert sich der Vertrag nur noch bei der nächsten Bewirtschaftung.

**Bewirtschaftet ihr eine archivierte Liegenschaft wieder?** Erfasse eine neue Liegenschaft mit eigener Nummer. Die archivierte kommt nicht zurück und behält EGRID und EGID.

**Wenn atrion ablehnt**

| Meldung | Was du tust |
|---|---|
| «Mietverträge enden nicht bis zum …» | Setze **An die nächste Bewirtschaftung übergeben**, oder kündige zuerst die Verträge, die wirklich enden sollen. |
| «Der Mietvertrag … wurde mit der Bewirtschaftung von … übergeben» | Ein übergebener Vertrag lässt sich nicht kündigen. Geh in den drei Schritten vor, die oben und in der Meldung stehen. |
| «Die Bewirtschaftung von … endet am …: Nach diesem Tag beginnt dort nichts mehr.» | Wähle einen früheren Beginn, oder verschiebe das Ende der Liegenschaft. |
| «Das Mandat … endet am …: Seine Liegenschaften enden spätestens dann.» | Wähle für die Liegenschaft diesen Tag oder einen früheren. |
| «Die Liegenschaft … endet mit dem Mandat …» beim Zurücknehmen | Nimm die [Kündigung des Mandats](../mandate/mandat-kuendigen.md) zurück. |
| «Das Mandat … ist nicht aktiv» beim Zurücknehmen | Nimm zuerst die Kündigung des Mandats zurück. |

Endet das ganze Mandat, beendest du seine Liegenschaften in einem Zug: [Mandat kündigen](../mandate/mandat-kuendigen.md).
