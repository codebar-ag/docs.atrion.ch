---
description: "Rispondere a una domanda d'informazione in atrion: inserire la domanda, verificare l'identità e creare l'informazione in PDF."
---

# Fornire l'informazione

Una persona vuole sapere quali dati hai su di lei. Hai 30 giorni per rispondere.

<figure class="atrion-abbildung" markdown="0">
--8<-- "auskunft-ablauf.svg"
</figure>

## Chi può farlo

Le persone con il diritto **atrion Protezione dei dati: esportazione**.

## Passaggi

1. Apri **Amministrazione › Contatti › Protezione dei dati** e inserisci la domanda con la persona e la data sotto **Ricevuta il**. atrion imposta **Scade il** e lo ricorda alla persona responsabile con un'attività.

    ![Domanda di una persona](../../../assets/screenshots/auskunft-erteilen/01-begehren.png)

2. Fai clic su **Verificare l'identità** e indica come hai riconosciuto la persona, ad esempio con un documento d'identità.

    ![Verificare l'identità della persona](../../../assets/screenshots/auskunft-erteilen/02-identitaet.png)

3. Fai clic su **Creare l'informazione**, scegli la lingua e poi **Creare e archiviare**. Puoi scaricare subito il PDF; si trova anche tra i documenti della persona.

    ![Creare e archiviare l'informazione](../../../assets/screenshots/auskunft-erteilen/03-auskunft.png)

4. Consegna l'informazione, fai clic su **Concludere** e scegli come è arrivata alla persona.

    ![Concludere la domanda](../../../assets/screenshots/auskunft-erteilen/04-abschliessen.png)

## Note

- L'informazione indica dati personali, indirizzi, coordinate bancarie, appartenenze, utilizzi, origine, destinatari, conservazione e modifiche dei dati.
- Un contratto che non è mai iniziato vi figura con «non ha avuto luogo». Se hai [unito](../../verwaltung/kontakte-und-parteien/kontakt-pflegen.md#unire-contatti) dei contatti, l'informazione contiene anche le modifiche, i nomi precedenti e le chiamate all'IA dei contatti eliminati.
- Per ogni destinatario l'informazione indica lo Stato e, fuori dalla Svizzera, la garanzia. Inserisci entrambi nel client API e nel provider di IA: **Trattamento dei dati in** e **Garanzia all'estero**. Se un destinatario si impegna solo per un'area, scegli **Area invece di uno Stato**. Per OpenAI, Mistral e Anthropic atrion propone il luogo. Se manca qualcosa, atrion mostra **Stato o garanzia mancante**.
- Gli altri membri di una comunità compaiono solo con nome e ruolo.
- Senza una domanda, crei l'informazione direttamente sul contatto: nel menu **⋮** accanto al nome, con **Creare l'informazione**.
- Se non fornisci l'informazione, scegli **Rifiutare** e indica il motivo.
- Una domanda conclusa viene archiviata, mai eliminata.
