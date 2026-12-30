---
description: "Registrare i saldi di apertura in atrion: ciò che conduttori e proprietari devono o hanno pagato in più al giorno di riferimento."
---

# Saldi di apertura

Riprendi gli importi aperti di conduttori e proprietari di un mandato dalla contabilità precedente.

!!! note "atrion non fattura ancora le pigioni"

    I saldi restano come li hai ripresi, finché qualcuno non vi registra qualcosa. Un saldo di apertura mostra quindi la situazione al giorno di riferimento, non quella di oggi.

## Chi può farlo

Le persone con il diritto **Contabile** nella contabilità, per i mandati che vedono.

## Passaggi

1. Apri **Contabilità › Transazioni › Saldi di apertura**. Per ogni mandato l'elenco mostra la registrazione con la data e, se è stornata, da che cosa. Fai clic su **Registra saldi di apertura**.

    ![Elenco dei saldi di apertura](../../../assets/screenshots/eroeffnungssaldi/01-liste.png)

2. Scegli il mandato e il **Giorno di riferimento**: i saldi valgono alla fine di quel giorno. Inserisci una riga per conto con contatto, immobile e **Saldo**. Se il saldo riguarda esattamente un contratto di locazione o esattamente una proprietà per piani, scegli anche quello. In **Conto precedente** c'è il numero della contabilità precedente.

    ![Registrare i saldi di apertura](../../../assets/screenshots/eroeffnungssaldi/02-erfassen.png)

3. Confronta il totale sotto l'elenco con la contabilità precedente e fai clic su **Registra saldi di apertura**. atrion contabilizza tutte le righe in una sola registrazione e la apre.

    ![Registrazione con i saldi di apertura](../../../assets/screenshots/eroeffnungssaldi/03-buchung.png)

## Correggere saldi errati

I saldi già contabilizzati non si modificano. Li storni e li registri di nuovo.

1. Apri la registrazione, fai clic su **Storna saldi di apertura** e indica il motivo. Entrambe le registrazioni restano. Ciò che era già compensato con i saldi è di nuovo aperto.

    ![Stornare i saldi di apertura](../../../assets/screenshots/eroeffnungssaldi/04-stornieren.png)

2. Nell'elenco fai clic su **Registra saldi di apertura** e scegli il mandato: le righe precedenti ricompaiono. Correggi ciò che era sbagliato e registrale.

## Note

- Un saldo positivo significa che il contatto deve l'importo. Uno negativo significa che ha pagato in più. Zero non è possibile.
- Tutti i saldi stanno sul conto **1100**, anche quelli a credito dei contatti. La contropartita sta sul conto degli utili non distribuiti.
- Ogni mandato ha al massimo una ripresa valida. Se ce n'è già una, atrion ne indica la registrazione.
- L'immobile appartiene al mandato. Il contatto è o era conduttore del contratto scelto o proprietario dell'oggetto scelto.
- Se la contabilità del mandato è già chiusa al giorno di riferimento, atrion rifiuta. Uno storno non è mai precedente al giorno della registrazione.
- Se qualcosa non va, atrion indica gli errori insieme e non contabilizza nulla.
- Tramite l'interfaccia: `opening_balance_create`, su richiesta con un totale di controllo (`total`) e solo come verifica (`dry_run`), e `opening_balance_reverse`.
