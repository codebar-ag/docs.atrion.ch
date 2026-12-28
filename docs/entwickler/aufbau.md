---
description: "Wie atrion auf Odoo aufbaut: Module je Bereich, eine Odoo-Firma je Mandat, Kontakte in res.partner, Rollen, Operationen für Oberfläche, REST und MCP."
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

| Modul | Aufgabe |
|---|---|
| `atrion_precheck` | Prüft, ob die Odoo-Instanz alles hat, was atrion braucht. |
| `audit_trail` | Unveränderliches Protokoll: Änderungen, Anmeldungen, Ereignisse, Lesezugriffe. |
| `partner_company_manual` | Jeder Kontakt kann Firma oder Person sein, mit oder ohne MWST-Nummer. |
| `l10n_ch_person`, `l10n_ch_company`, `l10n_ch_address` | Schweizer Personendaten, Firmendaten und Adressen mit den amtlichen Codes; ohne atrion-Logik, für jede Schweizer Odoo-Instanz. |
| `l10n_ch_locality` | Amtliche Postleitzahlen (swisstopo), Gemeinden und Bezirke (BFS), monatlich abgeglichen; Ort, Kanton und Gemeinde folgen der Postleitzahl. Ohne Bezug zu atrion. |
| `l10n_ch_bank_master` | Bankenstamm von SIX, monatlich abgeglichen; die Bank eines Bankkontos folgt aus der IBAN. Ohne Bezug zu atrion. |
| `atrion_base` | Rollen, Verwaltungen, Teams, das Mandat mit seiner Firma und wer es sieht, die Operationen und die Probelauf-Sitzungen. |
| `atrion_settings` | Geschäftliche Einstellungen an einem Ort: Vorgabe, Wert der Instanz und, wo sinnvoll, ein eigener Wert je Mandat. |
| `atrion_master_data` | Die Auswahllisten (Stammdaten) und die Schweizer Register. |
| `atrion_parties` | Kontakte, Parteien, Mitgliedschaften und Beziehungen. |
| `atrion_mandates` | Rechtsträger, Stammdaten, Kündigung, Formular, Dialoge und Operationen der Mandate. |
| `atrion_properties` | Liegenschaften, Gebäude, Objekte, Eigentum, Belegung, GWR und die Übersicht. |
| `atrion_contracts` | Mietverträge mit Mietpartei, Mietzins, Kaution, Bürgschaft, Kündigung und Mieterspiegel. |
| `atrion_quality` | Die Datenprüfungen im Hintergrund und ihre Befunde. |
| `atrion` | Meta-Modul: installiert die Bereichsmodule oben. Eine Instanz installiert `atrion` und danach die übrigen Apps. |
| `atrion_api` | REST, OAuth und MCP für die Operationen. |
| `atrion_accounting` | Übernimmt MWST-Pflicht und Abrechnungsperiode vom Mandat in die Buchhaltung von Odoo Enterprise. |
| `atrion_ai`, `atrion_kai` | KI-Provider, ihre Schlüssel, Verwendungen und Kosten; Kai beantwortet Fachfragen mit Quellen. |
| `atrion_documents`, `atrion_lease_forms` | Dokumente der Mandate mit Vorlagen und Briefkopf; amtliche Formulare zum Anfangsmietzins. |
| `atrion_inbox` | Eingang: Dokumente lesen, zuordnen und ablegen. |
| `atrion_privacy` | Auskunft, Berichtigung und Löschung nach Datenschutzgesetz, Adress- und Geburtstagslisten. |
| `atrion_setup` | Der Befehl `odoo atrion_setup`: richtet eine Instanz aus Umgebungsvariablen ein. |
| `atrion_theme`, `atrion_feedback` | Erscheinungsbild und Rückmeldungen aus der Oberfläche. |

Jedes Bereichsmodul hängt nur vom vorherigen ab und kennt keine Modelle eines späteren Bereichs. Die technischen Namen tragen deshalb ihren Bereich: XML-IDs wie `atrion_base.group_user`, `atrion_master_data.master_communication_type_mobile` oder `atrion_mandates.view_mandate_form`, Python-Importe wie `odoo.addons.atrion_base.operations`. Die Modelle behalten ihre Namen (`atrion.mandate`, `atrion.party` …).

Alle Module mit Abhängigkeiten stehen unter [Apps](apps.md); die Seite jeder App steht bei ihrem Bereich.

## Eine Firma je Mandat

Odoo führt Buchhaltung je Firma (`res.company`). Darum legt atrion für jedes Mandat eine eigene Firma an, mit dem Namen des Rechtsträgers, Land Schweiz und Währung CHF; Odoo lädt dafür den Schweizer Kontenplan. Das Mandat verweist mit `company_id` auf seine Firma, die Firma mit `atrion_mandate_id` zurück.

Die Verwaltung selbst ist genau eine Firma mit `atrion_is_management_company`. Wer ein Mandat sehen darf, hat dessen Firma in seinen erlaubten Firmen: So nutzt atrion Odoos Mehrfirmen-Regeln, statt eigene zu bauen.

## Kontakte und Parteien

Personen und Firmen sind Odoo-Kontakte (`res.partner`). atrion ergänzt sie um Felder mit dem Präfix `atrion_` (Geburtsdatum, Rechtsform, Adressblock nach Schweizer Post und mehr) und markiert die eigenen mit `atrion_managed`. Odoos andere Apps sehen dieselben Kontakte.

Eine **Partei** (`atrion.party`) ist das, was in einem Mandat Rechtsträger ist: eine Person, eine Firma oder eine Gemeinschaft. Jede Partei hat einen Adresskontakt (`partner_id`), an den Briefe und Rechnungen gehen. Die Mitglieder einer Gemeinschaft sind Mitgliedschaften (`atrion.party.membership`) mit Rolle, Anteil und Zeitraum.

## Rollen

atrion hat zwei Rollen als Odoo-Gruppen: **atrion User** (`atrion_base.group_user`) und **atrion Administrator** (`atrion_base.group_admin`). Jede Operation nennt die Rolle, die sie braucht. Odoos eigene Rechte (Zugriffslisten, Firmenregeln) gelten zusätzlich.

## Operationen

Jede fachliche Handlung, etwa ein Mandat anlegen oder kündigen, ist eine **Operation** mit Name und Version, zum Beispiel `mandate.create` Version 1. Die Oberfläche, die REST-API und der MCP-Server rufen dieselbe Operation auf. Sie prüft Rolle und Eingabe, läuft in einem Savepoint, schreibt ins Audit und übersetzt Fehler einheitlich.

Daraus entstehen automatisch die [REST-Referenz](../api/referenz/index.md) und die [MCP-Werkzeuge](../mcp/werkzeuge/index.md): eine neue Operation erscheint ohne weiteren Code in beiden.

## Audit

`audit_trail` protokolliert jede Änderung, jede Anmeldung und jeden Aufruf über REST und MCP mit Person, Kanal und Zeit. Einträge lassen sich nicht ändern oder löschen.

## Import

Daten aus einem Vorsystem bringt der atrion Importer über die API, als gewöhnlicher API-Client. Jedes fachliche Modell trägt Importkennungen (`import_source`, `import_internal_key`, `import_reference`), damit ein Datensatz seinem Ursprung zugeordnet bleibt; atrion selbst sucht nie über sie. Einen Testlauf in mehreren Sammelaufrufen hält eine Probelauf-Sitzung (`dry_run_session`) zusammen. Je Instanz gibt es einen Import; einen zweiten lehnt atrion ab. Importläufe, die sich zurücknehmen lassen, und ein Zurücksetzen aller Geschäftsdaten gibt es in atrion nicht. Details stehen in den [Grundlagen der API](../api/grundlagen.md#schreiben) und im [Datenmodell](datenmodell.md).
