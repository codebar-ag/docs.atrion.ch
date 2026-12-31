---
description: "Numeri esterni di un oggetto in atrion: numeri della ditta di lettura, per elettricità, gas, acqua e la presa in fibra ottica (OTO), con fornitore e validità."
---

# Numeri esterni di un oggetto

Sotto **Numeri esterni** nella scheda **Chiavi e numeri** di un oggetto tieni i numeri che altri danno all'oggetto, ad esempio la ditta di lettura dei contatori, l'azienda elettrica o la presa in fibra ottica (OTO-ID).

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**.

## Passaggi

1. Apri l'oggetto sotto **Amministrazione › Patrimonio immobiliare › Oggetti** e scegli la scheda **Chiavi e numeri**. I **Numeri esterni** sono in basso.

    ![Numeri esterni di un oggetto](../../../assets/screenshots/externe-nummern/01-reiter.png)

2. Fai clic su **Aggiungi riga**. Sotto **Fornitore** scegli chi ha assegnato il numero, poi il **Natura** (lettura contatori, elettricità, gas, acqua o fibra ottica (OTO)), inserisci il **Numero** e la data **Dal**. Salva con **Salva**.

    ![Un nuovo numero esterno](../../../assets/screenshots/externe-nummern/02-zeile.png)

## Note

- Un nuovo numero dello stesso tipo termina il precedente il giorno prima, ad esempio al cambio della ditta di lettura. Il vecchio numero resta in grigio nell'elenco, così la cronologia si conserva.
- Il **Fornitore** è una parte, ad esempio la ditta di lettura come azienda nei contatti.
- **Fino al** non può precedere **Dal**. Finché **Fino al** è vuoto, il numero è valido.
- Tramite l'interfaccia: `unit_update` con `external_numbers`. Le voci con `id` modificano un numero, quelle senza `id` si aggiungono; l'interfaccia non cancella alcun numero.
