---
description: "Inserire un contratto di locazione in atrion: oggetto, conduttore e condizioni, collegare il posteggio e attivare entrambi."
---

# Inserire un contratto di locazione

Scegli l'oggetto, il conduttore e l'inizio della locazione; atrion propone il tipo di contratto, il termine e le scadenze di disdetta.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**, per i mandati che vedono.

## Passaggi

1. Apri **Amministrazione › Contratti di locazione › Contratti di locazione** e fai clic su **Nuovo**. Scegli l'**Oggetto**, il **Conduttore** e l'**Inizio della locazione**. Per una durata determinata imposta **A tempo determinato fino al**. Salva con **Salva**: il contratto ha ora un numero ed è una bozza.

    ![Contratto di locazione in bozza](../../../assets/screenshots/mietvertrag-erfassen/01-entwurf.png)

2. Nella scheda **Condizioni** controlla il termine di disdetta, le scadenze di disdetta e la durata minima. Se è un'**Abitazione familiare**, metti la spunta.

    ![Condizioni di un contratto](../../../assets/screenshots/mietvertrag-erfassen/02-konditionen.png)

3. Se ne fanno parte un posteggio o un locale hobby, inserisci un contratto separato e scegli il contratto dell'appartamento sotto **Contratto principale** nella scheda **Oggetto**.

    ![Contratto di un posteggio con il suo contratto principale](../../../assets/screenshots/mietvertrag-erfassen/03-verknuepft.png)

4. Apri il contratto dell'appartamento e fai clic su **Attivare**. I contratti collegati vengono attivati insieme, tutti o nessuno.

    ![Contratto attivo con un posteggio collegato](../../../assets/screenshots/mietvertrag-erfassen/04-aktiv.png)

## Note

- Se all'attivazione manca qualcosa, atrion mostra tutto in una volta.
- Con l'attivazione lo sfitto dell'oggetto termina il giorno prima dell'inizio della locazione. Se l'oggetto è già affittato, atrion indica il contratto esistente.
- Il numero è composto dal numero dell'oggetto e da un numero progressivo: **12/101-3** è il terzo contratto dell'oggetto 12/101. Non viene mai riassegnato.
- Da **Attivo** in poi oggetto, tipo di contratto e inizio della locazione sono bloccati. Li modifichi con **Modificare i dati di base** e indichi il motivo.
- All'attivazione il contratto riprende denominazione, locali accessori e uso comune [dall'oggetto](../bestand/objekt-mietvertrag.md). Le modifiche successive all'oggetto non cambiano il contratto, a meno che tu non faccia clic su **Riprendere di nuovo dall'oggetto**.
- Il numero del conduttore del sistema precedente si trova sotto **Numero conduttore precedente**; la ricerca trova il contratto anche così.
- Un atrion Administrator rimuove una bozza inserita per errore con **Eliminare l'inserimento errato**.
- Tramite l'interfaccia: `lease_create`, `lease_update` e `lease_activate`.
