---
modul: l10n_ch_person
version: 20.0.1.18.0
quelle: 7b7a11a
description: "Schweizer Personendaten: Name, Geschlecht, Geburtsdatum, Heimatort, Zivilstand und Ausländerausweis mit amtlichen Codes, dazu die Anrede."
---

# Schweizer Personendaten

Personendaten eines Kontakts so, wie Schweizer Behörden und Register sie kennen, mit Anrede und Briefanrede in vier Sprachen.

## Zweck

Eine Liegenschaftsverwaltung braucht von Mieterinnen, Eigentümern und Erben mehr als einen Namen: Geburtsdatum, Nationalität, Heimatort, Zivilstand oder den Ausländerausweis mit seinem Ablauf. Diese App bringt diese Angaben in jeden Kontakt, mit den amtlichen Listen der Schweizer Standards eCH-0011 und eCH-0006. Sie enthält nichts, was nur atrion braucht, und lässt sich in jeder Schweizer Odoo-Instanz einsetzen.

## Installation

Wird mit [atrion](../atrion.md) automatisch installiert.

## Funktionen

| Funktion | Wo |
|---|---|
| [Personendaten erfassen](kontakt-anlegen.md) | Kontakt in **Verwaltung › Kontakte › Kontakte**, Reiter **Person**; in den anderen Apps ebenfalls Reiter **Person** |
| [Personendaten ansehen](kontakt-ansehen.md) | Kontakt, Reiter **Person** |
| [Listen ansehen](../../stammdaten/stammdaten-ansehen.md) | **Administration › Stammdaten › Kontakte**: Geschlechter, Zivilstände, Ausländerausweise |

Was die App mitbringt:

- **Name:** Vorname, Nachname, Rufname, akademischer Titel und Namenszusatz. Aus Vor- und Nachname entsteht der Name des Kontakts.
- **Geschlecht** nach eCH-0011: männlich, weiblich, unbestimmt.
- **Geburts- und Todesdatum**, **Nationalität**, **Heimatort** und **Heimatkanton**. Wer mehrere Heimatorte hat, trägt sie durch Komma getrennt ein; der Heimatkanton gehört zum ersten.
- **Zivilstand** nach eCH-0011, zum Beispiel ledig, verheiratet, eingetragene Partnerschaft oder aufgelöste Partnerschaft.
- **Ausländerausweis** nach eCH-0006 (B, C, Ci, F, G, L, N, S und weitere) mit Ablaufdatum und der Angabe, ob er nach dem Abkommen mit der EU/EFTA ausgestellt ist. Abgelaufene Ausweise lassen sich in der Suche filtern.
- **Anrede und Briefanrede** auf Deutsch, Französisch, Italienisch und Englisch, je nach Sprache des Kontakts, zum Beispiel «Sehr geehrte Frau Dr. Muster».

atrion prüft, dass das Geburtsdatum nicht in der Zukunft liegt, das Todesdatum nicht davor und der Heimatkanton ein Schweizer Kanton ist.

## Einstellungen

Keine. Die Listen kommen mit der App und lassen sich nicht ändern.

## Rechte

Geburts- und Todesdatum, Nationalität, Heimatort, Zivilstand, Arbeitgeber und Ausländerausweis sind heikle Personendaten. Sie sieht nur, wer die Gruppe **Personendaten** hat. In atrion haben sie alle mit der Rolle **atrion Benutzer** oder **atrion Administrator**. Ausserhalb von atrion vergibt die Administration die Gruppe einzeln; das Recht, Kontakte anzulegen, enthält sie nicht.
