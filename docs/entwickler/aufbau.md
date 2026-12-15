---
description: "Wie atrion auf Odoo aufbaut: eigene Module, eine Odoo-Firma je Mandat, Kontakte in res.partner, Rollen, Operationen für Oberfläche, REST und MCP."
---

# atrion und Odoo

atrion ist keine eigene Plattform, sondern eine Reihe von Modulen für Odoo 20. Alles, was Odoo bereits gut kann, nutzt atrion direkt: Kontakte, Buchhaltung, Nachrichten, Rechte. atrion fügt nur hinzu, was eine Liegenschaftsverwaltung braucht.

```mermaid
flowchart TB
    subgraph Kanäle
        UI[Oberfläche]
        REST[REST-API<br>/api/atrion/v1]
        MCP[MCP-Server<br>/atrion/mcp]
    end
    UI --> OP
    REST --> OP
    MCP --> OP
    OP[Operationen<br>Rechte · Prüfung · Audit] --> M
    subgraph atrion-Module
        M[atrion.mandate · atrion.party<br>atrion.party.membership · Stammdaten]
    end
    M --> O
    subgraph Odoo
        O[res.company · res.partner<br>res.partner.bank · Buchhaltung · mail]
    end
```

## Module

| Modul | Aufgabe | Hängt ab von |
|---|---|---|
| `atrion_precheck` | Prüft, ob die Odoo-Instanz alles hat, was atrion braucht. | Odoo |
| `audit_trail` | Unveränderliches Protokoll: Änderungen, Anmeldungen, Ereignisse, Lesezugriffe. | Odoo |
| `partner_company_manual` | Jeder Kontakt kann Firma oder Person sein, mit oder ohne MWST-Nummer. | Odoo |
| `l10n_ch_person`, `l10n_ch_company`, `l10n_ch_address` | Schweizer Personendaten, Firmendaten und Adressen mit den amtlichen Codes; ohne atrion-Logik, für jede Schweizer Odoo-Instanz. | `contacts` |
| `l10n_ch_locality` | Amtliche Postleitzahlen (swisstopo), Gemeinden und Bezirke (BFS), monatlich abgeglichen; Ort, Kanton und Gemeinde folgen der Postleitzahl. Ohne Bezug zu atrion. | Odoo |
| `l10n_ch_bank_master` | Bankenstamm von SIX, monatlich abgeglichen; die Bank eines Bankkontos folgt aus der IBAN. Ohne Bezug zu atrion. | Odoo |
| `atrion` | Mandate, Parteien, Kontakte, Stammdaten, Operationen. | die Module oben, `contacts`, `l10n_ch` |
| `atrion_api` | REST, OAuth und MCP für die Operationen. | `atrion` |
| `atrion_permissions` | Teams und welche Personen für welche Verwaltung arbeiten. | `atrion` |
| `atrion_theme`, `atrion_feedback` | Erscheinungsbild und Rückmeldungen aus der Oberfläche. | Odoo |

Alle Module mit Abhängigkeiten stehen unter [Apps](apps.md); die Seite jeder App steht bei ihrem Bereich.

## Eine Firma je Mandat

Odoo führt Buchhaltung je Firma (`res.company`). Darum legt atrion für jedes Mandat eine eigene Firma an, mit dem Namen des Rechtsträgers, Land Schweiz und Währung CHF; Odoo lädt dafür den Schweizer Kontenplan. Das Mandat verweist mit `company_id` auf seine Firma, die Firma mit `atrion_mandate_id` zurück.

Die Verwaltung selbst ist genau eine Firma mit `atrion_is_management_company`. Wer ein Mandat sehen darf, hat dessen Firma in seinen erlaubten Firmen: So nutzt atrion Odoos Mehrfirmen-Regeln, statt eigene zu bauen.

## Kontakte und Parteien

Personen und Firmen sind Odoo-Kontakte (`res.partner`). atrion ergänzt sie um Felder mit dem Präfix `atrion_` (Geburtsdatum, Rechtsform, Adressblock nach Schweizer Post und mehr) und markiert die eigenen mit `atrion_managed`. Odoos andere Apps sehen dieselben Kontakte.

Eine **Partei** (`atrion.party`) ist das, was in einem Mandat Rechtsträger ist: eine Person, eine Firma oder eine Gemeinschaft. Jede Partei hat einen Adresskontakt (`partner_id`), an den Briefe und Rechnungen gehen. Die Mitglieder einer Gemeinschaft sind Mitgliedschaften (`atrion.party.membership`) mit Rolle, Anteil und Zeitraum.

## Rollen

atrion hat zwei Rollen als Odoo-Gruppen: **atrion User** (`atrion.group_user`) und **atrion Administrator** (`atrion.group_admin`). Jede Operation nennt die Rolle, die sie braucht. Odoos eigene Rechte (Zugriffslisten, Firmenregeln) gelten zusätzlich.

## Operationen

Jede fachliche Handlung, etwa ein Mandat anlegen oder kündigen, ist eine **Operation** mit Name und Version, zum Beispiel `mandate.create` Version 1. Die Oberfläche, die REST-API und der MCP-Server rufen dieselbe Operation auf. Sie prüft Rolle und Eingabe, läuft in einem Savepoint, schreibt ins Audit und übersetzt Fehler einheitlich.

Daraus entstehen automatisch die [REST-Referenz](../api/referenz/index.md) und die [MCP-Werkzeuge](../mcp/werkzeuge/index.md): eine neue Operation erscheint ohne weiteren Code in beiden.

## Audit

`audit_trail` protokolliert jede Änderung, jede Anmeldung und jeden Aufruf über REST und MCP mit Person, Kanal und Zeit. Einträge lassen sich nicht ändern oder löschen.

## Import

Daten aus einem Vorsystem kommen über die API in einem Importlauf (`atrion.import.run`). Jedes fachliche Modell trägt Importschlüssel (`import_source`, `import_internal_key`, `import_reference`), damit ein Datensatz seinem Ursprung zugeordnet bleibt. Details stehen im [Datenmodell](datenmodell.md).
