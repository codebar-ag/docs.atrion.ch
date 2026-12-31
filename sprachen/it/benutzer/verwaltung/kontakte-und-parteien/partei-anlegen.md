---
description: "Registrare una parte in atrion: creare una comunione, ad esempio una comunione ereditaria o una coppia sposata, con tipo, nome e indirizzo."
---

# Registrare una parte

Creare una parte, ad esempio una comunione ereditaria, perché possa diventare titolare di un mandato.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**.

## Passaggi

1. Apri **Amministrazione › Contatti › Parti** e fai clic su **Nuovo**.

    ![Apri Amministrazione › Contatti › Parti e fai clic su Nuovo](../../../assets/screenshots/partei-anlegen/01-neu.png)

2. Scegli il **Natura**. Per una comunione scegli **Comunione** e il **Tipo di comunione**, ad esempio **Comunione ereditaria**. Inserisci l'indirizzo a cui vanno le lettere. Nella scheda **Membri** inserisci i membri, con ruolo, quota e **Membro dal**. atrion forma da sé il nome; per dare un nome proprio, scrivilo in alto nel titolo. Salva poi con **Salva**.

    ![Scegli il tipo e inserisci l'indirizzo](../../../assets/screenshots/partei-anlegen/02-formular.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255250400?dnt=1&title=0&byline=0&portrait=0" title="Video: Registrare una parte" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- Per una persona o un'azienda scegli un contatto esistente come **Contatto indirizzo** invece di un indirizzo.
- atrion assegna il numero della parte al salvataggio.
- Il tipo di una parte non si può più modificare quando ha membri o è titolare di un mandato.
- Ogni parte ha almeno un membro, anche una comunione. Ogni tipo ha inoltre regole proprie, valide ovunque, anche tramite l'interfaccia per programmi o con uno strumento MCP:

    | Tipo di comunione | Membri | Aziende | Quote | Ruolo senza indicazione |
    |---|---|---|---|---|
    | Coppia sposata o unione domestica registrata | da 1 a 2 | no | nessuna | Coniuge |
    | Concubinato | da 1 a 2 | no | facoltative | Partner |
    | Appartamento condiviso | da 1 | no | nessuna | Coinquilino/a |
    | Comunione ereditaria | da 1 | sì | nessuna | Erede |
    | Comproprietà | da 1 | sì | obbligatorie, 100 % in totale | Comproprietario/a |
    | Comunione dei comproprietari per piani (PPP) | da 1 | sì | nessuna | Membro |
    | Società semplice | da 1 | sì | facoltative | Socio |
    | Altro | da 1 | sì | facoltative | Membro |

- Senza nome proprio, atrion forma il nome di una comunione dai suoi membri attuali: «Anna e Beat Muster» per una coppia, «Muster, Keller e Weber» per più persone, da quattro nomi «Muster e consorti», «Comunione ereditaria» con la persona defunta, «PPP» con la via del suo immobile. Se cambia un membro o il suo nome, atrion adatta il nome e registra la modifica nella cronologia.
- Una PPP senza immobile prende il nome dalla propria via, ma mai da un indirizzo con **c/o**. Se manca anche questa, porta il nome del suo tipo finché non registri l'immobile.
- A ogni comunione puoi dare un nome proprio nel titolo, ad esempio «Famiglia Muster». Resta anche se cambiano i membri o l'indirizzo; **Nome inserito a mano** è allora spuntato. Se svuoti il titolo e salvi, atrion forma di nuovo il nome da sé.
- In **Osservazione** annoti ciò che serve sapere solo internamente. Una comunione ha un'osservazione propria; per una persona o un'azienda è la stessa del contatto.
- Una persona o un'azienda è automaticamente il proprio membro.
- Se un programma crea tramite l'interfaccia una comunione e ne esiste già una con gli stessi membri, atrion rifiuta. Si confrontano solo le comunioni: la parte propria di una persona non conta come doppione.
- Per una comunione, **Membro dal** è impostato su oggi. Se nessuno sa da quando qualcuno ne fa parte, svuota il campo: l'appartenenza vale allora per ogni giorno. Per una persona o un'azienda resta vuoto.
- Altri membri li aggiungi più tardi nella parte con **Aggiungi membro**. Chi ne fa già parte è indicato in [Consultare le parti](parteien.md).
