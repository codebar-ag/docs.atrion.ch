---
description: "Nell'app Qualità dei dati, guardare i risultati dei controlli, applicare una proposta o scartare un risultato."
---

# Gestire i risultati

Vedere cosa hanno trovato i controlli e sistemare ogni risultato: correggere il record, applicare la proposta o scartare il risultato.

## Chi può farlo

Le persone con il ruolo **atrion User**. Vedono i risultati dei mandati che possono vedere e i risultati senza mandato, per esempio su un contatto.

## Passaggi

1. Apri **Qualità dei dati › Risultati**. L'elenco mostra i risultati attivi, raggruppati per categoria. Apri una categoria.

    ![Apri Qualità dei dati › Risultati e apri una categoria](../../assets/screenshots/befunde-bearbeiten/01-liste.png)

2. Clicca un risultato. Mostra il controllo, il problema, il record, il valore attuale e, se c'è, la **Proposta**. **Apri il record** apre il record per correggerlo. **Applica** inserisce la proposta. Se il risultato non è pertinente, clicca **Scartare**.

    ![Un risultato con Apri il record, Applica e Scartare](../../assets/screenshots/befunde-bearbeiten/02-befund.png)

## Note

- La colonna **Prossimo passo** dice cosa fare. **Applicabile**: atrion ha esattamente una proposta sicura, basta **Applica**. **Scelta necessaria**: sono possibili più risultati; **Scegli** li mostra con la loro corrispondenza e prendi quello giusto. **Completare a mano**: non c'è una proposta, correggi tu il record. Puoi filtrare e raggruppare per questa colonna.
- Se un'esecuzione successiva non trova più il problema, il risultato è **Risolto**. Se il problema torna, il risultato torna attivo.
- Un risultato scartato resta scartato finché il controllo trova la stessa cosa. Se i fatti cambiano torna attivo; corretto il problema, è **Risolto**. **Riattivare** lo ripristina.
- **Applica** c'è solo quando il controllo ha una proposta, per esempio la grafia della Posta, un IDI da ZEFIX o un EGID dal REA. atrion la applica con la stessa funzione che useresti a mano e registra la modifica nella cronologia.
- Per una via sconosciuta il risultato indica le più simili del NPA; se una via con lo stesso nome si trova sotto un altro NPA della stessa località, viene per prima. Per un'azienda cancellata indica quella che l'ha ripresa, se ZEFIX ne conosce una.
- I conti dei mandati li confermi con **Conferma i conti**, nel risultato o in alto nell'elenco per più risultati selezionati. Il filtro **Conto non confermato** li mostra tutti, vedi [Confermare i conti bancari dei mandati](index.md#confermare-i-conti-bancari-dei-mandati).
- Per gestire più risultati insieme, selezionali nell'elenco e fai clic in alto su **Applica** o **Scartare**. atrion indica quanti ne ha applicati o scartati; i risultati senza proposta restano aperti.
- In un risultato **Applica** è evidenziato se c'è una proposta, altrimenti **Apri il record**.
- L'elenco si apre con il filtro **I miei mandati**: i risultati dei mandati seguiti da uno dei tuoi team, direttamente o tramite l'amministrazione, i risultati dei mandati senza team (nemmeno la loro amministrazione ne ha) e i risultati senza mandato. Toglilo con **×** per vedere tutto.
- L'elenco si apre anche con il filtro **Mandati scelti**: mostra i risultati dei mandati scelti nel selettore delle società in alto a destra e i risultati senza mandato. Se lì è scelta solo la società di amministrazione o sono scelte tutte le voci, l'elenco si apre senza questo filtro e mostra tutti i risultati. Senza di esso vedi i risultati di tutti i mandati che puoi vedere.
- I filtri **Attivo**, **Scartato** e **Risolto** e le categorie restringono l'elenco. In **Raggruppa per** trovi **Categoria**, **Controllo**, **Problema** e **Mandato**.
- Gli identificativi REA mancanti di edifici e oggetti compaiono qui come risultati del controllo **Identificativi REA mancanti**.
