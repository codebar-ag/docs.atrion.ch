---
description: "Die App Datenqualität: atrion prüft Kontakte, Bankverbindungen, Adressen, Gebäude und Mietverträge im Hintergrund und listet, was jemand ansehen sollte."
---

# Datenqualität

atrion prüft deine Daten im Hintergrund, zum Beispiel Adressen gegen das Strassenverzeichnis der Post oder Gebäude gegen das GWR. Was auffällt, steht als **Befund** in der App **Datenqualität**. Du siehst ihn an, übernimmst einen Vorschlag oder verwirfst ihn.

<div class="atrion-karten" markdown>
[**Befunde bearbeiten** Befunde ansehen, einen Vorschlag übernehmen oder einen Befund verwerfen.](befunde-bearbeiten.md)
[**Prüfungen einstellen** Prüfungen ein- und ausschalten, ihr Intervall setzen und eine oder mehrere sofort prüfen.](pruefungen-einstellen.md)
</div>

## Die Prüfungen

| Kategorie | Prüfung | Was sie findet | Quelle |
|---|---|---|---|
| Bankverbindungen | **Bank der IBAN** | Die Bank ist fusioniert, nicht mehr gültig oder die IID unbekannt. | SIX |
| Bankverbindungen | **IBAN und QR-IBAN** | QR-IBAN als gewöhnliches Konto erfasst, falsche Prüfziffer. | |
| Bankverbindungen | **Bankkonten der Mandate** | Konto des Mandats noch nicht bestätigt oder auf einen anderen Namen, Mandat ohne eigenes Bankkonto, Bankjournal ohne Bankkonto. | |
| Gemeinden und Ortschaften | **Postadressen** | Unbekannte PLZ, Strasse oder Hausnummer, andere Schreibweise. | Post |
| Gemeinden und Ortschaften | **Aufgehobene Gemeinden** | Die Gemeinde gibt es nicht mehr, mit der Gemeinde, in der sie aufging. | BFS |
| Gemeinden und Ortschaften | **PLZ, Ort und Kanton** | Ort oder Kanton passen nicht zur PLZ, die PLZ gilt nicht mehr. | swisstopo |
| Handelsregister | **Handelsregister** | Firma gelöscht oder in Liquidation, Name, Adresse, Rechtsform, Handelsregisternummer oder Sitz anders. | ZEFIX |
| Handelsregister | **UID-Vorschlag** | Firmen ohne UID, für die ZEFIX genau einen Eintrag mit diesem Namen kennt. | ZEFIX |
| Handelsregister | **Doppelte UID** | Firmen mit derselben UID. | |
| Handelsregister | **MWST-Nummer** | Mandat mehrwertsteuerpflichtig, aber nicht eingetragen oder gelöscht, oder umgekehrt. | UID-Register (BFS) |
| Gebäude und Objekte | **Fehlende GWR-Kennungen** | Gebäude ohne EGID und Objekte ohne EWID, mit Vorschlag aus dem GWR. | GWR |
| Gebäude und Objekte | **Gebäude** | EGID unbekannt oder abgebrochen, Adresse, Baujahr oder Geschosse anders. | GWR |
| Gebäude und Objekte | **Objekte** | Zimmer oder Fläche anders als die Wohnung im GWR. | GWR |
| Gebäude und Objekte | **EGRID** | EGRID der Liegenschaft fehlt oder weicht von der amtlichen Vermessung ab. | GWR |
| Gebäude und Objekte | **Wertquoten** | Liegenschaften im Stockwerkeigentum, deren Wertquoten der Objekte nicht 1000 ‰ ergeben. | |
| Mietverträge | **Definitiver Mietzins** | Aktive Mietverträge ohne Mietzins oder nur mit einem provisorischen. | |
| Mietverträge | **Mietzinsbasis** | Referenzzinssatz, Indexstand oder Kostenstand fehlt. | |
| Mietverträge | **Höchstbetrag der Kaution** | Aktive Mietverträge für Wohnraum, deren Kautionen über drei Bruttomietzinsen liegen, mit Betrag und Höchstbetrag. Ist der Grund erfasst, erscheint der Vertrag nicht. | |
| Mietverträge | **Tag der Kaution** | Aktive Mietverträge mit einer geleisteten Kaution, deren Tag niemand kennt, mit dem Betrag. | |
| Mietverträge | **Befristung abgelaufen** | Die Befristung ist vorbei, ohne Kündigung und ohne späteren Vertrag für das Objekt. Ein Entwurf zählt als späterer Vertrag. | |
| Kontakte | **Telefon und E-Mail** | Ungültige Nummern und Adressen, oben im Kontakt wie unter **Weitere Kommunikation**, oder nicht im Format, das atrion verwendet. | |
| Kontakte | **Personen** | Verstorbene, die noch Mitglied oder Eigentümer sind, abgelaufene Aufenthaltsbewilligungen. | |
| Kontakte | **Mögliche Dubletten** | Kontakte mit gleichem Namen und gleicher Adresse. | |

Die beiden Prüfungen mit ZEFIX sind am Anfang ausgeschaltet, weil sie den Zugang zu ZEFIX brauchen. Alle anderen laufen von Anfang an.

## Bankkonten der Mandate bestätigen

Eine Rechnung eines Mandats lässt sich erst buchen, wenn sein Bankkonto bestätigt ist. atrion bestätigt keines von selbst: Eine Person vergleicht die IBAN mit einem Dokument der Bank, zum Beispiel einem Kontoauszug, und bestätigt das Konto.

Du bestätigst ein Konto dort, wo du gerade arbeitest:

| Wo | Knopf |
|---|---|
| Mandat, Reiter **Bank** | **Bestätigen** in der Zeile des Kontos |
| Kontakt der Firma des Mandats, Reiter **Bank** | **Bestätigen** in der Zeile des Kontos |
| **Datenqualität › Befunde**, Filter **Konto nicht bestätigt** | **Konten bestätigen**, im Befund oder oben in der Liste für mehrere zusammen |

1. Öffne das Mandat und den Reiter **Bank**. Er zeigt die Konten, die heute gelten, mit **Inhaber**, **IBAN**, **Bank** und **Bestätigt**. Mit **Konten bearbeiten** kommst du zum Kontakt, auf dem du Konten erfasst und korrigierst.

    ![Reiter Bank eines Mandats mit einem Konto, das noch nicht bestätigt ist](../../assets/screenshots/mandatskonten/01-mandat.png)

2. Vergleiche die IBAN mit dem Dokument der Bank und klicke **Bestätigen**. Bei Konten von Mietparteien und Lieferanten gibt es den Knopf nicht.
3. Der Dialog zählt die Konten, die du bestätigst, und listet sie auf. Konten, die er weglässt, stehen einzeln mit dem Grund unter **Diese Konten können nicht bestätigt werden**. Klicke **Konten bestätigen**.

    ![Ein Bankkonto bestätigen](../../assets/screenshots/mandatskonten/02-bestaetigen.png)

Danach dürfen die Konten auf den Rechnungen der Mandate stehen, und Zahlungen dürfen auf sie gehen. Das Audit hält fest, wer bestätigt hat, und der Befund ist erledigt.

| Was du siehst | Was du tust |
|---|---|
| Statt des Dialogs erscheint eine Meldung, wer bestätigen kann | Bestätigen darf **atrion Administrator** und wer das Recht **Bankkonto validieren** hat. Die Meldung nennt die Personen. Das einzelne Recht vergibt die Systemadministration beim Benutzer, unter **Einstellungen › Benutzer**. |
| «Das Konto hat eine andere IBAN als die, die du verglichen hast: …» | Jemand hat die IBAN geändert, während der Dialog offen war. Vergleiche sie noch einmal mit dem Dokument der Bank und bestätige dann. |
| «… lautet auf …, nicht auf …» | Korrigiere den Inhaber im Kontakt, oder beende das Konto dort in der Spalte **Gültig bis**. Sie ist am Anfang [ausgeblendet](../im-alltag/finden-und-ordnen/spalten-anpassen.md). |
| «… wird nicht mehr verwendet» | Das Konto ist beendet. Bestätige das Konto, das heute gilt. |
| Befund **Mandat ohne eigenes Bankkonto** | Erfasse das Konto im Kontakt des Mandats, Reiter **Bank**. |
| Befund **Bankjournal des Mandats ohne Bankkonto** | Wähle das Konto im Bankjournal. **Zum Journal** im Befund führt dorthin, wenn du die Buchhaltung verwalten darfst. |

![Die Meldung nennt die Personen mit dem Recht](../../assets/screenshots/mandatskonten/03-wer-kann-bestaetigen.png)

Mandate im Entwurf prüft atrion noch nicht, ihre Konten bestätigst du auf dem Mandat oder im Kontakt. Über die Schnittstelle: `mandate_bank_account_search`, `mandate_bank_account_read` und `mandate_bank_account_confirm`. Beim Bestätigen gibst du die `iban` mit, die du mit dem Dokument der Bank verglichen hast.
