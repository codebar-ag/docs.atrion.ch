---
modul: partner_company_manual
version: 20.0.1.0.1
quelle: f191fce9
description: "Firma oder Person: in atrion jeden Kontakt als Firma oder Person führen, auch einen Verein oder eine Firma ohne Mehrwertsteuernummer."
---

# Firma oder Person

Jeder Kontakt lässt sich als Firma oder als Person führen, auch ohne Mehrwertsteuernummer.

## Zweck

Odoo macht einen Kontakt nur dann zur Firma, wenn er eine Mehrwertsteuernummer hat. In der Liegenschaftsverwaltung gibt es aber viele Firmen ohne: Vereine, Stiftungen, Stockwerkeigentümergemeinschaften oder kleine Firmen unter der Steuergrenze. Mit dieser App wählst du selbst, ob ein Kontakt eine Firma oder eine Person ist.

## Installation

Wird mit [atrion](../atrion.md) automatisch installiert. Bestehende Kontakte behalten bei der Installation ihre Einstellung.

## Funktionen

| Funktion | Wo |
|---|---|
| [Firma oder Person wählen](firma-oder-person.md) | Kontakt in **Kontakte** (Person/Firma) oder **Verwaltung › Kontakte › Kontakte** (Schalter **Firma**) |

Eine Mehrwertsteuernummer macht aus einer Person in atrion keine Firma: Auch eine Privatperson kann mehrwertsteuerpflichtig sein. Das Formular unter **Verwaltung › Kontakte › Kontakte** zeigt die Nummer bei Personen und Firmen. Beim Import und über die Schnittstelle lässt sich die Art setzen. Fehlt sie bei einem neuen Kontakt mit Mehrwertsteuernummer, wird er mit Vor- oder Nachname zur Person, sonst zur Firma.

## Einstellungen

Keine.

## Rechte

Alle, die Kontakte bearbeiten dürfen.
