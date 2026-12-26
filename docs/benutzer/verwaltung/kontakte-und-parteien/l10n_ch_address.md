---
modul: l10n_ch_address
version: 20.0.1.18.0
quelle: 7b7a11a
description: "Schweizer Adressen: c/o, Postfach, Hausnummerzusatz, Adressblock nach den Regeln der Post, Adressarten mit Gültigkeit und Umzüge."
---

# Schweizer Adressen

Adressen so, wie die Schweizerische Post sie verlangt, mit mehreren Adressen pro Kontakt und ihrer Gültigkeit.

## Zweck

Briefe einer Verwaltung gehen an Korrespondenzadressen, Rechnungen an Rechnungsadressen, Auszahlungen an andere Adressen, und Mieter ziehen um. Diese App gibt jedem Kontakt den Adressblock nach den Regeln der Post und weitere Adressen mit Art und Gültigkeit. Sie enthält nichts, was nur atrion braucht, und lässt sich in jeder Schweizer Odoo-Instanz einsetzen.

## Installation

Wird mit [atrion](../atrion.md) automatisch installiert. Bei der Installation bekommt jeder bestehende Kontakt seinen Adressblock.

## Funktionen

| Funktion | Wo |
|---|---|
| [Adresse erfassen](kontakt-anlegen.md) | Kontakt in **Verwaltung › Kontakte › Kontakte**; in den anderen Apps Reiter **Schweizer Adresse** |
| [Weitere Adressen pflegen](kontakt-pflegen.md) | Kontakt, Reiter **Adressen** |
| [Adressarten ansehen](../../stammdaten/stammdaten-ansehen.md) | **Administration › Stammdaten › Kontakte › Adressarten** |

Was die App mitbringt:

- **Adressfelder:** Hausnummerzusatz (12a), c/o, Postfach mit oder ohne Nummer.
- **Adressblock** nach den Regeln der Post: Name, Namenszusatz, c/o, Strasse, Postfach auf der zweitletzten Zeile, Postleitzahl und Ort, bei Adressen im Ausland das Land. Das Wort für das Postfach folgt der Sprache des Kontakts (Postfach, Case postale, Casella postale). Hat der Block mehr als sechs Zeilen, zeigt atrion eine Warnung. Mit **Adressblock von Hand** bleibt der Block so, wie du ihn eingibst.
- **Adressarten:** Korrespondenz, Rechnung, Lieferung, Auszahlung und andere. Odoo findet Rechnungs- und Lieferadressen wie gewohnt.
- **Gültigkeit:** jede Adresse hat ein Gültig ab und ein Gültig bis. Korrespondenz- und Auszahlungsadressen eines Kontakts überschneiden sich nie; Rechnungs-, Liefer- und andere Adressen kann er beliebig viele haben. Fehlt eine gültige Rechnungsadresse, gilt die Korrespondenzadresse, sonst die Hauptadresse.
- **Umzug:** die neue Adresse gilt ab einem Datum, die alte bleibt als beendete Adresse erhalten.

## Einstellungen

Keine. Die Adressarten kommen mit der App und lassen sich nicht ändern.

## Rechte

Alle, die Kontakte bearbeiten dürfen.
