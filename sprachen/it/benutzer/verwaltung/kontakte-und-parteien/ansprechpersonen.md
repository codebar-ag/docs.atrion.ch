---
description: "Persone di contatto di un'azienda in atrion: chi lavora per l'azienda, con professione, telefono ed e-mail nella scheda Persone di contatto."
---

# Persone di contatto di un'azienda

Per un'azienda registri chi lavora per lei e chi chiamare, ad esempio l'amministratrice della cassa pensioni.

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
- Una persona di contatto archiviata resta in grigio nell'elenco, così vedi chi era responsabile prima.
- Azionisti e proprietari di un'azienda non vengono registrati qui. A chi appartiene un immobile è indicato nella scheda **Rapporti di proprietà** dell'immobile (vedi [Patrimonio immobiliare](../bestand/index.md)).
- Tramite l'interfaccia crei una persona di contatto con `contact_create` e l'azienda sotto `company`.
