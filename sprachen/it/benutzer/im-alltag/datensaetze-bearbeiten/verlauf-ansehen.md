---
description: "Consultare la cronologia di un record in atrion: ogni modifica con persona, canale, valore precedente e nuovo, e gli eventi."
---

# Consultare la cronologia

Vedere chi ha modificato cosa in un record e quando, e cosa gli è successo.

## Chi può farlo

Tutte le persone che vedono il record. Vedi solo i campi che puoi leggere anche nel modulo. Tutti i record di atrion hanno la scheda **Cronologia**, per esempio mandati, contatti, parti, immobili e dati di base.

## Passaggi

1. Apri il record e scegli la scheda **Cronologia**. La modifica più recente è in alto. Ogni riga mostra quando e da chi è stato modificato qualcosa, tramite quale **Canale** (per esempio l'interfaccia, l'API o MCP), quale **Campo** con **Prima** e **Dopo**, e in **Attivato da** quale altra operazione ha causato la modifica. Anche eventi come l'attivazione di un mandato figurano nella cronologia.

    ![Apri il record e scegli la scheda Cronologia](../../../assets/screenshots/verlauf-ansehen/01-verlauf.png)

## Note

- Contratto di locazione, oggetto e immobile mostrano anche cosa è successo a ciò che ne fa parte: garanzia, pigione, fideiussione, sfitto, pigione teorica, proprietà e documenti. **Attivato da** indica allora il record. Vedi solo ciò che puoi vedere anche altrove.
- Sotto le modifiche si trovano, chiusi, **Sistema** (chi ha creato il record e quando) e, per i record importati, **Importazione** (vecchio sistema e vecchio numero). Un clic li apre.
- Nella cronologia giorni e ore compaiono come nel modulo, le ore nel tuo fuso orario. Tramite REST e MCP (`record.history`) arrivano in formato ISO.
- Una modifica compare nella cronologia circa un minuto dopo il salvataggio.
- Se qualcuno modifica lo stesso record più volte in un passaggio, c'è una sola riga con il primo valore precedente e l'ultimo nuovo.
- La cronologia proviene dall'[audit](../../administration/audit/audit_trail.md) e non può essere modificata. Chi ha il diritto **Audit: Lettura** trova tutte le voci in [Ricostruire le modifiche](../../administration/audit/aenderungen-nachvollziehen.md).
