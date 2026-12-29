---
description: "Aggiungere documenti in atrion: archiviarli nel mandato, nell'immobile, nell'oggetto o nella parte con il loro tipo di documento."
---

# Aggiungere documenti

Archivi un file dove deve stare. atrion gli dà un riferimento e lo mette nella cartella dell'immobile o del mandato.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**, per i mandati che vedono.

## Passaggi

1. Apri il mandato, l'immobile, l'edificio, l'oggetto o la parte e scegli la scheda **Documenti**. Fai clic su **Aggiungi** o trascina i file sulla scheda. Scegli il **Tipo di documento** e fai clic su **Aggiungi**.

    ![Aggiungere un documento](../../../assets/screenshots/dokumente-hinzufuegen/01-hinzufuegen.png)

2. Il documento è nella scheda, con il suo tipo e il suo riferimento. Il numero nella scheda conta tutti i documenti.

    ![Scheda Documenti](../../../assets/screenshots/dokumente-hinzufuegen/02-reiter.png)

## Note

- atrion archivia anche gli allegati nei messaggi di un record.
- Una nuova versione mantiene il riferimento; le versioni precedenti restano.
- I documenti vengono archiviati. Si possono eliminare solo dopo il periodo di conservazione, che dipende dal tipo di documento e dal mandato.
- Un file può avere al massimo la dimensione impostata sotto [Impostazioni](../atrion_settings.md), 50 MB dopo l'installazione.
- Tramite l'interfaccia: `document_create`, `document_update` e `document_archive`.
