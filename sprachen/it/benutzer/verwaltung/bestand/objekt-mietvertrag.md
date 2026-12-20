---
description: "Cosa nomina il contratto di locazione di un oggetto in atrion: designazione, locali accessori a uso esclusivo, locali a uso comune e una nota."
---

# Oggetto per il contratto di locazione

Nella scheda **Contratto di locazione** di un oggetto registri cosa nomina il contratto oltre all'oggetto stesso: la cantina, la lavanderia, il deposito biciclette e tutto ciò che ne fa parte.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**.

## Passaggi

1. Apri l'oggetto sotto **Amministrazione › Patrimonio immobiliare › Oggetti** e scegli la scheda **Contratto di locazione**. Sotto **Designazione nel contratto** c'è il nome dell'oggetto nel contratto; senza inserimento vale il nome dell'oggetto.

    ![Scheda Contratto di locazione di un oggetto](../../../assets/screenshots/objekt-mietvertrag/01-reiter.png)

2. Sotto **Locali accessori a uso esclusivo** fai clic su **Aggiungi riga** e scegli il **Tipo**, ad esempio cantina o solaio, poi il **Numero** del locale (ad esempio K 05) e la **Superficie (m²)**. Se il locale è a sua volta un oggetto dell'immobile, sceglilo sotto **Oggetto del locale**.

    ![Una cantina come locale accessorio](../../../assets/screenshots/objekt-mietvertrag/02-nebenraum.png)

3. Sotto **A uso comune** spunta ciò che gli inquilini condividono con altri: lavanderia, locale di asciugatura, deposito biciclette, giardino, locale hobby o terrazza sul tetto. Ciò che il contratto nomina ancora, ad esempio un posteggio sul piazzale, va sotto **Nota per il contratto**. Salva con **Salva**.

    ![Uso comune e nota per il contratto](../../../assets/screenshots/objekt-mietvertrag/03-mitbenuetzung.png)

## Note

- I tipi di locali accessori e i locali a uso comune sono elenchi fissi nelle quattro lingue, così il contratto li nomina nella lingua degli inquilini.
- Un locale accessorio che è a sua volta un oggetto deve appartenere allo stesso immobile; un oggetto non può essere il proprio locale accessorio.
- Se locali accessori e uso comune provenivano da un'importazione come testo libero, atrion li ha ripresi una volta in righe e spunte. Ciò che non ha riconosciuto è nella **Nota per il contratto**, parola per parola.
- Tramite l'interfaccia: `unit_update` con `lease_name`, `ancillary_rooms`, `shared_use` e `lease_note`.
