---
modul: l10n_ch_bank_master
version: 20.0.1.33.0
quelle: f191fce9
description: "Bankenstamm: alle Banken der Schweiz aus dem Bankenstamm von SIX in atrion, monatlich aktualisiert; die Bank folgt aus der IBAN."
---

# Bankenstamm

Alle Banken und Finanzinstitute der Schweiz und von Liechtenstein aus dem Bankenstamm von SIX, jeden Monat aktuell. Aus der IBAN eines Bankkontos folgt die Bank.

## Zweck

Jede Schweizer und Liechtensteiner IBAN enthält an der 5. bis 9. Stelle die Nummer ihrer Bank, die IID (früher Bankenclearing-Nummer). Der Bankenstamm von SIX nennt zu jeder IID den Namen, die Adresse, den BIC und die Teilnahme am Zahlungsverkehr. Fusioniert eine Bank, steht die Nachfolgerin darin.

Erfasst du bei einem Kontakt ein Bankkonto mit Schweizer oder Liechtensteiner IBAN, setzt atrion die Bank, ihren Namen, den BIC, die Adresse und die Clearing-Nummer selbst. Das Land des Kontos ist das der Bank, auch wenn der Kontakt im Ausland wohnt; trägst du ein anderes Land ein, bleibt es. Ein Hinweis beim Bankkonto zeigt, wenn etwas zu beachten ist:

| Hinweis | Bedeutung |
|---|---|
| QR-IBAN | Die IBAN ist eine QR-IBAN und dient nur dem Empfang von Zahlungen mit QR-Referenz. Als Bank gilt die Bank, der die QR-IID gehört. |
| Bank fusioniert | Die Bank ist in einer anderen aufgegangen. Die IBAN bleibt gültig, die Angaben der Nachfolgerin gelten; frag bei Gelegenheit nach der neuen IBAN. |
| Bank nicht mehr gültig | Die Bank steht nicht mehr im Bankenstamm oder ist in Liquidation. |
| Bank unbekannt | Die IID steht nicht im Bankenstamm, zum Beispiel wegen eines Tippfehlers. |

Nach jeder Aktualisierung verknüpft atrion auch bestehende Bankkonten, die noch keine Bank haben. Namen, BIC und Adresse ersetzt atrion nur, wenn sie leer sind oder noch von der Bank stammen; was du selbst eingetragen hast, bleibt.

## Installation

Wird mit [atrion](../verwaltung/atrion.md) automatisch installiert, die Vorprüfung zählt die App zu den nötigen Modulen. Die App selbst hängt nicht von atrion ab und lässt sich auch in einer anderen Odoo-Datenbank nutzen.

Gleich nach der Installation lädt die App den Bankenstamm zum ersten Mal, danach einmal im Monat den neusten Stand. Dafür muss der Server `api.six-group.com` erreichen; das richtet dein Hosting-Partner ein. Bis zum ersten Laden meldet die Vorprüfung eine Warnung.

## Funktionen

| Funktion | Wo |
|---|---|
| Banken ansehen und suchen, nach IID, Name oder BIC; mit Fusionen, Hauptsitz und Bankkonten | **Stammdaten › Register › Bankenstamm** |
| Protokoll der Aktualisierungen, Aktualisierung von Hand starten | **Schweizer Register › Quellen › Bankenstamm** |
| Bank aus der IBAN, mit Hinweis | Bankkonto eines Kontakts in **Verwaltung › Kontakte › Kontakte**, Reiter **Bank** |
| Bankkonten mit fusionierter, ungültiger oder unbekannter Bank und QR-IBAN finden | Filter in der Liste der Bankkonten von Odoo (**Kontakte › Konfiguration › Bankkonten**) |

Die App **Schweizer Register** auf dem Startbildschirm sehen nur Administratoren der Einstellungen. Sie hat zwei Menüs: **Quellen** mit den Aktualisierungen der **Ortschaften und Gemeinden**, des **Landesindexes** und des **Bankenstamms** und dem **Referenzzinssatz**, und **Einstellungen**. atrion zeigt unter **Stammdaten › Register** nur die Liste der Banken; aktualisiert wird ausschliesslich in **Schweizer Register**.

Der Bankenstamm ist nur zum Lesen da: Ändern kann ihn nur die Aktualisierung. Verschwundene und fusionierte Banken werden archiviert, nie gelöscht. Angebundene Programme und KI-Assistenten lesen den Bankenstamm über die [atrion API](../../api/referenz/stammdaten/index.md) und die [MCP-Werkzeuge](../../mcp/werkzeuge/stammdaten.md); das Werkzeug `bank_lookup_iban` nennt zu einer IBAN die Bank und den Hinweis, ohne etwas zu speichern.

Quelle der Daten ist der Bankenstamm von SIX Interbank Clearing. Der BIC gehört SWIFT; SIX veröffentlicht ihn mit dessen Zustimmung im Bankenstamm.

## Einstellungen

Unter **Einstellungen › Schweizer Register**, Block **Bankenstamm**:

| Einstellung | Bedeutung |
|---|---|
| **Automatisch aktualisieren** | Aktualisierung ein oder aus (Standard ein), täglich, wöchentlich oder monatlich (Standard monatlich), mit dem Tag der nächsten Aktualisierung |
| **Jetzt aktualisieren** | Startet die Aktualisierung sofort |
| **Aktualisierungen** | Das Protokoll aller Läufe mit neuen, geänderten, fusionierten und archivierten Banken |

Jede Änderung, die eine Aktualisierung am Bankenstamm macht, steht im [Audit](../administration/audit/audit_trail.md) mit dem Lauf, aus dem sie kommt.

Eine Aktualisierung bricht ab, ohne etwas zu ändern, wenn die neue Datei deutlich weniger Banken enthält als die bisherige; so macht eine unvollständige Datei den Bankenstamm nicht leer.

## Rechte

| Rolle | Darf |
|---|---|
| **atrion User** | Bankenstamm ansehen; die Bank folgt bei jedem Bankkonto, das er erfasst |
| **Administrator der Einstellungen** | zusätzlich in der App **Schweizer Register** das Protokoll der Aktualisierungen ansehen und eine Aktualisierung starten, und die Einstellungen ändern |
