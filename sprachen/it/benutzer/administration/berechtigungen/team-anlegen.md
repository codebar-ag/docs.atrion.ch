---
description: "Creare un team in atrion: membri con il loro ruolo, telefono, e-mail e le amministrazioni e i mandati che segue."
---

# Creare un team

Creare un team che segue mandati, ad esempio un team di amministrazione per una regione.

## Chi può farlo

Le persone con il ruolo **atrion Administrator**.

## Passaggi

1. Apri **Autorizzazioni › Team**. L'elenco mostra ogni team con responsabile, addetto, persone, amministrazioni e il numero dei suoi mandati. Fai clic su **Nuovo**.

    ![Apri Autorizzazioni › Team](../../../assets/screenshots/team-anlegen/01-liste.png)

2. Inserisci **Nome** e **Codice**, oltre a **Telefono** ed **E-mail** del team.

3. Nella scheda **Membri** aggiungi ogni persona con **Aggiungi riga** e scegli il suo **Ruolo** in questo team, ad esempio direzione, addetto, contabilità o locazione.

    ![Membri con il loro ruolo](../../../assets/screenshots/team-anlegen/02-mitglieder.png)

4. Nella scheda **Amministrazioni** aggiungi le amministrazioni per cui lavora il team: i suoi membri vedono allora tutti i loro mandati. Nella scheda **Mandati** lo assegni a singoli mandati. Salva con **Salva**.

    ![Amministrazioni per cui lavora il team](../../../assets/screenshots/team-anlegen/03-verwaltungen.png)

## Note

- I membri del team vedono i suoi mandati dal loro prossimo caricamento della pagina. **Rimuovi** nella riga toglie una persona dal team; l'accesso termina subito, a meno che un altro team lo dia. atrion registra entrambi nell'audit.
- La stessa persona può essere in più team, in ciascuno con un ruolo proprio.
- Gestisci i ruoli in **Dati di base › Mandati › Ruoli nel team**. Due caratteristiche di un ruolo hanno effetto: chi è **responsabile** viene chiamato ad attivare e riceve per primo i promemoria; l'**addetto** riceve per primo le attività dei mandati. Il ruolo non influisce sull'accesso. Un ruolo che qualcuno ha ancora in un team attivo non si può archiviare; atrion indica le persone.
- **Autorizzazioni › Membri dei team** mostra tutti i membri di tutti i team con il loro ruolo. Chi è stato rimosso vi compare con il filtro **Archiviato**: apri la voce e fai clic su **Riammettere**.
- Inserisci i membri qui, sulla persona o tramite REST e MCP (`team_member_create`). atrion non li accetta da un file né tramite `/json/2` di Odoo.
- Il **Codice** è un nome breve fisso, ad esempio il numero del team nel sistema precedente. Le importazioni e l'interfaccia per programmi trovano il team tramite questo codice.
- Archivia un team che non esiste più. Un team archiviato non dà più accesso, non accetta membri e non può essere assegnato. Lo trovi con il filtro **Archiviato** e puoi ripristinarlo, anche tramite REST e MCP (`team_restore`); i suoi membri vedono allora di nuovo i mandati.
