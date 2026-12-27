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
| Mietverträge | **Befristung abgelaufen** | Die Befristung ist vorbei, ohne Kündigung und ohne späteren Vertrag für das Objekt. Ein Entwurf zählt als späterer Vertrag. | |
| Kontakte | **Telefon und E-Mail** | Ungültige Nummern und Adressen, oben im Kontakt wie unter **Weitere Kommunikation**, oder nicht im Format, das atrion verwendet. | |
| Kontakte | **Personen** | Verstorbene, die noch Mitglied oder Eigentümer sind, abgelaufene Aufenthaltsbewilligungen. | |
| Kontakte | **Mögliche Dubletten** | Kontakte mit gleichem Namen und gleicher Adresse. | |

Die beiden Prüfungen mit ZEFIX sind am Anfang ausgeschaltet, weil sie den Zugang zu ZEFIX brauchen. Alle anderen laufen von Anfang an.
