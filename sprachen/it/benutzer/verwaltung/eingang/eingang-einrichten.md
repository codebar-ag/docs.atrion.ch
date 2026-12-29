---
description: "Configurare la posta in arrivo di atrion: scegliere il provider di IA per il riconoscimento e un indirizzo e-mail per posta e scanner."
---

# Configurare la posta in arrivo

La posta in arrivo funziona subito. Con un provider di IA atrion compila i dati da solo; con un indirizzo e-mail riceve anche e-mail e scansioni.

## Chi può farlo

Per l'IA le persone con il ruolo **atrion Administrator**. Per l'indirizzo e-mail le persone con diritti di amministrazione in Odoo (**Impostazioni**).

## Passaggi

1. Apri **IA › Utilizzi** e scegli **Riconoscere i documenti**. Scegli il **Provider** e il **Modello**. Sono proposti solo i provider che possono ricevere dati personali. **Chiamate al giorno** limita quante volte atrion lo interroga. Se arrivano molte scansioni o foto di scarsa qualità, scegli anche per **Leggere scansioni e foto** un provider con un modello OCR; riceve allora il file.

    ![L'utilizzo Riconoscere i documenti](../../../assets/screenshots/eingang-einrichten/01-verwendung.png)

2. Apri **Posta in arrivo › Configurazione**. Inserisci un nome sotto **Indirizzo**, per esempio `documenti`. Sotto **Accetta e-mail da** decidi chi può scrivere a questo indirizzo: **Tutti** o solo i **Contatti noti**. **Personale interno** si può scegliere solo se è installata l'app di Odoo **Dipendenti**. Salva.

    ![L'indirizzo e-mail della posta in arrivo](../../../assets/screenshots/eingang-einrichten/02-adresse.png)

3. Configura lo scanner in modo che invii a questo indirizzo. Ogni allegato diventa un documento a sé nella posta in arrivo.

## Note

- Autorizza un provider per i dati personali solo se hai con lui un contratto per il trattamento dei dati su incarico. Maggiori dettagli sotto [Protezione dei dati](atrion_inbox.md#protezione-dei-dati).
- Senza provider atrion legge comunque i documenti, e la ricerca ne trova il testo. Propone mandato e immobile solo se nel testo c'è un riferimento di atrion, per esempio D-2026-0001. Senza provider non riconosce tipo di documento, indirizzo, nomi e date; questi dati li compili tu.
- Se il provider non è raggiungibile, i documenti aspettano e atrion riprova più tardi. Puoi archiviarli comunque.
- Perché arrivino le e-mail, il tuo partner di hosting deve collegare la posta in entrata del dominio ad atrion.
- Dai il ruolo **atrion Posta in arrivo: archiviare** alle persone che trattano la posta in arrivo.
