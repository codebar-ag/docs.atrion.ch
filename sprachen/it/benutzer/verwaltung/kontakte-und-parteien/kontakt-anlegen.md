---
description: "Creare un contatto in atrion: registrare persona o azienda, nome, indirizzo, lingua e canale di notifica. Passo per passo con immagini."
---

# Creare un contatto

Registrare una persona o un'azienda come contatto in atrion, ad esempio un proprietario.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**.

## Passaggi

1. Apri **Amministrazione › Contatti › Contatti**. L'elenco mostra ogni contatto con numero, nome, NPA, località, e-mail e telefono. Fai clic su **Nuovo**.

    ![Apri Amministrazione › Contatti › Contatti](../../../assets/screenshots/kontakt-anlegen/01-liste.png)

2. Per una persona lascia spento l'interruttore **Ditta** e inserisci **Nome** e **Cognome** nella scheda **Persona**; per un'azienda accendilo e inserisci il nome in alto. Sotto registri **Indirizzo**, **Lingua**, **Canale di notifica** e altri dati, e salvi con **Salva**.

    ![Per una persona lascia spento l'interruttore Ditta e inserisci nome e cognome](../../../assets/screenshots/kontakt-anlegen/02-formular.png)

## Note

- atrion compone la formula di saluto, ad esempio «Gentile Nina», da genere, titolo e nome.
- Inserisci **E-mail**, **Telefono** e **Sito web** direttamente nel modulo, altri numeri e indirizzi (fattura, corrispondenza) nella scheda **Indirizzi e comunicazione**, le coordinate bancarie nella scheda **Banca**. Puoi [mostrare](../../im-alltag/finden-und-ordnen/spalten-anpassen.md) le colonne **Valido fino al** e **Utilizzo**.
- I campi usati di rado si trovano dietro **Altri dati**: per l'indirizzo il complemento, c/o, la casella postale, il cantone e il Paese, accanto il sito web, le etichette e la chiave di ricerca. Quando un campo è compilato lo vedi sempre, il cantone e il Paese non appena l'indirizzo è all'estero. Lo stesso vale per contratto di locazione, immobile, edificio e oggetto.
- Se una casella postale non ha numero, spunta **Casella postale senza numero** e lascia vuoto **Casella postale**: nel blocco indirizzo compare allora solo «Casella postale», nella lingua del contatto. Se nel campo c'è un numero, vale quello. Un indirizzo con casella postale non ha bisogno di una via.
- Data di nascita, nazionalità e altri dati personali sono visibili solo alle persone con il diritto corrispondente.
- atrion assegna il numero di contatto (ad esempio K-10028) al salvataggio.
- Se nome e località, data di nascita o IDI corrispondono a un contatto esistente, il modulo avvisa e lo indica, in alto e proprio dove scrivi il nome. Se è lo stesso, aprilo invece di crearne un secondo. Se salvi comunque, l'audit lo registra.

    ![Avviso: il contatto esiste già](../../../assets/screenshots/kontakt-anlegen/03-doppelt.png)

- Un NPA in Svizzera o nel Liechtenstein ha 4 cifre, negli altri Paesi al massimo 10 lettere e cifre. Via, complemento d'indirizzo, località e c/o hanno al massimo 128 caratteri ciascuno. Se qualcosa è più lungo, atrion non salva e indica il campo. Lo stesso vale per immobili ed edifici e tramite l'interfaccia.
