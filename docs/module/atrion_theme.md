---
modul: atrion_theme
version: 20.0.1.1.0
quelle: 686f89550f82205ea5e2122d05660f47bec2951f
---

# Atrion Theme

Gibt der Odoo-Oberfläche das Erscheinungsbild von Atrion.

## Zweck

Atrion soll wie Atrion aussehen und nicht wie ein Standard-Odoo: Farben, Schrift, Logo und Favicon kommen aus dem Atrion-Styleguide.

## Installation

Wird bei der Einrichtung einer Atrion-Instanz mitinstalliert. Hängt an `web` und `web_enterprise`.

## Funktionen

| Was | Wie |
|---|---|
| Farben | Navy als Hauptfarbe, Atrion-Statusfarben |
| Schrift | Outfit, lokal ausgeliefert (keine Google Fonts) |
| Favicon und Anmeldeseite | Atrion-Logo statt Odoo; «Powered by Odoo» und «Manage Databases» entfernt |
| Benutzermenü | Eintrag «Support» (Hilfe von odoo.com) entfernt |

## Einstellungen

Keine.

## Rechte

Gilt für alle Personen, keine eigenen Gruppen.

## Technik

| Teil | Inhalt |
|---|---|
| SCSS | `static/src/scss/primary_variables.scss` vor den Variablen von `web_enterprise`, `fonts.scss` |
| JavaScript | `static/src/js/user_menu.js` |
| Vorlagen | `views/webclient_templates.xml` (Favicon, Anmeldeseite) |
| Abhängigkeiten | `web`, `web_enterprise` |
