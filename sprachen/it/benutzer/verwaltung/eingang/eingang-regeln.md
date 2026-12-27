---
description: "Regole della posta in arrivo di atrion: per tipo di documento archiviare automaticamente o verificare sempre, e creare compiti."
---

# Regole della posta in arrivo

Per ogni tipo di documento decidi se atrion archivia da solo un documento univoco e chi riceve poi un compito.

## Chi può farlo

Le persone con entrambi i ruoli: **atrion Administrator** e **atrion Posta in arrivo: archiviare**. Con il solo ruolo **atrion Posta in arrivo: archiviare** vedi le regole, ma non le modifichi.

## Passaggi

1. Apri **Posta in arrivo › Regole**. Ogni tipo di documento ha una regola. All'inizio c'è ovunque **Verificare sempre**. L'elenco mostra quanti documenti sono già stati verificati e per quanti di essi le proposte erano giuste.

    ![Regole per tipo di documento](../../../assets/screenshots/eingang-regeln/01-regeln.png)

2. Apri una regola. Sotto **Archiviazione** scegli **Archiviare automaticamente** se atrion può archiviare da solo un documento di questo tipo. Sotto **Compito per** scegli la persona che riceve un compito dopo l'archiviazione e, sotto, cosa c'è da fare.

    ![Una regola con un compito](../../../assets/screenshots/eingang-regeln/02-regel.png)

## Note

- atrion archivia automaticamente solo se tutto è univoco. Altrimenti il documento aspetta sotto **Da verificare**.
- Un documento che riporta solo il nome di un mandato lo verifica sempre una persona. Viene archiviato automaticamente solo se contiene anche il numero del mandato, un conto, l'IDI o l'indirizzo e-mail del proprietario, o se atrion trova l'immobile, per esempio dall'indirizzo. Un numero cliente da solo non basta. I contratti di amministrazione e le procure senza numero di mandato li verifichi quindi tu.
- I tipi di documento con una parte, come la disdetta e il contratto di locazione, li verifica sempre una persona.
- Lascia dapprima un tipo di documento su **Verificare sempre** e guarda quante volte le proposte sono giuste. Cambia solo se era sbagliato al massimo un documento su cento.
- Il tuo partner di hosting può misurare prima il riconoscimento, con una serie di prova di 162 documenti inventati e il tuo provider di IA.
- Riceve il compito solo chi vede il mandato del documento.
- Tramite l'interfaccia: `inbox_rule_search`, `inbox_rule_read` e `inbox_rule_update`.
