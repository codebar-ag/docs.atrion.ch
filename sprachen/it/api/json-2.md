---
description: "Quali tabelle l'interfaccia /json/2 di Odoo rifiuta in atrion e perché, e perché non c'è un'importazione da CSV o Excel. Le esportazioni restano."
---

# Interfaccia di Odoo e importazione CSV

I dati di atrion cambiano solo per tre vie: l'interfaccia web, l'[API REST](grundlagen.md) e [MCP](../mcp/index.md). Le vie proprie di Odoo sono chiuse per questi dati.

## Che cosa rifiuta /json/2

`/json/2` è l'interfaccia di Odoo che legge e scrive direttamente ogni tabella. Per le tabelle di Odoo resta aperta. Per i dati di atrion rifiuta ogni chiamata, anche la lettura:

| Dati | Tabella | `/json/2` | Al suo posto |
|---|---|---|---|
| Tutto ciò che atrion porta con sé: mandati, parti, immobili, edifici, oggetti, contratti di locazione, posta in arrivo, IA, impostazioni, team e i loro membri | tutte le `atrion.*` | rifiutato | API REST, MCP, interfaccia web |
| Contatti con i loro indirizzi | `res.partner` | rifiutato | API REST, MCP, interfaccia web |
| Conti bancari dei contatti | `res.partner.bank` | rifiutato | API REST, MCP, interfaccia web |
| Aziende: ogni mandato ha la propria | `res.company` | rifiutato | API REST, MCP, interfaccia web |
| Documenti dei mandati | `documents.document` | rifiutato | API REST, MCP, interfaccia web |
| Altre tabelle di Odoo, per esempio registrazioni, conti e imposte | per esempio `account.move` | aperto, con i diritti dell'utente | |

La risposta ha lo stato `403` e indica la via `/api/atrion/v1`. Lo stesso vale per le vie più vecchie di Odoo, `/jsonrpc` e `/xmlrpc`.

## Solo lettura: /json/1

Accanto, Odoo offre `/json/1`. Questa interfaccia legge un elenco o un modulo così come lo mostra l'interfaccia web e non modifica nulla. È disattivata finché l'amministrazione del sistema non imposta il parametro di sistema `web.json.enabled`. Da quel momento chi può [esportare](../benutzer/im-alltag/daten-austauschen/exportieren.md) elenchi, quindi ogni **atrion User**, legge così anche dati di atrion, con i propri diritti. Odoo la definisce sperimentale. Per i programmi usa l'API REST.

## Perché

- **Regole:** a ogni modifica atrion controlla diritti, periodi, motivi e note. Scrivere direttamente in una tabella aggira i testi e i processi che ci sono dietro.
- **Audit:** un'operazione di atrion figura nell'audit con nome, client e risultato. Un accesso diretto mostra solo che un campo è cambiato.
- **Stabilità:** tabelle e campi cambiano con atrion. Le operazioni hanno una versione su cui il tuo programma può contare.
- **Limiti del client:** atrion stabilisce quali mandati e operazioni vede un client API. `/json/2` non conosce questi limiti.

Contatti, aziende di mandato e documenti di atrion si trovano in tabelle di Odoo, ma appartengono ad atrion. Per questo vale lo stesso anche per loro.

## Nessuna importazione da CSV o Excel

Gli elenchi di atrion non hanno un'importazione da un file CSV o Excel. Un file non conosce né l'esecuzione di prova su più elenchi né motivi, note o riferimenti tra i record; ne risultano dati che nessuno sa più spiegare.

- **Riprendere molti record:** con la chiamata cumulativa dell'API REST, prima come esecuzione di prova, vedi [Scrivere](grundlagen.md#scrivere).
- **Inserire singoli record:** nell'interfaccia web.
- **Le esportazioni restano:** con il ruolo **atrion User** puoi scaricare ogni elenco che vedi come file Excel o CSV, vedi [Esportare](../benutzer/im-alltag/daten-austauschen/exportieren.md).
