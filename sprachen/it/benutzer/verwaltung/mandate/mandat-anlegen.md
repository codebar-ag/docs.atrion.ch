---
description: "Creare un nuovo mandato in atrion: registrare tipo di mandato, amministrazione e titolare. Passo per passo con immagini."
---

# Creare un mandato

Registrare un nuovo mandato: quale immobile amministri per chi.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**.

## Passaggi

1. Apri **Amministrazione › Mandati › Mandati** e fai clic su **Nuovo**. Il mandato inizia nello stato **Bozza**.

    ![Apri Amministrazione › Mandati › Mandati e fai clic su Nuovo](../../../assets/screenshots/mandat-anlegen/01-neu.png)

2. Sotto **Dati di base** scegli il **Tipo di mandato** (ad esempio Immobile locativo o Proprietà per piani), l'**Amministrazione** e, con l'app [Autorizzazioni](../../administration/berechtigungen/index.md), i **Team** che seguono il mandato oltre a quelli della sua amministrazione; i loro membri lo vedono. L'**Inizio della gestione** è oggi; puoi modificarlo.

    ![Sotto Dati di base scegli tipo di mandato, amministrazione e team](../../../assets/screenshots/mandat-anlegen/02-grunddaten.png)

3. Sotto **Titolare** scegli la **Parte** a cui appartiene il mandato, ad esempio una comunione ereditaria. La trovi tramite il numero, il nome o il nome di un membro. Se il mandato appartiene a una persona o a un'azienda che non è ancora una parte, sceglila sotto **Oppure scegliere un contatto**: atrion crea la sua parte al salvataggio. L'indirizzo compare sotto. **Salva** in alto salva il mandato.

    ![Sotto Titolare scegli un contatto o una parte](../../../assets/screenshots/mandat-anlegen/03-rechtstraeger.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255250245?dnt=1&title=0&byline=0&portrait=0" title="Video: Creare un mandato" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- Se lasci vuoto il **Numero**, atrion lo assegna al salvataggio. Dopo l'attivazione non si può più modificare, come il tipo di mandato.
- Il titolare è sempre una parte: una persona, un'azienda o una comunione. Una parte può essere titolare di un solo mandato.
- Quando il mandato è attivo, titolare, tipo di amministrazione, opzione IVA e amministrazione sono in sola lettura. Li modifichi con il pulsante **Modificare i dati di base** indicando un motivo, che compare poi nella cronologia del mandato. Se nella finestra non hai cambiato nulla, atrion lo dice e non scrive nulla nella cronologia.
- Se la fine del mandato è già stabilita, inserisci già alla creazione la **Fine della gestione** e il **Motivo della disdetta**. Il mandato inizia allora come disdetto (solo **atrion Administrator**).
- **Opzione IVA** è il valore predefinito per i nuovi immobili del mandato; l'opzione stessa è tenuta per immobile. **Assoggettato all'IVA** significa che la contabilità del mandato è iscritta nel registro IVA.
- Nella contabilità, la ditta del mandato segue questi dati: se il mandato non è assoggettato all'IVA, le sue fatture non contengono l'IVA e non ci sono rendiconti IVA. Altrimenti vale il **Periodo di rendiconto IVA** del mandato, trimestrale salvo altra scelta. Per un mandato attivo lo modifichi con **Modificare i dati di base**.
- **L’esercizio termina a** indica il mese il cui ultimo giorno chiude l'esercizio del mandato; dicembre salvo altra scelta. Per un mandato attivo lo modifichi con **Modificare i dati di base**. Gli importi aperti della contabilità precedente li riprendi come [saldi di apertura](../buchhaltung/eroeffnungssaldi.md).
- Se il titolare abita all'estero, il suo indirizzo mantiene il suo Paese. La contabilità del mandato è comunque svizzera, in CHF e con il piano contabile svizzero.
- Un **atrion Administrator** elimina un mandato inserito per errore con **Eliminare l'inserimento errato**, finché è in bozza e non ha né immobili né documenti. La sua ditta resta, archiviata.
- Come attivare poi il mandato: [Attivare un mandato](mandat-aktivieren.md).
