---
modul: l10n_ch_company
version: 20.0.1.18.0
quelle: 7b7a11a
description: "Dati aziendali svizzeri: IDI con cifra di controllo, numero di registro di commercio e forme giuridiche ufficiali."
---

# Dati aziendali svizzeri

I dati aziendali di un contatto come li conoscono il registro di commercio e il registro IDI.

## Scopo

Proprietari, artigiani e assicurazioni sono spesso aziende. Questa app dà a ogni contatto il numero d'identificazione delle imprese (IDI), il numero di registro di commercio e la forma giuridica dell'elenco ufficiale dell'Ufficio federale di statistica. Non contiene nulla di cui solo atrion abbia bisogno e si può usare in ogni istanza Odoo svizzera.

## Installazione

Installata automaticamente con [atrion](../atrion.md).

## Funzioni

| Funzione | Dove |
|---|---|
| [Inserire i dati aziendali](kontakt-anlegen.md) | Contatto in **Amministrazione › Contatti › Contatti**, scheda **Azienda**; nelle altre app accanto alla funzione |
| [Vedere i dati aziendali](kontakt-ansehen.md) | Contatto, scheda **Azienda** |
| [Vedere le forme giuridiche](../../stammdaten/stammdaten-ansehen.md) | **Amministrazione di sistema › Dati di base › Contatti › Forme giuridiche** |

Cosa porta l'app:

- **IDI** nel formato CHE-123.456.789. atrion controlla la cifra di controllo e accetta il numero anche senza punti e trattino. Se un contatto ha un numero IVA svizzero (CHE-123.456.789 IVA) e non ha ancora un IDI, atrion lo riprende da lì. L'IDI è salvato dove Odoo ne ha bisogno anche per la fattura elettronica.
- **Numero di registro di commercio**, ad esempio CH-020.3.012.345-6.
- **Forma giuridica** dall'elenco ufficiale di 38 forme giuridiche con il loro codice a quattro cifre, ad esempio la società anonima (0106). Per ognuna si vede se è iscritta nel registro di commercio.

Nella ricerca dei contatti trovi un'azienda con il suo IDI e raggruppi per forma giuridica.

## Impostazioni

Nessuna. L'elenco delle forme giuridiche è fornito con l'app e non si può modificare.

## Diritti

Tutti quelli che possono modificare i contatti.
