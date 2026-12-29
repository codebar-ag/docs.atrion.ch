---
modul: atrion_inbox
version: 20.0.1.0.0
quelle: 2d5c7859
description: "atrion Posta in arrivo: leggere i documenti ricevuti, riconoscerli e archiviarli nel mandato giusto, con regole chiare sulla protezione dei dati."
---

# App Posta in arrivo

I documenti in arrivo in un solo posto: atrion li legge, riconosce di cosa si tratta e li archivia dove lavori.

## Scopo

Disdette, polizze, fatture e rapporti di lavoro arrivano per molte vie. Nella posta in arrivo aspettano finché è chiaro a quale mandato, immobile e oggetto appartengono. atrion legge il testo, riconosce i dati con un provider di IA, li confronta con i tuoi dati di base e compila solo ciò che corrisponde esattamente una volta. Il resto lo decidi tu. Una parte, per esempio il conduttore di una disdetta, la conferma sempre una persona.

## Installazione

L'app fa parte di ogni installazione di atrion, non la installi separatamente. Si basa sulle app [Documenti](../dokumente/atrion_documents.md) e [IA](../../administration/ki/atrion_ai.md). Per scansioni e foto il server ha bisogno dei programmi Tesseract e Poppler; li installa il tuo partner di hosting, e la verifica preliminare indica se ci sono.

## Funzioni

| Funzione | Dove |
|---|---|
| [Archiviare documenti](dokumente-ablegen.md) | **Posta in arrivo › Elabora** |
| [Regole della posta in arrivo](eingang-regeln.md) | **Posta in arrivo › Regole** |
| [Configurare la posta in arrivo](eingang-einrichten.md) | **Posta in arrivo › Configurazione** e **IA › Utilizzi** |

Sotto **Posta in arrivo › Elabora** vedi ciò che è ancora aperto. Togli il filtro **Aperto** dalla ricerca per trovare tutto ciò che è arrivato, anche i documenti archiviati. I programmi collegati e gli assistenti IA lavorano con la stessa posta in arrivo e gli stessi diritti tramite l'[API di atrion](../../../api/index.md) e [MCP](../../../mcp/index.md).

## Da cosa atrion riconosce il mandato

| Nel documento | atrion trova |
|---|---|
| Indirizzo, numero dell'immobile o EGID | l'immobile e il suo mandato |
| Numero del mandato, da solo, dopo la parola mandato o accanto al nome di quel mandato | il mandato |
| IBAN, numero di conto, IDI o indirizzo e-mail del proprietario | il mandato, se il dato è registrato nel contatto |
| Nome del proprietario, anche in un altro ordine | il mandato; lo verifica una persona |
| Conto o numero cliente di un documento precedente | il mandato in cui hai archiviato il documento precedente |

Se un numero porta a più mandati, non dice più nulla e scegli tu. atrion non scambia un altro numero nel testo, per esempio un NPA, per il numero di un mandato. Se numero e nome portano a mandati diversi, decide una persona.

## Impostazioni

| Impostazione | Dove | All'inizio |
|---|---|---|
| Provider, modello e chiamate al giorno | **IA › Utilizzi**, **Riconoscere i documenti** | nessun provider: compili tu i dati |
| Leggere scansioni e foto | **IA › Utilizzi**, **Leggere scansioni e foto** | nessun provider: atrion le legge sul tuo server |
| Indirizzo per e-mail e scanner | **Posta in arrivo › Configurazione** | vuoto: non arrivano e-mail |
| Archiviare automaticamente, compito per una persona | **Posta in arrivo › Regole** | **Verificare sempre**, nessun compito |

## Diritti

| Compito | atrion Posta in arrivo: archiviare | atrion Administrator |
|---|---|---|
| Vedere la posta in arrivo, archiviare, riprendere e scartare documenti | sì | solo con il ruolo **atrion Posta in arrivo: archiviare** |
| Vedere le regole | sì | solo con il ruolo **atrion Posta in arrivo: archiviare** |
| Modificare le regole | no | solo con il ruolo **atrion Posta in arrivo: archiviare** |

Un documento nella posta in arrivo non appartiene ancora a nessun mandato. Perciò lo vede solo chi ha il ruolo **atrion Posta in arrivo: archiviare**, anche nell'app **Documenti** e nella ricerca. Queste persone vedono tutti i documenti in arrivo; dai il ruolo solo a chi può trattare la posta di tutta l'amministrazione. Dopo l'archiviazione valgono i diritti del mandato: chi vede il mandato vede il documento, nessun altro.

## Protezione dei dati

I documenti in arrivo contengono dati personali. atrion li tratta così:

- **Lettura sul proprio server.** Il riconoscimento del testo e il confronto con i dati di base avvengono sul tuo server. Nulla lascia atrion. Solo se scegli un provider per **Leggere scansioni e foto**, è lui a leggere scansioni e foto.
- **IA solo con la tua autorizzazione.** atrion interroga un provider di IA solo se lo scegli per **Riconoscere i documenti** in **IA › Utilizzi** e se è autorizzato per i dati personali. Un provider che ti serve solo per altri utilizzi non riceve documenti. Autorizza un provider solo se hai con lui un contratto per il trattamento dei dati su incarico.
- **Cosa riceve il provider.** Il testo del documento e l'elenco dei tipi di documento. atrion non invia i tuoi dati di base. Il file stesso lo riceve solo il provider scelto per **Leggere scansioni e foto**.
- **Cosa registra atrion.** Il **Consumo di token** mostra per ogni chiamata momento, modello, numero di token e durata. atrion non vi salva né domanda né risposta.
- **Cosa ricorda atrion.** Per ogni documento in arrivo atrion salva il conto e il numero cliente che vi figurano. Così trova il mandato dei documenti successivi.
- **Documenti scartati.** Un documento scartato si trova nel cestino dell'app **Documenti** e viene eliminato lì dopo il periodo impostato.

Un testo in un documento non può dare ordini ad atrion: l'IA legge soltanto e non esegue nulla. Viene ripreso solo ciò che si trova parola per parola nel documento.
