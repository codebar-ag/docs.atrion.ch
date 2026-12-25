---
modul: l10n_ch_company
version: 20.0.1.18.0
quelle: 7b7a11a
description: "Schweizer Firmendaten: UID mit Prüfziffer, Handelsregisternummer und die amtlichen Rechtsformen."
---

# Schweizer Firmendaten

Firmendaten eines Kontakts so, wie das Handelsregister und das UID-Register sie kennen.

## Zweck

Eigentümerinnen, Handwerker und Versicherungen sind oft Firmen. Diese App gibt jedem Kontakt die Unternehmens-Identifikationsnummer (UID), die Handelsregisternummer und die Rechtsform aus der amtlichen Liste des Bundesamts für Statistik. Sie enthält nichts, was nur atrion braucht, und lässt sich in jeder Schweizer Odoo-Instanz einsetzen.

## Installation

Wird mit [atrion](../atrion.md) automatisch installiert.

## Funktionen

| Funktion | Wo |
|---|---|
| [Firmendaten erfassen](kontakt-anlegen.md) | Kontakt in **Verwaltung › Kontakte › Kontakte**, Reiter **Firma**; in den anderen Apps bei der Funktion |
| [Firmendaten ansehen](kontakt-ansehen.md) | Kontakt, Reiter **Firma** |
| [Rechtsformen ansehen](../../stammdaten/stammdaten-ansehen.md) | **Administration › Stammdaten › Kontakte › Rechtsformen** |

Was die App mitbringt:

- **UID** im Format CHE-123.456.789. atrion prüft die Prüfziffer und nimmt die Nummer auch ohne Punkte und Bindestrich an. Hat ein Kontakt eine Schweizer Mehrwertsteuernummer (CHE-123.456.789 MWST) und noch keine UID, übernimmt atrion sie von dort. Die UID steht dort, wo Odoo sie auch für die elektronische Rechnung braucht.
- **Handelsregisternummer**, zum Beispiel CH-020.3.012.345-6.
- **Rechtsform** aus der amtlichen Liste mit 38 Rechtsformen und ihrem vierstelligen Code, zum Beispiel Aktiengesellschaft (0106). Bei jeder steht, ob sie im Handelsregister eingetragen wird.

In der Kontaktsuche findest du eine Firma über ihre UID und gruppierst nach Rechtsform.

## Einstellungen

Keine. Die Liste der Rechtsformen kommt mit der App und lässt sich nicht ändern.

## Rechte

Alle, die Kontakte bearbeiten dürfen.
