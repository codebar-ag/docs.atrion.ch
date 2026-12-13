# Einrichtung

So kommt eine Verwaltung zu Atrion. Jeder Schritt ist ein Paket, das du in Odoo unter **Apps** installierst, und jeder Schritt prüft, ob der vorherige sauber war.

```mermaid
flowchart LR
  P["1 Pre-check"] -->|"Bericht grün"| D["2 Abhängigkeiten"]
  D --> K["3 Atrion"]
  K --> X["4 API und MCP"]
```

## Die vier Schritte

| Schritt | Paket | Was du tust | Ergebnis | Stand |
|---|---|---|---|---|
| 1 | [`atrion_precheck`](../module/atrion_precheck.md) | Paket installieren und den Bericht unter **Einstellungen › Atrion Pre-check** öffnen | Bericht mit grün, gelb und rot je Punkt und dem, was zu tun ist | verfügbar |
| 2 | Abhängigkeiten | Fehlende Module installieren, zuerst `audit_trail` | Bericht ganz grün | folgt |
| 3 | `atrion` | Kernmodul installieren | Menü Atrion, Mandate anlegbar | folgt |
| 4 | `atrion_api` | API- und MCP-Paket installieren | API-Clients, MCP unter `/mcp` | folgt |

Eine Anleitung mit Bildern kommt für jeden Schritt dazu, sobald das Paket in Atrion bedienbar ist.

## Regeln

- **`audit_trail` kommt zuerst.** So ist schon die Installation aller weiteren Module protokolliert.
- **Atrion installiert nicht auf rot.** Gelbe Punkte sind Warnungen und blockieren nicht.
- **Was Odoo nicht selbst kann**, zum Beispiel die PostgreSQL-Version, die Datenbankrolle für das Audit oder die PDF-Engine, steht im Bericht als Aufgabe für den Betrieb.
- **Wiederholbar.** Jeder Schritt lässt sich erneut ausführen, ohne etwas doppelt anzulegen.
