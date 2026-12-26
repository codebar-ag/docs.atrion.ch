---
modul: atrion
version: 20.0.3.0.0
quelle: 04a4eee
description: "Die App atrion: Mandate, Parteien, Kontakte, Verwaltungen und Stammdaten der Liegenschaftsverwaltung auf Odoo."
---

# atrion

Das Herz der Liegenschaftsverwaltung: Mandate, die Kontakte und Parteien, denen sie gehören, und die Organisation deiner Verwaltung.

## Zweck

Mit atrion führst du die Mandate deiner Verwaltung vom Entwurf bis zum Archiv, mit dem Rechtsträger, der Verwaltung und jedem Statuswechsel im Verlauf. Kontakte sind Personen und Firmen mit Schweizer Adresse, Anrede, Kommunikation und Bankkonten. Parteien fassen Kontakte zusammen, zum Beispiel ein Ehepaar oder eine Erbengemeinschaft, mit Rolle und Anteil jedes Mitglieds.

| App auf der Startseite | Was darin steht |
|---|---|
| **Verwaltung** | **Übersicht**, **Portfolio** (Mandate, Liegenschaften, Gebäude, Objekte und Datenqualität), **StWE** (Liegenschaften im Stockwerkeigentum und Eigentümer der Objekte) und **Kontakte** (Kontakte und Parteien); die App startet auf der Übersicht |
| **Administration** | **Stammdaten** (die Auswahllisten für Kontakte, Mandate, Parteien und das Portfolio und die amtlichen **Register** der Schweiz), **Zugriff** (Wer sieht was, Benutzer, Teams und Verwaltungen), **Schnittstellen** (API, MCP und KI), **Überwachung** (Prüfungen, Vorprüfung und Audit) und **Einstellungen**; jede Person sieht nur, wofür sie ein Recht hat |

## Installation

Unter **Apps** nach *atrion* suchen und installieren. atrion bringt seine Bereiche als eigene Module mit und installiert sie alle: Grundlage (Verwaltungen, Teams, Rechte), Stammdaten, Kontakte und Parteien, Mandate, Portfolio und Datenqualität. Du installierst nur atrion. Vorher muss die Vorprüfung ganz grün sein: atrion prüft das bei der Installation selbst und installiert sich nicht, solange ein Punkt rot ist. Es ist Schritt 3 der Einrichtung und braucht unter anderem das [Audit](../administration/audit/audit_trail.md), [Firma oder Person](kontakte-und-parteien/partner_company_manual.md), die Schweizer Apps für [Personendaten](kontakte-und-parteien/l10n_ch_person.md), [Firmendaten](kontakte-und-parteien/l10n_ch_company.md), [Adressen](kontakte-und-parteien/l10n_ch_address.md), [Ortschaften und Gemeinden](../stammdaten/l10n_ch_locality.md) und den [Bankenstamm](../stammdaten/l10n_ch_bank_master.md), dazu die Schweizer Register für Firmen aus ZEFIX und Gebäude aus dem GWR.

## Funktionen

| Funktion | Wo |
|---|---|
| [Übersicht](uebersicht.md) | **Verwaltung › Übersicht**, die Startseite der App |
| [Mandate finden](mandate/mandate-finden.md) | **Verwaltung › Portfolio › Mandate** |
| [Mandat anlegen](mandate/mandat-anlegen.md) | **Verwaltung › Portfolio › Mandate › Neu** |
| [Mandat aktivieren](mandate/mandat-aktivieren.md) | Knopf **Aktivieren** im Mandat; als atrion User **Aktivierung anfragen** |
| [Mandat kündigen](mandate/mandat-kuendigen.md) | Knöpfe **Kündigen** und **Kündigung zurücknehmen** im Mandat |
| [Mandat archivieren](mandate/mandat-archivieren.md) | Knöpfe **Archivieren** und **Reaktivieren** im Mandat |
| [Befunde der Datenprüfungen bearbeiten](../datenqualitaet/befunde-bearbeiten.md) | **Verwaltung › Portfolio › Datenqualität**, Knöpfe **Übernehmen** und **Verwerfen** auch für mehrere ausgewählte Befunde |
| [Datenprüfungen einstellen](../datenqualitaet/pruefungen-einstellen.md) | **Administration › Überwachung › Prüfungen** (atrion Administrator), Knopf **Jetzt prüfen** für die ausgewählten Prüfungen |
| [Stammdaten eines aktiven Mandats ändern](mandate/mandat-anlegen.md#hinweise) | Knopf **Stammdaten ändern** im Mandat |
| [Kontakt anlegen](kontakte-und-parteien/kontakt-anlegen.md) | **Verwaltung › Kontakte › Kontakte › Neu** |
| [Kontakt ansehen](kontakte-und-parteien/kontakt-ansehen.md) | **Verwaltung › Kontakte › Kontakte** |
| [Kontakt pflegen](kontakte-und-parteien/kontakt-pflegen.md) | **Verwaltung › Kontakte › Kontakte**, Felder **E-Mail**, **Telefon** und **Website**, Reiter **Weitere Kommunikation** und **Adressen** |
| [Ansprechpersonen einer Firma](kontakte-und-parteien/ansprechpersonen.md) | Reiter **Ansprechpersonen** einer Firma, Knopf **Ansprechperson hinzufügen** |
| [Beziehungen zwischen Kontakten](kontakte-und-parteien/beziehungen.md) | Reiter **Beziehungen** eines Kontakts, Knöpfe **Beziehung hinzufügen**, **Beenden** und **Korrigieren** |
| [Partei erfassen](kontakte-und-parteien/partei-anlegen.md) | **Verwaltung › Kontakte › Parteien › Neu** |
| [Parteien ansehen](kontakte-und-parteien/parteien.md) | **Verwaltung › Kontakte › Parteien** |
| [Verwaltungen](organisation/verwaltungen.md) | **Administration › Zugriff › Verwaltungen** |
| [Verwaltung anlegen](organisation/verwaltung-anlegen.md) | **Administration › Zugriff › Verwaltungen › Neu** |
| [Portfolio: Liegenschaften, Gebäude, Objekte, Eigentum, Leerstand](bestand/index.md) | **Verwaltung › Portfolio** |
| [Soll-Mietzins](bestand/soll-mietzins.md) | Reiter **Mietzins** im Objekt, **Verwaltung › Portfolio › Mietzinse** |
| [Objekt für den Mietvertrag](bestand/objekt-mietvertrag.md) | Reiter **Mietvertrag** im Objekt: Bezeichnung, Nebenräume, Mitbenützung, Notiz |
| [Externe Nummern eines Objekts](bestand/externe-nummern.md) | Reiter **Externe Nummern** im Objekt |
| [Verteilschlüssel eines Objekts: Fläche, Wertquote, Übersteuerungen](bestand/index.md#schlussel) | Reiter **Schlüssel** im Objekt und in der Liegenschaft |
| [Hypotheken einer Liegenschaft](bestand/index.md#finanzierung) | Reiter **Finanzierung** in der Liegenschaft, nur zur Information |
| [Stockwerkeigentum: Eigentümer der Objekte, Hausansicht, Wertquoten](bestand/index.md#stockwerkeigentum) | Reiter **Eigentümer** im Objekt, Reiter **Stockwerkeinheiten** und Schaltfläche **Wertquoten** in der Liegenschaft, **Verwaltung › StWE** |
| [EGID und EWID aus dem GWR](bestand/index.md#gwr) | Knöpfe **Im GWR suchen**, **EWID vorschlagen** und **Objekte aus dem GWR anlegen** im Gebäude, Filter **Ohne EGID** und **Ohne EWID** im **Portfolio** |
| [So hängt alles zusammen](organisation/index.md) | Verwaltungsfirma, Verwaltung, Mandat, Liegenschaft, Gebäude, Objekt |
| [Wer sieht was](../administration/berechtigungen/wer-sieht-was.md) | **Administration › Zugriff › Wer sieht was** |
| [Team anlegen](../administration/berechtigungen/team-anlegen.md) | **Administration › Zugriff › Teams › Neu** |
| [Personen einer Verwaltung](../administration/berechtigungen/personen-einer-verwaltung.md) | **Administration › Zugriff › Verwaltungen**, Reiter **Benutzer** |
| [Verwaltungen und Teams einer Person](../administration/berechtigungen/verwaltungen-einer-person.md) | **Administration › Zugriff › Benutzer** |
| [Stammdaten im Überblick](../stammdaten/stammdaten-uebersicht.md) | **Administration › Stammdaten**, alle Listen (atrion Administrator) |
| [Stammdaten ansehen](../stammdaten/stammdaten-ansehen.md) | **Administration › Stammdaten › Kontakte, Mandate, Parteien, Portfolio** (atrion Administrator) |
| [Stammdaten pflegen](../stammdaten/stammdaten-pflegen.md) | **Administration › Stammdaten ›** Liste **› Neu** |
| [Postleitzahlen, Gemeinden, Bezirke und Strassen](../stammdaten/l10n_ch_locality.md) | **Administration › Stammdaten › Register**, nur lesen |
| [Bankenstamm](../stammdaten/l10n_ch_bank_master.md) | **Administration › Stammdaten › Register › Bankenstamm**, nur lesen |
| [Verlauf ansehen](../im-alltag/datensaetze-bearbeiten/verlauf-ansehen.md) | Reiter **Verlauf** in jedem Datensatz von atrion |

Oben in jedem Formular führen Knöpfe zu dem, was dazugehört, zum Beispiel im Mandat zur Verwaltung, zur Eigentümerschaft, zu den Liegenschaften, Gebäuden, Objekten und leeren Objekten, in einer Partei zu ihren Kontakten, Liegenschaften und Mandaten und in einem Kontakt zu seinen Parteien und Liegenschaften. Jeder Knopf zeigt die Anzahl; gibt es nur einen Datensatz, öffnet er ihn direkt.

Jeder Datensatz in atrion hat den Reiter **Verlauf** mit seinen Änderungen und Ereignissen aus dem [Audit](../administration/audit/audit_trail.md): wann, wer, über welchen Kanal, vorher und nachher. Änderungen erscheinen dort etwa eine Minute nach dem Speichern.

Kontakte, Parteien, Mandate, Liegenschaften, Gebäude und Objekte werden nie gelöscht, nur archiviert; einzig eine Fehlerfassung lässt sich löschen. Spricht etwas gegen das Archivieren, nennt atrion alle Gründe auf einmal in einer nummerierten Liste, auch beim Knopf **Archivieren** unter **Aktionen** in einer Liste und über die Schnittstelle.

Alles, was du in der Oberfläche tust, können angebundene Programme und KI-Assistenten über die [atrion API](../../api/atrion_api.md) ebenso tun, mit denselben Regeln und Rechten.

## Einstellungen

Unter **Einstellungen › atrion**, Block **Nummernvergabe**, legst du fest, welche Nummer die nächste neue Verwaltung, das nächste neue Mandat und die nächste neue Liegenschaft bekommt:

| Einstellung | Bedeutung |
|---|---|
| **Verwaltungsnummern** | Nummer der nächsten neuen Verwaltung (Standard ab 1) |
| **Mandatsnummern** | Nummer des nächsten neuen Mandats (Standard ab 1001) |
| **Liegenschaftsnummern** | Nummer der nächsten neuen Liegenschaft (Standard ab 1) |

Vergebene Nummern überspringt atrion. Die Firma, die verwaltet, ist die Hauptfirma der Datenbank. Wie lange ein Mandat aufbewahrt wird, steht im Mandat (Standard 10 Jahre).

## Rechte

| Rolle | Darf |
|---|---|
| **atrion User** | Mandate, Parteien, Kontakte und das Portfolio ansehen, anlegen und bearbeiten, die Aktivierung eines Mandats oder einer Liegenschaft anfragen; sieht die Mandate der eigenen Verwaltungen (siehe [Berechtigungen](../administration/berechtigungen/index.md)) und die selbst eröffneten, solange sie im Entwurf sind |
| **atrion Administrator** | zusätzlich Mandate aktivieren, kündigen, archivieren und reaktivieren, Mitgliedschaften korrigieren, Eigentümer von Objekten korrigieren, irrtümlich erfasste Parteien, Hypotheken und Übersteuerungen von Schlüsseln löschen, Verwaltungen pflegen, die Stammdaten-Listen sehen und pflegen, Datenprüfungen einstellen und starten und die App **Administration** nutzen, auch **API** und **MCP** mit ihren Aufrufen im Audit-Protokoll; sieht alle Mandate |

Welche Mandate jemand sieht, hängt nur von diesen Rechten ab, nicht vom Firmenwechsler oben rechts. Ein dort gewähltes Mandat setzt in den Listen **Kontakte**, **Parteien**, **Mandate**, **Liegenschaften**, **Gebäude**, **Objekte**, **Eigentümer der Objekte** und **Befunde** nur den Filter **Gewählte Mandate**. Du nimmst ihn in der Suche weg, um alles aus deinen Mandaten zu sehen; ist oben rechts nur die Verwaltungsfirma gewählt, zeigt er alles. Kontakte und Parteien bleiben ein gemeinsames Adressbuch: Ein neuer Kontakt ohne Mandat erscheint, sobald du den Filter wegnimmst. Der Filter **Ohne Mandat** zeigt die Kontakte, die zu keinem Mandat gehören.

Die Rolle setzt du unter [Zugriffsrechte setzen](../administration/zugriffsrechte-setzen.md) im Bereich **atrion**. Das Konto der Administration bekommt mit atrion auch **Audit: Administrieren**, damit es das ganze Audit mit Konfiguration sieht. Persönliche Angaben wie Geburtsdatum oder Nationalität sehen nur Personen mit dem entsprechenden Recht.
