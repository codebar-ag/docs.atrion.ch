---
modul: atrion
version: 20.0.3.0.0
quelle: fb9c036
description: "Die App atrion: Mandate, Parteien, Kontakte, Verwaltungen und Stammdaten der Liegenschaftsverwaltung auf Odoo."
---

# atrion

Das Herz der Liegenschaftsverwaltung: Mandate, die Kontakte und Parteien, denen sie gehören, und die Organisation deiner Verwaltung.

## Zweck

Mit atrion führst du die Mandate deiner Verwaltung vom Entwurf bis zum Archiv, mit dem Rechtsträger, der Verwaltung und jedem Statuswechsel im Verlauf. Kontakte sind Personen und Firmen mit Schweizer Adresse, Anrede, Kommunikation und Bankkonten. Parteien fassen Kontakte zusammen, zum Beispiel ein Ehepaar oder eine Erbengemeinschaft, mit Rolle und Anteil jedes Mitglieds.

| App auf der Startseite | Was darin steht |
|---|---|
| **Verwaltung** | **Übersicht**, **Mandate** (Verwaltungen und Mandate), **Portfolio** (Liegenschaften, Gebäude, Objekte), **Mietverträge**, **StWE** (Liegenschaften im Stockwerkeigentum und Eigentümer der Objekte), **Kontakte** (Kontakte und Parteien) und **Einstellungen**; die App startet auf der Übersicht |
| **Berechtigungen** | Wer sieht was, Teams, und welche Personen für welche Verwaltung arbeiten; nur für atrion Administrator |
| **Stammdaten** | Die Auswahllisten für Kontakte, Mandate, Parteien und das Portfolio, alphabetisch geordnet, und unter **Register** die amtlichen Verzeichnisse der Schweiz |

## Installation

Unter **Apps** nach *atrion* suchen und installieren. atrion bringt seine Bereiche als eigene Module mit und installiert sie alle: Grundlage (Verwaltungen, Teams, Rechte), Einstellungen, Stammdaten, Kontakte und Parteien, Mandate, Portfolio, Mietverträge und Datenqualität. Danach kommen die übrigen Apps der Suite dazu: API und MCP, KI, Kai, Dokumente, Mietformulare, Eingang und Datenschutz; meist installiert dein Hosting-Partner alles in einem Zug. Vorher muss die Vorprüfung ganz grün sein: atrion prüft das bei der Installation selbst und installiert sich nicht, solange ein Punkt rot ist. Es ist Schritt 3 der Einrichtung und braucht unter anderem das [Audit](../administration/audit/audit_trail.md), [Firma oder Person](kontakte-und-parteien/partner_company_manual.md), die Schweizer Apps für [Personendaten](kontakte-und-parteien/l10n_ch_person.md), [Firmendaten](kontakte-und-parteien/l10n_ch_company.md), [Adressen](kontakte-und-parteien/l10n_ch_address.md), [Ortschaften und Gemeinden](../stammdaten/l10n_ch_locality.md) und den [Bankenstamm](../stammdaten/l10n_ch_bank_master.md), dazu die Schweizer Register für Firmen aus ZEFIX und Gebäude aus dem GWR.

## Funktionen

| Funktion | Wo |
|---|---|
| [Übersicht](uebersicht.md) | **Verwaltung › Übersicht**, die Startseite der App |
| [Mandate finden](mandate/mandate-finden.md) | **Verwaltung › Mandate › Mandate** |
| [Mandat anlegen](mandate/mandat-anlegen.md) | **Verwaltung › Mandate › Mandate › Neu** |
| [Mandat aktivieren](mandate/mandat-aktivieren.md) | Knopf **Aktivieren** im Mandat; als atrion User **Aktivierung anfragen** |
| [Mandat kündigen](mandate/mandat-kuendigen.md) | Knöpfe **Kündigen** und **Kündigung zurücknehmen** im Mandat |
| [Mandat archivieren](mandate/mandat-archivieren.md) | Knöpfe **Archivieren** und **Reaktivieren** im Mandat |
| [Befunde der Datenprüfungen bearbeiten](../datenqualitaet/befunde-bearbeiten.md) | App **Datenqualität › Befunde**, Knöpfe **Übernehmen** und **Verwerfen** auch für mehrere ausgewählte Befunde |
| [Datenprüfungen einstellen](../datenqualitaet/pruefungen-einstellen.md) | **Datenqualität › Konfiguration › Prüfungen** (atrion Administrator), Knopf **Jetzt prüfen** für die ausgewählten Prüfungen |
| [Stammdaten eines aktiven Mandats ändern](mandate/mandat-anlegen.md#hinweise) | Knopf **Stammdaten ändern** im Mandat |
| [Kontakt anlegen](kontakte-und-parteien/kontakt-anlegen.md) | **Verwaltung › Kontakte › Kontakte › Neu** |
| [Kontakt ansehen](kontakte-und-parteien/kontakt-ansehen.md) | **Verwaltung › Kontakte › Kontakte**; aus der App **Kontakte** mit **In atrion öffnen** |
| [Kontakt pflegen](kontakte-und-parteien/kontakt-pflegen.md) | **Verwaltung › Kontakte › Kontakte**, Felder **E-Mail**, **Telefon** und **Website**, Reiter **Adressen und Kommunikation** |
| [Ansprechpersonen einer Firma](kontakte-und-parteien/ansprechpersonen.md) | Reiter **Ansprechpersonen** einer Firma, Knopf **Ansprechperson hinzufügen** |
| [Beziehungen zwischen Kontakten](kontakte-und-parteien/beziehungen.md) | Reiter **Beziehungen** eines Kontakts, Knöpfe **Beziehung hinzufügen**, **Beenden** und **Korrigieren** |
| [Partei erfassen](kontakte-und-parteien/partei-anlegen.md) | **Verwaltung › Kontakte › Parteien › Neu** |
| [Parteien ansehen](kontakte-und-parteien/parteien.md) | **Verwaltung › Kontakte › Parteien** |
| [Verwaltungen](organisation/verwaltungen.md) | **Verwaltung › Mandate › Verwaltungen** |
| [Verwaltung anlegen](organisation/verwaltung-anlegen.md) | **Verwaltung › Mandate › Verwaltungen › Neu** |
| [Portfolio: Liegenschaften, Gebäude, Objekte, Eigentum, Leerstand](bestand/index.md) | **Verwaltung › Portfolio** |
| [Mietverträge: Mietpartei, Mietzins, Kaution, Kündigung, Mieterspiegel](mietvertraege/index.md) | **Verwaltung › Mietverträge** |
| [Soll-Mietzins](bestand/soll-mietzins.md) | Reiter **Mietzins** im Objekt, **Verwaltung › Portfolio › Soll-Mietzinse** |
| [Objekt für den Mietvertrag](bestand/objekt-mietvertrag.md) | Reiter **Mietvertrag** im Objekt: Bezeichnung, Nebenräume, Mitbenützung, Notiz |
| [Externe Nummern eines Objekts](bestand/externe-nummern.md) | Reiter **Schlüssel und Nummern** im Objekt |
| [Ausbau und Ausstattung eines Objekts](bestand/ausstattung.md) | Abschnitt **Ausbau** im Objekt, Filter in **Verwaltung › Portfolio › Objekte** |
| [Verteilschlüssel eines Objekts: Fläche, Wertquote, Übersteuerungen](bestand/index.md#schlussel) | Reiter **Schlüssel und Nummern** im Objekt, Reiter **Schlüssel** in der Liegenschaft |
| [Hypotheken einer Liegenschaft](bestand/index.md#finanzierung) | Reiter **Finanzen** in der Liegenschaft, nur zur Information |
| [Stockwerkeigentum: Eigentümer der Objekte, Hausansicht, Wertquoten](bestand/index.md#stockwerkeigentum) | Reiter **Eigentum** im Objekt und in der Liegenschaft, Schaltfläche **Wertquoten** in der Liegenschaft, **Verwaltung › StWE** |
| [EGID und EWID aus dem GWR](bestand/index.md#gwr) | Knöpfe **Im GWR suchen**, **EWID vorschlagen** und **Objekte aus dem GWR anlegen** im Gebäude, Filter **Ohne EGID** und **Ohne EWID** im **Portfolio** |
| [So hängt alles zusammen](organisation/index.md) | Verwaltungsfirma, Verwaltung, Mandat, Liegenschaft, Gebäude, Objekt |
| [Wer sieht was](../administration/berechtigungen/wer-sieht-was.md) | **Berechtigungen › Wer sieht was**, die Startseite der App |
| [Team anlegen](../administration/berechtigungen/team-anlegen.md) | **Berechtigungen › Teams › Neu** |
| [Personen einer Verwaltung](../administration/berechtigungen/personen-einer-verwaltung.md) | **Verwaltung › Mandate › Verwaltungen**, Reiter **Benutzer** |
| [Verwaltungen und Teams einer Person](../administration/berechtigungen/verwaltungen-einer-person.md) | **Berechtigungen › Benutzer** |
| [Stammdaten im Überblick](../stammdaten/stammdaten-uebersicht.md) | **Stammdaten**, alle Listen (atrion Administrator) |
| [Stammdaten ansehen](../stammdaten/stammdaten-ansehen.md) | **Stammdaten › Kontakte, Mandate, Parteien, Portfolio** (atrion Administrator) |
| [Stammdaten pflegen](../stammdaten/stammdaten-pflegen.md) | **Stammdaten ›** Liste **› Neu** |
| [Postleitzahlen, Gemeinden, Bezirke und Strassen](../stammdaten/l10n_ch_locality.md) | **Stammdaten › Register**, nur lesen |
| [Bankenstamm](../stammdaten/l10n_ch_bank_master.md) | **Stammdaten › Register › Bankenstamm**, nur lesen |
| [Verlauf ansehen](../im-alltag/datensaetze-bearbeiten/verlauf-ansehen.md) | Reiter **Verlauf** in jedem Datensatz von atrion |

Oben in jedem Formular führen Knöpfe zu dem, was dazugehört, zum Beispiel im Mandat zur Verwaltung, zur Eigentümerschaft, zu den Liegenschaften, Gebäuden, Objekten und leeren Objekten, in einer Partei zu ihren Kontakten, Liegenschaften und Mandaten und in einem Kontakt zu seinen Parteien und Liegenschaften. Jeder Knopf zeigt die Anzahl; gibt es nur einen Datensatz, öffnet er ihn direkt.

Jeder Datensatz in atrion hat den Reiter **Verlauf** mit seinen Änderungen und Ereignissen aus dem [Audit](../administration/audit/audit_trail.md): wann, wer, über welchen Kanal, vorher und nachher. Änderungen erscheinen dort etwa eine Minute nach dem Speichern.

Kontakte, Parteien, Mandate, Liegenschaften, Gebäude und Objekte werden nie gelöscht, nur archiviert; einzig eine Fehlerfassung lässt sich löschen, mit der Rolle **atrion Administrator**, in der Oberfläche und über die Schnittstelle (`delete_mistake`). Spricht etwas gegen das Archivieren, nennt atrion alle Gründe auf einmal in einer nummerierten Liste, auch beim Knopf **Archivieren** unter **Aktionen** in einer Liste und über die Schnittstelle.

Alles, was du in der Oberfläche tust, können angebundene Programme und KI-Assistenten über die [atrion API](../../api/atrion_api.md) ebenso tun, mit denselben Regeln und Rechten.

## Einstellungen

Unter **Verwaltung › Einstellungen** legst du als atrion Administrator fest, welche Nummer die nächste neue Verwaltung, das nächste neue Mandat und die nächste neue Liegenschaft bekommt:

| Einstellung | Bedeutung |
|---|---|
| **Nächste Verwaltungsnummer** | Nummer der nächsten neuen Verwaltung (Standard ab 1) |
| **Nächste Mandatsnummer** | Nummer des nächsten neuen Mandats (Standard ab 1001) |
| **Nächste Liegenschaftsnummer** | Nummer der nächsten neuen Liegenschaft (Standard ab 1) |

Vergebene Nummern überspringt atrion. In derselben Liste stehen die Einstellungen zum [Datenschutz](../administration/datenschutz/atrion_privacy.md). Eine Einstellung hat eine Vorgabe und einen Wert für die ganze Instanz; wo es sinnvoll ist, auch einen eigenen Wert je Mandat. Jede Änderung steht im Audit. Die Firma, die verwaltet, ist die Hauptfirma der Datenbank. Wie lange ein Mandat aufbewahrt wird, steht im Mandat (Standard 10 Jahre).

## Rechte

| Rolle | Darf |
|---|---|
| **atrion User** | Mandate, Parteien, Kontakte und das Portfolio ansehen, anlegen und bearbeiten, Kontakte und Parteien archivieren, Fehlerfassungen mit einer Notiz korrigieren, die Aktivierung eines Mandats oder einer Liegenschaft anfragen, die Register unter **Stammdaten** ansehen; sieht die Mandate der eigenen Verwaltungen (siehe [Berechtigungen](../administration/berechtigungen/index.md)) und die selbst eröffneten, solange sie im Entwurf sind |
| **atrion Administrator** | zusätzlich Mandate aktivieren, kündigen, archivieren und reaktivieren, irrtümlich Erfasstes mit **Fehlerfassung löschen** entfernen, zum Beispiel Parteien, Mietverträge, Hypotheken und Übersteuerungen von Schlüsseln, Verwaltungen pflegen, die Stammdaten-Listen sehen und pflegen, Datenprüfungen einstellen und starten und die Apps **Berechtigungen**, **API** und **MCP** nutzen, mit ihren Aufrufen im Audit-Protokoll; sieht alle Mandate |

Welche Mandate jemand sieht, hängt nur von diesen Rechten ab, nicht vom Firmenwechsler oben rechts. Ein dort gewähltes Mandat setzt in den Listen **Kontakte**, **Parteien**, **Mandate**, **Liegenschaften**, **Gebäude**, **Objekte**, **Eigentümer der Objekte** und **Befunde** nur den Filter **Gewählte Mandate**. Du nimmst ihn in der Suche weg, um alles aus deinen Mandaten zu sehen; ist oben rechts nur die Verwaltungsfirma gewählt oder sind alle Einträge angehakt, öffnen sich die Listen ohne ihn und zeigen alles. Kontakte und Parteien bleiben ein gemeinsames Adressbuch: Ein neuer Kontakt ohne Mandat erscheint, sobald du den Filter wegnimmst. Der Filter **Ohne Mandat** zeigt die Kontakte, die zu keinem Mandat gehören.

Die Rolle setzt du unter [Zugriffsrechte setzen](../administration/zugriffsrechte-setzen.md) im Bereich **atrion**. Das Konto der Administration bekommt mit atrion auch **Audit: Administrieren**, damit es das ganze Audit mit Konfiguration sieht. Persönliche Angaben wie Geburtsdatum oder Nationalität sehen nur Personen mit dem entsprechenden Recht.
