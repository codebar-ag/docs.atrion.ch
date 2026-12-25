---
modul: l10n_ch_address
version: 20.0.1.18.0
quelle: 7b7a11a
description: "Indirizzi svizzeri: c/o, casella postale, complemento del numero, blocco indirizzo secondo la Posta, tipi di indirizzo con validità e traslochi."
---

# Indirizzi svizzeri

Indirizzi come li richiede la Posta Svizzera, con più indirizzi per contatto e la loro validità.

## Scopo

Le lettere di un'amministrazione vanno agli indirizzi di corrispondenza, le fatture agli indirizzi di fatturazione, i versamenti ad altri indirizzi, e gli inquilini traslocano. Questa app dà a ogni contatto il blocco indirizzo secondo le regole della Posta e altri indirizzi con tipo e validità. Non contiene nulla di cui solo atrion abbia bisogno e si può usare in ogni istanza Odoo svizzera.

## Installazione

Installata automaticamente con [atrion](../atrion.md). All'installazione ogni contatto esistente riceve il suo blocco indirizzo.

## Funzioni

| Funzione | Dove |
|---|---|
| [Inserire un indirizzo](kontakt-anlegen.md) | Contatto in **Amministrazione › Contatti › Contatti**; nelle altre app scheda **Indirizzo svizzero** |
| [Gestire altri indirizzi](kontakt-pflegen.md) | Contatto, scheda **Indirizzi** |
| [Vedere i tipi di indirizzo](../../stammdaten/stammdaten-ansehen.md) | **Amministrazione di sistema › Dati di base › Contatti › Tipi di indirizzo** |

Cosa porta l'app:

- **Campi dell'indirizzo:** complemento del numero civico (12a), c/o, casella postale con o senza numero.
- **Blocco indirizzo** secondo le regole della Posta: nome, complemento del nome, c/o, via, casella postale sulla penultima riga, NPA e località, il paese per gli indirizzi all'estero. La parola per la casella postale segue la lingua del contatto (Postfach, Case postale, Casella postale). Se il blocco ha più di sei righe, atrion mostra un avviso. Con **Blocco indirizzo manuale** il blocco resta come lo inserisci.
- **Tipi di indirizzo:** corrispondenza, fattura, consegna, versamento e altro. Odoo trova gli indirizzi di fatturazione e di consegna come al solito.
- **Validità:** ogni indirizzo ha un valido dal e un valido fino al. Gli indirizzi di corrispondenza e di versamento di un contatto non si sovrappongono mai; può avere un numero qualsiasi di indirizzi di fatturazione, di consegna e altri. Se non c'è un indirizzo di fatturazione valido, vale l'indirizzo di corrispondenza, altrimenti l'indirizzo principale.
- **Trasloco:** il nuovo indirizzo vale da una data, quello vecchio resta come indirizzo terminato.

## Impostazioni

Nessuna. I tipi di indirizzo sono forniti con l'app e non si possono modificare.

## Diritti

Tutti quelli che possono modificare i contatti.
