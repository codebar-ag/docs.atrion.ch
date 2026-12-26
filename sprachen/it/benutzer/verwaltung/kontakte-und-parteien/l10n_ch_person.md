---
modul: l10n_ch_person
version: 20.0.1.18.0
quelle: 7b7a11a
description: "Dati personali svizzeri: nome, sesso, nascita, luogo di attinenza, stato civile e permesso per stranieri con codici ufficiali, e appellativo."
---

# Dati personali svizzeri

I dati personali di un contatto come li conoscono le autorità e i registri svizzeri, con appellativo e formula di saluto in quattro lingue.

## Scopo

Un'amministrazione immobiliare ha bisogno di più di un nome da inquilini, proprietari ed eredi: data di nascita, nazionalità, luogo di attinenza, stato civile o il permesso per stranieri con la sua scadenza. Questa app aggiunge questi dati a ogni contatto, con gli elenchi ufficiali degli standard svizzeri eCH-0011 ed eCH-0006. Non contiene nulla di cui solo atrion abbia bisogno e si può usare in ogni istanza Odoo svizzera.

## Installazione

Installata automaticamente con [atrion](../atrion.md).

## Funzioni

| Funzione | Dove |
|---|---|
| [Inserire i dati personali](kontakt-anlegen.md) | Contatto in **Amministrazione › Contatti › Contatti**, scheda **Persona**; nelle altre app anche scheda **Persona** |
| [Vedere i dati personali](kontakt-ansehen.md) | Contatto, scheda **Persona** |
| [Vedere gli elenchi](../../stammdaten/stammdaten-ansehen.md) | **Amministrazione di sistema › Dati di base › Contatti**: sessi, stati civili, permessi per stranieri |

Cosa porta l'app:

- **Nome:** nome, cognome, nome d'uso, titolo accademico e complemento del nome. Il nome del contatto è formato da nome e cognome.
- **Sesso** secondo eCH-0011: maschile, femminile, indeterminato.
- **Data di nascita e di decesso**, **nazionalità**, **luogo di attinenza** e **cantone di attinenza**. Chi ha più luoghi di attinenza li inserisce separati da virgola; il cantone di attinenza si riferisce al primo.
- **Stato civile** secondo eCH-0011, ad esempio celibe/nubile, coniugato/a, unione domestica registrata o unione domestica sciolta.
- **Permesso per stranieri** secondo eCH-0006 (B, C, Ci, F, G, L, N, S e altri) con la data di scadenza e l'indicazione se è stato rilasciato secondo l'accordo con l'UE/AELS. I permessi scaduti si possono filtrare nella ricerca.
- **Appellativo e formula di saluto** in tedesco, francese, italiano e inglese, secondo la lingua del contatto, ad esempio «Gentile Signora Muster».

atrion controlla che la data di nascita non sia nel futuro, che la data di decesso non la preceda e che il cantone di attinenza sia un cantone svizzero.

## Impostazioni

Nessuna. Gli elenchi sono forniti con l'app e non si possono modificare.

## Diritti

Data di nascita e di decesso, nazionalità, luogo di attinenza, stato civile, datore di lavoro e permesso per stranieri sono dati personali sensibili. Li vede solo chi ha il gruppo **Dati personali**. In atrion lo hanno tutti con il ruolo **atrion User** o **atrion Administrator**. Al di fuori di atrion l'amministrazione assegna il gruppo singolarmente; il diritto di creare contatti non lo comprende.
