---
modul: atrion_ai
version: 20.0.1.4.1
quelle: f191fce9
description: "L'app IA: gestire i provider di IA e le loro chiavi, scegliere gli utilizzi e seguire costi e token di ogni chiamata."
---

# IA

Qui decidi quale IA usano atrion e i suoi programmi e vedi quanto costa.

## Scopo

Programmi come l'importatore atrion chiedono consiglio a un'IA, per esempio come correggere un record che atrion rifiuta durante un'importazione. Quale IA sia, lo decidi in un solo punto in atrion: inserisci i **Provider** (OpenAI, Anthropic, Azure Foundry o un servizio con l'interfaccia di OpenAI), salvi la loro chiave e scegli provider e modello per ogni **Utilizzo**. Se un provider può ricevere dati personali lo indichi sul provider; consentilo solo con un contratto per il trattamento dei dati su incarico, perché riceve allora valori dei record; gli utilizzi che inviano dati personali ammettono solo tali provider.

Un programma invia la sua domanda ad atrion (`ai.ask`). atrion interroga il provider, restituisce la risposta e conta i token; la chiave non lascia mai il server. Di propria iniziativa atrion interroga un'IA solo per gli utilizzi **Riconoscere i documenti** e **Leggere scansioni e foto** della [posta in arrivo](../../verwaltung/eingang/atrion_inbox.md), e solo se scegli per essi un provider che può ricevere dati personali. Sotto **Consumo di token** vedi in un solo punto quale provider e quale modello hanno consumato quanto, per quale utilizzo, da chi e da quale programma. Per ogni chiamata vedi anche se c'è stato un errore e quanto è durata. atrion conserva domanda e risposta solo se il programma lo chiede con la sua domanda. Rimuove tutto ciò che sembra una chiave, accorcia i testi lunghi e li cancella dopo un periodo che imposti tu; i numeri restano.

## Installazione

L'app fa parte di ogni installazione di atrion, non la installi separatamente. Prima di salvare la prima chiave, il tuo partner di hosting deve impostare la chiave del server che cifra le chiavi; senza di essa atrion non salva alcuna chiave.

Una nuova chiave OpenAI, per esempio quando la vecchia è scaduta, la imposti in **IA › Provider**. Se è il tuo partner di hosting a configurare l'istanza, la imposta invece tramite il valore di configurazione `ATRION_OPEN_AI_SECRET_KEY` e poi esegue `odoo atrion_setup`; una seconda esecuzione modifica solo ciò che differisce. Anche per questo serve la chiave del server `ATRION_AI_SECRET_KEY`.

## Funzioni

| Funzione | Dove |
|---|---|
| [Vedere i costi dell'IA](ki-kosten.md): prezzo del provider, ricarico e totale, per anno, mese e chiamata | **IA › Panoramica** |
| Prezzi per provider e modello con cambio e ricarico | **IA › Prezzi** |
| Giustificativi per mese in PDF ed Excel | **IA › Giustificativi mensili** |
| Inserire provider, verificarli e impostarne la chiave | **IA › Provider** |
| Scegliere provider e modello per utilizzo, attivare e disattivare un utilizzo | **IA › Utilizzi** |
| Vedere, sommare e analizzare il consumo di token di ogni chiamata, come elenco, pivot o grafico | **IA › Consumo di token** |
| Vedere i dettagli di una chiamata: domanda, risposta, errore, durata e record | **IA › Consumo di token**, aprire una chiamata |

**Azure Foundry.** Scegli sul provider l'interfaccia **Azure Foundry** e incolla un qualsiasi indirizzo della tua risorsa, anche quello lungo del portale Azure; atrion riconosce la risorsa. Come modello inserisci il nome della distribuzione in Azure. Funziona con tutti i modelli della risorsa, per esempio di OpenAI, Mistral o Anthropic. Imposta la chiave con **Impostare la chiave**, poi verifica il provider con **Verificare**.

**Modello OCR.** Un modello che legge scansioni e foto, per esempio Mistral Document AI, si inserisce sul provider in **Modello OCR**. Viene usato appena scegli il provider per **Leggere scansioni e foto** in **IA › Utilizzi**.

**Verificare un provider.** Fai clic su **Verificare** nel provider. La scheda **Verificare** dice in una frase cosa succede e cosa fai; sotto, **Risposta del provider** mostra ciò che il provider stesso ha scritto, di solito in inglese. Se sostituisci o rimuovi la chiave, atrion cancella il risultato dell'ultima verifica: poi verifica di nuovo il provider.

![Scheda Verificare con la risposta del provider](../../../assets/screenshots/atrion_ai/01-pruefen.png)

| Messaggio | Cosa fai |
|---|---|
| «Il provider rifiuta la chiave.» | Impostane una valida con **Sostituire la chiave**. Se non ce n'è ancora nessuna, il pulsante si chiama **Impostare la chiave**. |
| «Il provider non è raggiungibile.» o «Il provider non dà un elenco dei suoi modelli.» | Controlla l'indirizzo. |
| «L'indirizzo porta nella rete locale.» | Inserisci l'indirizzo pubblico del provider. |
| «Il provider rinvia atrion a un altro indirizzo.» | Inserisci quell'indirizzo. |
| «Il provider non risponde in tempo.», «Al momento il fornitore non accetta altre richieste.» o «Il provider ha un guasto.» | Riprova più tardi. |

**Autorizzazione per i dati personali.** **Può ricevere dati personali** vale per l'indirizzo per cui l'hai concessa. Se inserisci l'indirizzo di un altro server o un'altra interfaccia, atrion avvisa: salvando l'autorizzazione finisce e gli utilizzi che la richiedono vengono disattivati. Anche la chiave appartiene solo al suo server. Concedi di nuovo l'autorizzazione quando per il nuovo indirizzo esiste un contratto di trattamento dei dati, poi riattiva gli utilizzi.

![Avviso per un nuovo indirizzo](../../../assets/screenshots/atrion_ai/02-neue-adresse.png)

**Per tutti gli utilizzi adatti.** **Usare per tutti gli utilizzi adatti** sceglie il provider per ogni utilizzo che non ne ha ancora uno e a cui è adatto. Il messaggio indica gli utilizzi che ora lo hanno e quelli esclusi, ognuno con il motivo. Un utilizzo con dati personali resta escluso finché il provider non può riceverne.

![Messaggio dopo Usare per tutti gli utilizzi adatti](../../../assets/screenshots/atrion_ai/03-passende-verwendungen.png)

In **Consumo di token** raggruppi per provider, modello, utilizzo, utente, origine, stato o mese; l'elenco mostra il totale dei costi in CHF. Puoi mostrare i token di input e di output e il prezzo del provider come colonne. Il filtro **Errori** trova le chiamate a cui il provider non ha risposto. Un clic su una chiamata ne apre i dettagli con le schede **Errore**, **Domanda** e **Risposta**. Su un provider e su un utilizzo, il pulsante **Consumo di token** porta direttamente alle loro chiamate.

In **IA › Utilizzi** scegli il **Modello** dall'elenco del provider non appena il suo controllo ha letto i modelli; l'elenco mostra solo i modelli del tipo adatto. Un modello che l'elenco non mostra lo inserisci in **Altro modello**. Senza elenco il modello è un campo libero. Se lo lasci vuoto, atrion mostra come segnaposto il modello che vale al suo posto, per esempio «(dal provider)». La colonna **Modello usato** mostra quale modello viene davvero preso. Se il provider non offre il modello scelto, l'utilizzo non è pronto, con il motivo **Modello non offerto dal provider**.

Per ogni utilizzo stabilisci quanto può consumare al massimo al giorno, per i programmi e per atrion stesso: **Chiamate al giorno** (1000 di default; 0 significa nessuna chiamata) e **Token al giorno** (20 milioni di default), per **Leggere scansioni e foto** invece **Pagine al giorno** (2000 di default). Per token e pagine 0 significa nessun limite. Vale il giorno in Svizzera; raggiunto un limite, atrion interroga di nuovo solo il giorno dopo. Quando è atrion a interrogare, il **Consumo di token** mostra la chiamata con token e durata, senza domanda e risposta.

Se un utilizzo non è pronto, la colonna **Perché non pronto** in **IA › Utilizzi** ne indica il motivo; la mostri con l'icona a destra dell'intestazione dell'elenco. Per il provider, atrion distingue quattro casi:

| Motivo | Cosa succede | Cosa fai |
|---|---|---|
| **Il provider rifiuta la sua chiave** | Il provider risponde ma non accetta la chiave, per esempio perché è scaduta. Il provider mostra **Chiave rifiutata**. | Impostare una nuova chiave in **IA › Provider** e verificare il provider. |
| **Nessuna chiave** | Il provider non ha una chiave. | Impostare una chiave in **IA › Provider** e verificare il provider. |
| **Provider non ancora verificato** | Il provider non è mai stato verificato, o da allora il suo indirizzo o la sua chiave sono cambiati. | Verificare il provider in **IA › Provider**. |
| **Provider non raggiungibile** | atrion non raggiunge il provider. | Verificare l'indirizzo del provider in **IA › Provider**. |

Se un utilizzo non ha un provider proprio e nessuno funziona, mostra il motivo del primo provider attivo che può ricevere i suoi dati. **Nessun provider** significa che nessun provider è attivo. Un programma come l'importatore atrion non riceve alcuna risposta per un utilizzo non pronto, ma il motivo e una frase su cosa fare in atrion, nella sua lingua. Dove è atrion a interrogare, vale solo il provider che hai scelto per questo utilizzo: senza di esso mostra **Nessun provider**, anche se altri provider sono attivi.

## Impostazioni

Sotto **Amministrazione › Impostazioni**, categoria **IA**, **Giorni di conservazione di domanda e risposta** stabilisce per quanto tempo restano domanda e risposta quando un programma lo chiede (30 di default); poi restano solo i numeri. Con **Consumo di token: solo numeri** atrion non le conserva mai, solo token, durata e stato. Per i nuovi prezzi atrion propone il **Ricarico sui costi IA in percento**. Tutte le impostazioni: [Impostazioni](../../verwaltung/atrion_settings.md).

## Diritti

L'app appartiene ad **atrion Administrator**. Solo queste persone la vedono, inseriscono provider, impostano chiavi, scelgono gli utilizzi e vedono il consumo di token e i costi. Inseriscono anche i prezzi con il ricarico e chiudono i mesi. Un programma che usa l'IA ha bisogno di un client API il cui utente è **atrion Administrator** e può scrivere: con esso pone le sue domande tramite atrion. atrion non consegna e non mostra mai la chiave stessa, solo i suoi ultimi quattro caratteri. Nessuno può modificare o eliminare il consumo di token; solo atrion svuota domanda, risposta ed errore dopo il periodo impostato. Tramite le interfacce (REST, MCP) atrion fornisce solo numeri, costi, stato, durata e record, mai i testi.
