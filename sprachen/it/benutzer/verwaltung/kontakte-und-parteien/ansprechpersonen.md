---
description: "Persone di contatto di un'azienda in atrion: chi lavora per l'azienda, con professione, telefono ed e-mail nella scheda Persone di contatto."
---

# Persone di contatto di un'azienda

Per un'azienda registri chi lavora per lei e chi chiamare, ad esempio l'amministratrice della cassa pensioni o il custode di un'azienda.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**.

## Passaggi

1. Apri l'azienda sotto **Amministrazione › Contatti › Contatti** e scegli la scheda **Persone di contatto**. Compare solo per le aziende e mostra ogni persona con professione, telefono ed e-mail.

    ![Scheda Persone di contatto di un'azienda](../../../assets/screenshots/ansprechpersonen/01-reiter.png)

2. Fai clic su **Aggiungi persona di contatto**. atrion apre un nuovo contatto che appartiene già all'azienda e ne riprende la lingua. Inserisci nome e cognome e nella scheda **Persona** sotto **Professione** cosa fa la persona nell'azienda, ad esempio Contabilità. Salva con **Salva**.

    ![Nuova persona di contatto con professione](../../../assets/screenshots/ansprechpersonen/02-neue-person.png)

3. Tornando all'azienda, la persona compare nella scheda **Persone di contatto**, la sua professione nella colonna **Professione**. Un clic sul nome la apre.

    ![La persona di contatto nell'elenco dell'azienda](../../../assets/screenshots/ansprechpersonen/03-liste.png)

## Note

- Una persona di contatto è un contatto a sé, con indirizzo, telefono, e-mail e cronologia. Lì aggiorni telefono ed e-mail come per ogni contatto (vedi [Aggiornare un contatto](kontakt-pflegen.md)).
- **Stesso indirizzo dell'azienda:** se lasci vuoto l'indirizzo della persona o inserisci lo stesso, per lei vale l'indirizzo dell'azienda. Quando l'azienda trasloca, la persona la segue, anche se archiviata.
- **Indirizzo proprio:** se un dato è diverso, per esempio la via, il complemento del numero civico, un **c/o** proprio o un'altra **Casella postale**, tutto l'indirizzo è quello proprio della persona. Resta anche se l'azienda trasloca, e la persona resta persona di contatto. Perché valga di nuovo l'indirizzo dell'azienda, svuota tutto l'indirizzo della persona e salva, oppure inserisci esattamente quello dell'azienda. Svuotare un solo dato non basta.
- **Altra azienda:** se per la persona scegli un'altra azienda, ne riprende l'indirizzo se finora aveva quello della vecchia azienda o nessuno. Un indirizzo proprio resta.
- Ciò che inserisci per la persona non modifica mai l'azienda. Il suo indirizzo lo cambi nell'azienda stessa.
- Una persona di contatto archiviata resta in grigio nell'elenco, così vedi chi era responsabile prima.
- Azionisti e proprietari di un'azienda non vengono registrati qui. A chi appartiene un immobile è indicato nella scheda **Proprietà** dell'immobile (vedi [Patrimonio immobiliare](../bestand/index.md)).
- Tramite l'interfaccia crei una persona di contatto con `contact_create` e l'azienda sotto `company`.
