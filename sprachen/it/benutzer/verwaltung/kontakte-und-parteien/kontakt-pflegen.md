---
description: "Aggiornare un contatto in atrion: modificare telefono, e-mail e sito web, aggiungere altri numeri, registrare indirizzi con validità."
---

# Aggiornare un contatto

Completare i dati di un contatto esistente, ad esempio un nuovo numero di cellulare o un indirizzo di corrispondenza.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**.

## Passaggi

1. Apri il contatto sotto **Amministrazione › Contatti › Contatti**. Modifichi nome, indirizzo, lingua, canale di notifica e i recapiti principali **E-mail**, **Telefono** e **Sito web** direttamente nel modulo. Un **Sito web** vuoto si trova dietro **Altri dati**.

    ![Apri il contatto sotto Amministrazione › Contatti › Contatti](../../../assets/screenshots/kontakt-pflegen/01-formular.png)

2. Altri numeri e indirizzi, per esempio un secondo numero di cellulare o un fax, li registri nella scheda **Indirizzi e comunicazione** sotto **Altri recapiti**: fai clic su **Aggiungi riga**, scegli il **Natura** (ad esempio Cellulare) e inserisci il numero o l'indirizzo e-mail. Salva con **Salva**.

    ![Aggiungi una riga sotto Altri recapiti](../../../assets/screenshots/kontakt-pflegen/02-kommunikation.png)

3. In alto nella stessa scheda registri altri indirizzi, ad esempio per la corrispondenza o le fatture, ciascuno con **Valido dal** e **Valido fino al**.

    ![Registra altri indirizzi nella stessa scheda](../../../assets/screenshots/kontakt-pflegen/03-adressen.png)

## Note

- **E-mail**, **Telefono** e **Sito web** in alto nel modulo sono i recapiti principali del contatto. Le altre app vedono gli stessi valori, per esempio **Contatti** o la finestra per un'e-mail. atrion porta il numero di telefono nel formato internazionale, lo mostra a gruppi (+41 44 000 01 01) e scrive l'indirizzo e-mail in minuscolo, come per gli altri recapiti.
- Imposta come non attivo un numero non più valido invece di eliminarlo. Resta in grigio nell'elenco.
- Ogni modifica compare nel chatter a destra e nell'audit.
- Un contatto che non ti serve più lo archivi. È possibile solo quando non è più titolare di un mandato non archiviato e non è più membro di una parte attiva. Altrimenti atrion mostra tutti i motivi in una volta al clic su **Archivia**.
- Ciò che i controlli dell'app [Qualità dei dati](../../datenqualitaet/index.md) trovano su un contatto, per esempio un numero di telefono nel formato sbagliato o un possibile doppione, lo vedi lì in **Risultati**.

## Unire contatti

Se qualcuno è stato registrato due volte, un **atrion Administrator** riunisce due o tre contatti in uno.

1. Apri **Amministrazione › Contatti › Contatti**, seleziona i contatti con le caselle a sinistra e fai clic in alto su **Unisci**.
2. In **Contatto che resta** scegli quello giusto e fai clic su **Unisci**. Gli altri vengono eliminati.

    ![Unire due contatti](../../../assets/screenshots/kontakt-pflegen/04-zusammenfuehren.png)

- Appartenenze, indirizzi, conti bancari, mandati, cronologia e chiave d'importazione passano al contatto che resta. Telefono, e-mail e sito web degli altri restano come voci sotto **Altri recapiti**.
- Un conto bancario che viene da un contatto eliminato poi non è più confermato. Confronta l'IBAN e [confermalo di nuovo](../../datenqualitaet/index.md#confermare-i-conti-bancari-dei-mandati). I dati contrassegnati come contestati restano tali.
- Nella scheda **Cronologia**, la sezione chiusa **Uniti** indica numero e nome dei contatti precedenti e il giorno. L'icona a destra nell'intestazione dell'elenco mostra la fonte, il riferimento e la chiave d'importazione. Anche il chatter indica i contatti precedenti con numero e nome. Un atrion Administrator vi vede anche l'**ID precedente del database**, con cui l'audit e le chiamate di un provider di IA li indicano ancora; tramite l'interfaccia si chiama `former_id`. Così un'informazione e una cancellazione trovano anche ciò che è registrato con il contatto precedente.
- Chi ha un account utente e la tua azienda sono già presenti in atrion. Se un atrion Administrator crea un contatto di questo tipo tramite l'interfaccia, importazione compresa, atrion riprende quello esistente invece di crearne un secondo: una persona con lo stesso nome e lo stesso indirizzo e-mail, la tua azienda con lo stesso nome e lo stesso IDI. Altrimenti nasce un secondo contatto. In quel caso entrambi sono nell'elenco e li unisci.
- Un contatto con un account utente si può unire solo con un contatto che ha lo stesso indirizzo e-mail, perché lì viene inviata una nuova password. Con un altro indirizzo serve il diritto di gestire gli account utente.
- atrion rifiuta se non può trattarsi dello stesso contatto, per esempio una persona e un'azienda. Non unisce nemmeno un contatto anonimizzato, né due contatti legati tra loro: una relazione l'uno con l'altro, membri della stessa parte nello stesso periodo, oppure uno è il fideiussore dell'altro. atrion indica il motivo.

![Il contatto precedente nella scheda Cronologia](../../../assets/screenshots/kontakt-pflegen/05-zusammengefuehrt.png)
