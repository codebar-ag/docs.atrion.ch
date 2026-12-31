---
description: "Relazioni tra contatti in atrion: curatela, procura, matrimonio e altro, con tipo, base, portata e a chi va la posta."
---

# Relazioni tra contatti

Tra due contatti registri chi rappresenta chi o chi appartiene a chi, ad esempio una curatela dell'ARP, una procura, un'esecuzione testamentaria o un matrimonio. Con **Posta a** decidi se le lettere vanno alla persona, alla sua rappresentanza o a entrambe.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator** vedono e aggiungono relazioni, le terminano e le correggono.

## Passaggi

1. Apri il contatto rappresentato sotto **Amministrazione › Contatti › Contatti** e scegli la scheda **Relazioni**. Mostra ogni relazione con tipo, l'altra persona, **Posta a**, **Dal**, **Fino al** e **Base**.

    ![Scheda Relazioni di un contatto](../../../assets/screenshots/beziehungen/01-reiter.png)

2. Fai clic su **Aggiungi relazione**. Scegli il **Natura** e la **Rappresentanza**, cioè la persona che rappresenta il contatto o gli appartiene, e la data **Dal**. Sotto **Base** scrivi su cosa si fonda la relazione, ad esempio «Decisione ARP del 12.02.2027».

    ![Finestra Aggiungi relazione](../../../assets/screenshots/beziehungen/02-dialog.png)

3. atrion riprende **Posta a** e **Portata** dal tipo; puoi modificarle per questa relazione. Conferma con **Aggiungi**. La relazione compare poi presso entrambi i contatti, ognuno con la propria designazione, ad esempio «Curatela (ARP)» presso l'uno e «Persona sotto curatela» presso l'altro.

    ![La nuova relazione nella scheda Relazioni](../../../assets/screenshots/beziehungen/03-liste.png)

## Posta a

| Scelta | Cosa fa atrion |
|---|---|
| **Persona** | Le lettere vanno al contatto; la relazione non cambia nulla per la posta |
| **Rappresentanza** | Le lettere vanno alla rappresentanza: sotto il nome del contatto figurano «c/o», il nome della rappresentanza e il tipo, poi il suo indirizzo |
| **entrambi** | Il contatto riceve le lettere, la rappresentanza una copia |

La **Portata** indica se la rappresentanza riceve **solo posta** o **rappresenta legalmente** il contatto, come in una curatela o una procura.

## Tipi

I tipi sono fissi: curatela (ARP), tutela, rappresentanza legale (genitori), persona mandataria, esecuzione testamentaria, coniuge, unione domestica registrata e partner di vita. Ogni lato è designato secondo il genere del suo contatto, ad esempio «Moglie» e «Marito». In caso di curatela o tutela il contatto mostra in alto, accanto al nome, un contrassegno, ad esempio «sotto curatela».

## Note

- Una relazione non viene mai cancellata. Quando finisce, fai clic su **Termina** nella sua riga, scegli l'ultimo giorno e un **Motivo della fine**, ad esempio «Revocata dall'autorità» o «Decesso». Resta in grigio nell'elenco.
- Correggi una registrazione errata con **Correggi**: tipo, dal, fino al e motivo della fine, con una nota sotto **Perché si corregge?** per la cronologia.
- Se apri il contatto del rappresentante, la stessa scheda indica chi rappresenta e in quale ruolo.
- Due relazioni dello stesso tipo tra gli stessi contatti non possono decorrere contemporaneamente, e un contatto non può essere in relazione con se stesso.
- Tramite l'interfaccia: `relation_create`, `relation_end` e `relation_correct`.
