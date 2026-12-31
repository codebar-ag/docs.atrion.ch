---
description: "Il patrimonio immobiliare in atrion: gli immobili di un mandato con numero, indirizzo, tipo, EGRID, opzione IVA e valori."
---

# Patrimonio immobiliare

Nel menu **Patrimonio immobiliare › Immobili** gestisci gli immobili dei tuoi mandati. Immobili, edifici e oggetti li mostri come elenco o come schede; sul telefono si aprono come schede con numero, nome, indirizzo e le cifre principali. Un immobile appartiene a un solo mandato. Quali mandati puoi vedere lo decidono solo i tuoi diritti, per esempio le amministrazioni in cui sei registrato (vedi [Chi vede cosa](../../administration/berechtigungen/wer-sieht-was.md)).

Il selettore delle società in alto a destra imposta negli elenchi solo un filtro di ricerca. Se lì scegli un mandato (appare come «numero · nome»), gli elenchi in **Patrimonio immobiliare** si aprono con il filtro **Mandati scelti** e mostrano solo questo mandato, i suoi immobili, edifici, oggetti e proprietà; un nuovo immobile appartiene per default a questo mandato. Un clic sul nome sceglie solo questo mandato; più mandati li scegli con le caselle e **Conferma**. Se togli il filtro nella ricerca con **×**, vedi tutto di tutti i mandati che puoi vedere. Se in alto a destra non è scelto alcun mandato ma solo la società di amministrazione, o se tutte le voci sono spuntate, gli elenchi mostrano tutto, e per un nuovo immobile scegli tra tutti i tuoi mandati. Nel mandato i pulsanti **Immobili**, **Oggetti** e **Oggetti sfitti** portano direttamente al patrimonio immobiliare. L'interfaccia non ha un selettore delle società; filtra con `mandate`.

Un immobile comprende:

- il **numero**: atrion propone il prossimo numero libero (da 1, il valore iniziale si cambia in **Amministrazione › Impostazioni**), puoi sovrascriverlo; ogni numero esiste una sola volta,
- il **nome**: se resta vuoto, atrion usa via e numero civico,
- l'**indirizzo**: via, numero civico con complemento (per esempio 12a), NPA e località; appena digiti il NPA, atrion propone località e cantone come per un contatto, e completa il comune dal registro delle località,
- il **tipo** (abitazione, commercio, misto, parcheggio, terreno edificabile) e l'**EGRID** del registro fondiario (CH e 12 cifre),
- il **conto analitico**: atrion lo crea con l'immobile nel piano «Immobili» della società del mandato (codice = numero, nome = numero e nome) e aggiorna numero e nome; quando ha registrazioni, l'immobile resta nel suo mandato,
- l'**opzione IVA** con inizio e fine, oltre al **valore venale** e al **valore fiscale**.

## Edifici

Ogni immobile ha almeno un edificio. Il primo nasce con l'immobile e ne riprende l'indirizzo; aggiungine altri nella scheda **Edifici** dell'immobile o in **Patrimonio immobiliare › Edifici**, per esempio uno per numero civico. Un nuovo edificio nella scheda **Edifici** riprende l'indirizzo dell'immobile; cambi solo ciò che è diverso, per esempio il numero civico. Per il complemento del numero civico mostri lì la colonna **Complemento** con l'icona a destra nell'intestazione dell'elenco. Un edificio ha nome, indirizzo (con complemento del numero civico e cantone come l'immobile), l'**EGID** del registro federale degli edifici e delle abitazioni (ognuno una sola volta), gruppo (complesso, blocco), anno di costruzione e di ristrutturazione, piani, valore assicurativo e volume. Non ha uno stato proprio: quando l'immobile è attivo, indirizzo ed EGID di un edificio salvato sono di sola lettura; li modifichi con **Modificare i dati di base** indicando il motivo. L'ultimo edificio di un immobile non può essere archiviato. In **Osservazione**, nella scheda **Valori**, annoti ciò che serve solo a voi; non compare mai nel contratto né in una lettera.

## Oggetti

Gli oggetti sono appartamenti, uffici, negozi, posteggi e tutto ciò che si affitta. Li trovi nella scheda **Oggetti** dell'immobile e in **Patrimonio immobiliare › Oggetti**, dove ne crei anche di nuovi, in bozza e per un immobile attivo. atrion propone il prossimo numero libero nell'immobile; con il numero dell'immobile l'oggetto si chiama per esempio **12/101**. La ricerca lo trova anche con «12-101» o «12 101». atrion forma il nome da tipo, locali, piano e posizione, per esempio «Appartamento di 3.5 locali, 2° piano sinistra». Se l'immobile ha un solo edificio, viene preimpostato; solo gli oggetti esterni come un posteggio esterno non ne hanno bisogno. Ogni nuovo oggetto ha la sua [pigione teorica](soll-mietzins.md). L'uso viene dal tipo d'oggetto; l'EWID del REA esiste solo per appartamenti, case unifamiliari e studi. Un edificio con oggetti attivi non può essere archiviato. Tramite l'interfaccia, `unit_create_many` crea fino a 500 oggetti alla volta. Se il REA conosce le abitazioni di un edificio, **Creare gli oggetti dal REA** le crea tutte in una volta (vedi [REA](#rea)). Ciò che serve solo a voi lo annoti in **Osservazione**; non compare mai nel contratto né in una lettera.

La pigione teorica, ciò che il contratto nomina oltre all'oggetto, e i numeri che altri danno all'oggetto, li tieni in schede proprie dell'oggetto:

<div class="atrion-karten" markdown>
[**Pigione teorica** Pigione netta e spese accessorie per oggetto, per molti oggetti insieme e come elenco.](soll-mietzins.md)
[**Oggetto per il contratto di locazione** Designazione, locali accessori, uso comune e nota per il contratto.](objekt-mietvertrag.md)
[**Numeri esterni** Numeri della ditta di lettura, per elettricità, gas, acqua e la presa in fibra ottica (OTO).](externe-nummern.md)
[**Finiture e dotazione** Standard di finitura, balcone, lavastoviglie e altro, anche come filtro.](ausstattung.md)
</div>

## Chiavi

La scheda **Chiavi e numeri** dell'oggetto mostra con quale quota l'oggetto sostiene i costi del suo immobile. atrion fornisce due chiavi di ripartizione: **Superficie** e **Quota di valore**. Ogni chiave riprende il suo valore dall'oggetto: la superficie la registri una sola volta in **Posizione e dimensioni**, la **Quota di valore** si trova in alto nella scheda **Chiavi e numeri**. Modifichi la quota di valore lì finché l'immobile è in bozza, poi con **Modificare i dati di base**.

La tabella mostra per ogni chiave da dove viene il suo valore (**Predefinito da**), il **Valore oggi** e, sotto **Sovrascritto**, da quando vale una sovrascrittura. Le righe sovrascritte sono gialle. La barra **Quota dell'immobile** mostra quale parte sostiene oggi l'oggetto, per esempio «12.4 % di 612 m²».

La scheda **Chiavi** dell'immobile mostra tutti gli oggetti insieme: una barra per chiave con un segmento per oggetto, largo quanto la sua quota. Un clic su un segmento apre l'oggetto. Sotto, una tabella riporta il valore e la quota in percentuale di ogni oggetto, negli stessi colori. Se le quote di valore sommano a meno di 1000 ‰, il resto è grigio, per esempio «mancano 50 ‰». Le sovrascritture valide oggi sono comprese e segnate in giallo. La scheda appare appena un oggetto ha un valore.

Se la quota di un oggetto deve scostarsi dal valore predefinito, aggiungi sotto **Sovrascritture** una riga con **Chiave**, **Valore**, **Dal**, **Fino al** e **Motivo**.

- Una nuova sovrascrittura della stessa chiave termina quella in corso il giorno prima. Quando una sovrascrittura termina, vale di nuovo il valore predefinito. Lo storico rimane.
- Un valore non è mai negativo e **Fino al** non precede **Dal**.
- Una sovrascrittura non viene cancellata, riceve una data **Fino al**. Solo un atrion Administrator cancella una registrazione errata.
- Le chiavi di ripartizione si trovano in **Dati di base › Patrimonio immobiliare › Chiavi di ripartizione**. L'elenco è bloccato; altre chiavi, per esempio per TV, riscaldamento o ascensore, seguiranno.
- Tramite l'interfaccia: `unit_read` restituisce con `allocation_keys` ogni chiave con il valore di oggi, il predefinito e se è sovrascritta. Con `key_overrides` su `unit_create`, `unit_create_many` e `unit_update` registri le sovrascritture; le voci con `id` ne modificano una, l'interfaccia non ne cancella nessuna. Le chiavi le leggi con `master_allocation_key_search`.

## Proprietà

Nella scheda **Proprietà** dell'immobile, **Aggiungi parte come proprietaria** registra a chi appartiene: una parte (persona, ditta o comunione), la sua quota come frazione come nel registro fondiario, per esempio 1/3 o 50/1000, da quando e se è il **locatore** nei contratti di locazione. Ogni giorno le quote sommano al massimo all'intero (tre terzi sono esattamente il 100 %; atrion calcola la percentuale, che mostri con l'icona a destra nell'intestazione dell'elenco), c'è al massimo un locatore e la stessa parte compare una sola volta. Meno del 100 % è ammesso; l'immobile mostra allora «Proprietà incompleta (90 %)» e il filtro **Proprietà incompleta** lo trova. Quando l'immobile termina, la proprietà aperta termina lo stesso giorno. Tramite l'interfaccia, `ownership_create` crea anche una nuova parte, come per il mandato.

Per una vendita o una successione scegli **Termina** nella riga: ultimo giorno, motivo ed eventualmente il successore, proprietario dal giorno dopo con la stessa quota e lo stesso ruolo di locatore, se non li modifichi. Con due eredi, aggiungi il secondo in seguito con **Aggiungi parte come proprietaria**. Correggi un inserimento errato con **Correggi** (quota, date, locatore, motivo) e una nota; le regole di ogni giorno restano valide. Se la parte non esiste ancora, nella finestra scegli un contatto in **Oppure scegliere un contatto** o ne crei uno nuovo; atrion ne forma la parte. Ogni parte mostra i suoi immobili nella scheda **Proprietà**. Tramite l'interfaccia: `ownership_end` e `ownership_correct`.

## Proprietà per piani

Se l'immobile appartiene a un mandato di tipo **Proprietà per piani (PPP)**, la comunione dei comproprietari per piani possiede l'immobile e ogni oggetto ha inoltre i propri proprietari. La quota di valore resta sull'oggetto (scheda **Chiavi e numeri**); insieme le quote di valore di un immobile sommano a 1000 ‰.

**Nell'oggetto**, scheda **Proprietà**:

- **Aggiungi proprietario**: parte (persona, azienda o comunione, per esempio una coppia sposata), **Quota** come frazione, da quando, se **Ci abita**, e un'**Osservazione**. Un oggetto può avere più proprietari, per esempio un posteggio per 1/12. In ogni giorno le quote di un oggetto sommano al massimo a 100 %. Invece di una parte puoi scegliere un contatto in **Oppure scegliere un contatto**, anche nuovo. Se all'oggetto manca la **Quota di valore**, la inserisci subito qui.
- **Cambia proprietario** (icona con due frecce nella riga): ultimo giorno, **Motivo della fine** (per esempio vendita o successione) e il **Successore**, che subentra dal giorno seguente, con quota e **Ci abita**. Con più eredi aggiungi gli altri in seguito con **Aggiungi proprietario**. Il proprietario precedente resta in grigio nell'elenco.
- **Correggi** (matita nella riga): quota, date e **Ci abita** di una registrazione errata. In **Perché si corregge?** indichi il motivo per lo storico.

![Proprietari di un oggetto con quote in frazioni](../../../assets/screenshots/eigentum/02-objekt.png)

![Cambiare proprietario](../../../assets/screenshots/eigentum/03-eigentuemer-wechseln.png)

![Correggere la proprietà di un oggetto](../../../assets/screenshots/eigentum/04-korrigieren.png)

I proprietari degli oggetti non vengono mai cancellati, salvo con un immobile cancellato come registrazione errata. Trovi tutti i proprietari in **PPP › Proprietari**, con i filtri **Mandati scelti**, **Valido oggi** e **Ci abita**. **PPP › Immobili** mostra tutti gli immobili in PPP con la somma delle quote di valore e il numero di oggetti senza proprietario; ciò che manca ancora è in giallo.

**Nell'immobile**, scheda **Proprietà**, sotto **Unità PPP**: la vista dell'immobile mostra i piani dall'alto in basso, per ogni oggetto i proprietari e la quota di valore; un oggetto senza proprietario è segnalato. Sotto, una tabella indica proprietario, da quando, indirizzo e utilizzo: **Abitato dal proprietario**, altrimenti lo stato dell'oggetto, per esempio sfitto. Finché ci sono oggetti senza proprietario, li inserisci uno dopo l'altro con **Aggiungi i proprietari oggetto per oggetto**: **Aggiungi e oggetto successivo** apre subito il prossimo. Il pulsante **Quote di valore** in alto mostra la somma delle quote di valore degli oggetti attivi; se non dà 1000 ‰, è giallo e si chiama **⚠ Quote di valore**. Il controllo **Quote di valore** dell'app [Qualità dei dati](../../datenqualitaet/index.md) trova questi immobili ogni settimana.

![Scheda Proprietà di un immobile in proprietà per piani](../../../assets/screenshots/eigentum/01-liegenschaft.png)

**I membri della comunione dei comproprietari per piani** non li gestisci a mano: derivano dai proprietari degli oggetti. Chi possiede un oggetto diventa membro quel giorno; chi non ne possiede più nessuno esce, con il motivo vendita. La parte indica da dove vengono i suoi membri e atrion rifiuta le modifiche manuali.

- Quando l'immobile termina, terminano anche i proprietari dei suoi oggetti. Quando un oggetto viene archiviato, i suoi proprietari terminano nel suo ultimo giorno.
- Una parte che possiede un oggetto non si può archiviare.
- Tramite l'interfaccia: `unit_ownership_search` (con `at` per la data di riferimento), `unit_ownership_read`, `unit_ownership_create`, `unit_ownership_end` (con successore) e `unit_ownership_correct`.

## Finanziamento

Nella scheda **Finanze** dell'immobile, sotto **Finanziamento**, registri le sue ipoteche, solo a titolo informativo: atrion non contabilizza nulla. Ogni ipoteca è una riga con **Mutuante** (una parte, per esempio la banca), **Tipo** (ipoteca a tasso fisso, ipoteca variabile o ipoteca SARON), **Importo**, **Tasso d’interesse (%)**, **Dal** e **Fino al**, oltre a **Osservazione** e, una volta mostrati con l'icona a destra nell'intestazione dell'elenco, **Termine di disdetta (mesi)** e **Pegno immobiliare**. Sotto l'elenco trovi la somma degli importi e **Ipoteche oggi**: la somma delle ipoteche in corso oggi.

- Un'ipoteca rimborsata o sostituita riceve una data **Fino al**. Resta in grigio nell'elenco, così lo storico rimane.
- L'importo deve essere maggiore di 0, il tasso d'interesse è compreso tra -5 e 25 %, il termine di disdetta non è negativo e **Fino al** non precede **Dal**. Senza termine di disdetta il campo resta vuoto.
- Come atrion User registri e modifichi le ipoteche finché l'immobile è in bozza o attivo. Solo un atrion Administrator cancella una registrazione errata. Vedi solo le ipoteche dei mandati che puoi vedere.
- Interessi e ammortamento arriveranno più tardi con la contabilità.
- Tramite l'interfaccia: `property_update` con `mortgages`. Le voci con `id` modificano un'ipoteca, quelle senza `id` vengono aggiunte; l'interfaccia non cancella alcuna ipoteca. I tipi li leggi con `master_mortgage_type_search`.

## Sfitto e occupazione

Dalla creazione alla soppressione ogni oggetto è occupato esattamente una volta ogni giorno. O lo occupa un [contratto di locazione](../mietvertraege/index.md) attivo, o si tratta di uno **sfitto** con un motivo: prima locazione, ristrutturazione, sfitto, non affittabile o uso proprio. Il primo sfitto inizia con l'immobile (in bozza) oppure oggi; il motivo è «sfitto», per una nuova costruzione scegli «prima locazione». Quando attivi un contratto, lo sfitto termina il giorno prima dell'inizio della locazione. Dopo la fine del contratto ricomincia. Lo modifichi quindi solo dove non c'è un contratto in corso.

La scheda **Occupazione** dell'oggetto mostra tutti i periodi, con il motivo di uno sfitto nella colonna **Sfitto**. Mostri **Tipo**, **Previsto fino al**, **Libero dal** e **Durata (giorni)** con l'icona a destra nell'intestazione dell'elenco.

- **Modifica sfitto** sull'oggetto: da una data con un nuovo motivo, eventualmente previsto fino al e libero dal, per esempio «dal 1° aprile ristrutturazione fino al 30 giugno». Lo sfitto in corso termina il giorno prima; la data può essere nel futuro.
- **Correggi** sull'occupazione: motivo, inizio, previsto fino al e libero dal di un inserimento errato, con una nota per la cronologia. L'occupazione precedente segue il nuovo inizio, non si crea nessun vuoto.
- **Archiviare** (atrion Administrator): nella finestra **Archivia oggetto**, con il suo ultimo giorno, ieri o prima, e un motivo; confermi di nuovo con **Archiviare**. L'occupazione termina quel giorno; l'oggetto è poi «terminato» e archiviato. Il motivo figura nell'oggetto sotto **Motivo della fine**. Se l'oggetto è stato unito a un altro o diviso, scegli i nuovi nella finestra sotto **Oggetti successivi**. Questi indicano poi il vecchio sotto **Sostituisce**, anche se è archiviato.

Nessuno imposta lo **stato** di un oggetto a mano: atrion lo deriva ogni notte dall'occupazione (**Sfitto**, **Contratto in preparazione**, **Affittato**, **Disdetto**, **Abitato dal proprietario**, **Uso proprio**, dopo l'archiviazione **Terminato**). Con il motivo uso proprio l'oggetto mostra **Uso proprio**, non sfitto, e non conta come sfitto. Gli oggetti sfitti li trovi in **Patrimonio immobiliare › Oggetti** con il filtro **Sfitto**, quelli in uso proprio con il filtro **Uso proprio**; l'elenco mostra il motivo dello sfitto di ogni oggetto sfitto. L'indicatore **Oggetti sfitti** su immobile e mandato conta solo i motivi che contano nel tasso di sfitto (prima locazione e sfitto). Quando l'immobile termina, le occupazioni dei suoi oggetti terminano lo stesso giorno, e i suoi oggetti sono «terminati» dal giorno seguente, anche prima di essere archiviati. Il filtro **Terminato** li mostra. Non comincia un nuovo periodo di sfitto.

## REA

Riprendi l'EGID degli edifici e l'EWID delle abitazioni dal registro federale degli edifici e delle abitazioni (REA) invece di digitarli.

- **Cerca nel REA** nell'edificio: atrion cerca l'edificio tramite l'indirizzo (o tramite l'EGID, se già inserito) e mostra i risultati, il migliore per primo. Con **Riprendere** in una riga, atrion imposta EGID, anno di costruzione e piani; ciò che il REA non conosce resta com'è.
- **Proporre gli EWID** nell'edificio, appena ha un EGID: atrion confronta le abitazioni del REA con gli oggetti senza EWID, per piano, locali, superficie, numero dell'abitazione e posizione (sinistra, destra, centro). Se un'attribuzione è chiara, atrion riprende subito l'EWID e ti dice quanti oggetti ne hanno ricevuto uno. Gli altri sono elencati con la loro proposta come risultati del controllo **Identificativi REA mancanti** nell'app [Qualità dei dati](../../datenqualitaet/befunde-bearbeiten.md).
- **Creare gli oggetti dal REA** nell'edificio, appena ha un EGID e l'immobile è in bozza o attivo: atrion chiede prima le [pigioni teoriche](soll-mietzins.md) e crea un appartamento per ogni abitazione che il REA conosce per l'edificio e che non è ancora un oggetto, con EWID, piano, locali, superficie e numeri dell'abitazione. Numero e nome li assegna come per ogni nuovo oggetto. Controlla poi tipo di oggetto, nome e denominazione nel contratto, per esempio per un monolocale. Un secondo clic non crea nulla due volte.
- Gli edifici senza EGID li trovi in **Patrimonio immobiliare › Edifici** con il filtro **Senza EGID**, gli oggetti senza EWID in **Patrimonio immobiliare › Oggetti** con il filtro **Senza EWID**. I programmi collegati leggono l'intera lista di controllo con la proposta migliore per voce tramite `gwr_missing` e riprendono o scartano le proposte con `gwr_take` e `quality_finding_ignore`. Un EWID nel frattempo già assegnato nell'edificio non viene ripreso una seconda volta. L'app [Qualità dei dati](../../datenqualitaet/index.md) li cerca regolarmente nel REA e li elenca con una proposta come risultati del controllo **Identificativi REA mancanti**. Lì applichi la proposta migliore con **Applica** o la scarti con **Scartare**. Una proposta scartata resta scartata quando il controllo riparte; torna solo se cerchi l'edificio a mano con **Cerca nel REA**. Altri controlli confrontano edifici, oggetti ed EGRID con il REA.

Se il REA non risponde, atrion non cambia nulla e te lo dice; le risposte restano memorizzate per un giorno.

## I campi in breve

| Scheda | Campo | Significato |
|---|---|---|
| Oggetto, in alto | **Posizione** | Sinistra, centro, destra e così via; entra nel nome |
| Oggetto, in alto | **Superficie (m²)** | La superficie affittabile; la chiave di ripartizione **Superficie** la riprende |
| Oggetto, **Chiavi e numeri** | **EWID** | Identificatore federale dell'abitazione, da 1 a 999, all'interno dell'EGID dell'edificio |
| Oggetto, **Chiavi e numeri** | **Numero fisico** e **Numero amministrativo d'abitazione** | I numeri d'abitazione come li tiene il REA. Secondo la regola dell'Ufficio federale di statistica, un'abitazione unita o divisa riceve un nuovo EWID e un nuovo numero amministrativo |
| Oggetto, **Contratto di locazione** | **Designazione nel contratto** | Se il campo è vuoto vale il nome dell'oggetto |
| Oggetto, **Contratto di locazione** | **Locali accessori** e **Uso comune** | I locali che il conduttore usa da solo, per esempio una cantina, e quelli che condivide, per esempio la lavanderia |
| Oggetto, **Chiavi e numeri** | **Quota di valore (‰)** | Quota della proprietà per piani, in per mille |
| Immobile, **Proprietà** | **Forma di proprietà** | Come nel registro fondiario. atrion la propone in base alle parti che oggi possiedono l'immobile: una parte, proprietà individuale; più parti, comproprietà; una comunione ereditaria o una società semplice, proprietà comune. Se il registro fondiario indica altro, la modifichi |
| Immobile, **Finanze** | **Opzione effettiva (art. 22 LIVA)** | Le pigioni sono imposte con un'opzione effettiva |
| Immobile, **Finanze** | **Opzione per tutto l'immobile (100 %)** | L'opzione vale per tutti gli oggetti, la quota d'imposta precedente è del 100 % |
| **Cronologia**, **Importazione** | **Fonte d'importazione**, **Riferimento d'importazione**, **Chiave d'importazione interna** | Da dove viene un record importato: il vecchio sistema, il numero che vi era visibile e la sua chiave in quel sistema. La sezione è chiusa sotto le modifiche, solo per i record importati |
| **Cronologia**, **Sistema** | ID, creazione e modifica | Chi ha creato il record e chi l'ha modificato per ultimo, e quando |
| **Cronologia** | | Ogni modifica con la persona, il canale, il valore prima e dopo, la più recente per prima. Una modifica appare circa un minuto dopo il salvataggio |

## Stato

Un nuovo immobile è nello stato **Bozza**. Un atrion Administrator lo porta avanti con i pulsanti:

- **Attivare**: il mandato deve essere attivo; se manca qualcosa, atrion mostra tutto in una volta.
- **Richiedi l'attivazione** (atrion User): chiedi l'attivazione. atrion crea un'attività per ogni persona responsabile dei team del mandato e della sua amministrazione che è atrion Administrator, altrimenti per tutti gli atrion Administrator. Finché la richiesta è aperta, non se ne aggiunge una seconda.
- **Termina**: ultimo giorno della gestione e motivo, per esempio vendita o demolizione. Se il giorno deve ancora venire, l'immobile mantiene il suo stato fino ad allora. Funziona anche in bozza, per esempio per un immobile che il sistema precedente non gestiva più. Vedi [Terminare un immobile](#terminare-un-immobile).
- **Annullare la fine**: prima dell'ultimo giorno e dopo, finché l'immobile non è archiviato.
- **Archiviare**: in bozza o dopo la fine; il conto analitico diventa inattivo.
- **Eliminare l'inserimento errato**: solo in bozza e senza registrazioni, con il conto analitico.

Dallo stato **Attivo**, numero, nome, indirizzo, tipo, EGRID e inizio sono di sola lettura nel modulo. Li modifichi con **Modificare i dati di base** indicando il motivo, che compare poi nella cronologia. Anche REST e MCP lo richiedono, nel campo `reason`. Lo stesso vale per gli edifici (EGID, indirizzo) e gli oggetti (numero, edificio, tipo, utilizzo, EWID, quota di valore) salvati di un immobile attivo; ne aggiungi di nuovi in ogni momento. Per il resto un immobile non si elimina mai, si archivia.

L'interfaccia offre le stesse funzioni: REST in `/api/atrion/v1/properties` e gli strumenti MCP `property_search`, `property_read`, `property_create`, `property_update`, `property_activate`, `property_end`, `property_reactivate` e `property_archive` oltre a `building_search`, `building_read`, `building_create`, `building_update`, `building_archive`, per gli oggetti `unit_search`, `unit_read`, `unit_create`, `unit_create_many`, `unit_update` e `unit_archive` (filtro `at` per una data di riferimento) e per l'occupazione `occupancy_search`, `occupancy_read`, `occupancy_split_vacancy` e `occupancy_correct`, per il REA `building_gwr_lookup`, `unit_gwr_suggest`, `gwr_missing`, `gwr_take` e `quality_finding_ignore`.

## Terminare un immobile

Se non gestisci più un immobile, per esempio dopo una vendita, lo termini. I conduttori restano: non disdici i loro contratti, li consegni alla prossima amministrazione. Ti serve il ruolo **atrion Administrator**.

1. Apri l'immobile in **Amministrazione › Patrimonio immobiliare › Immobili** e fai clic su **Termina**.
2. Inserisci l'ultimo giorno in **Fine della gestione** e il **Motivo**.
3. Se dei contratti durano più a lungo, la finestra li elenca in **Contratti che continuano** e indica quante garanzie vanno anch'esse consegnate. Metti la spunta a **Consegnare alla prossima amministrazione**.

    ![Terminare un immobile in un giorno futuro](../../../assets/screenshots/liegenschaft-beenden/01-dialog.png)

4. Fai clic su **Termina**.

Fino all'ultimo giorno compreso gestisci l'immobile come al solito: resta **Attivo** o in **Bozza**, e puoi disdire contratti, inserirne di nuovi e adeguare le pigioni. atrion rifiuta solo ciò che inizia dopo quel giorno. La notte seguente atrion termina l'immobile da sé. Un giorno già passato lo termina subito. Se la data cambia, fai di nuovo clic su **Termina** e inserisci quella nuova.

![Immobile con la fine registrata e il pulsante Annullare la fine](../../../assets/screenshots/liegenschaft-beenden/02-ende-erfasst.png)

**Amministrazione › Patrimonio immobiliare › Immobili** mostra gli immobili che terminano presto con il filtro **Fine registrata**.

![Immobili con il filtro Fine registrata](../../../assets/screenshots/liegenschaft-beenden/03-filter.png)

Ecco cosa succede con la fine:

| Cosa | Cosa succede |
|---|---|
| Contratti in corso | Da te terminano l'ultimo giorno, senza disdetta, e hanno lo stato **Gestione consegnata**. |
| Contratti in bozza o con inizio successivo | atrion li archivia. |
| Garanzie locative | Restano registrate. atrion non ti chiede di liberarle, perché passano alla prossima amministrazione. |
| Oggetti e proprietà | Terminano lo stesso giorno. Non segue alcuno sfitto. |
| Pigioni teoriche valide solo più tardi | atrion le archivia. |

**Amministrazione › Contratti di locazione › Contratti di locazione** mostra tutti i contratti consegnati con il filtro **Gestione consegnata**, anche quelli archiviati.

![Contratto con lo stato Gestione consegnata](../../../assets/screenshots/liegenschaft-beenden/04-uebergeben.png)

**La fine era un errore?** Fai clic su **Annullare la fine** nell'immobile e conferma. È possibile prima dell'ultimo giorno e dopo. Proprietà, occupazione, sfitti previsti, pigioni teoriche e contratti consegnati continuano come prima; ciò che hai corretto nel frattempo resta corretto, e un oggetto archiviato nel frattempo resta archiviato.

**Un conduttore disdice dopo la consegna?** Se l'immobile non è ancora archiviato, servono tre passi: annulla la fine dell'immobile, modifica il contratto, poi termina di nuovo l'immobile consegnando i contratti. Se è archiviato, il contratto cambia solo presso la prossima amministrazione.

**Gestisci di nuovo un immobile archiviato?** Crea un nuovo immobile con un numero proprio. Quello archiviato non torna e mantiene l'EGRID e gli EGID.

**Se atrion rifiuta**

| Messaggio | Cosa fai |
|---|---|
| «Alcuni contratti non terminano entro il …» | Metti la spunta a **Consegnare alla prossima amministrazione**, oppure disdici prima i contratti che devono davvero finire. |
| «Il contratto … è consegnato con la gestione di …» | Un contratto consegnato non si può disdire. Segui i tre passi descritti sopra e nel messaggio. |
| «La gestione di … termina il …: dopo quel giorno non vi inizia più nulla.» | Scegli un inizio precedente o sposta la fine dell'immobile. |
| «Il mandato … termina il …: i suoi immobili terminano al più tardi quel giorno.» | Scegli per l'immobile quel giorno o uno precedente. |
| «L'immobile … termina con il mandato …», quando annulli la fine | Revoca la [disdetta del mandato](../mandate/mandat-kuendigen.md). |
| «Il mandato … non è attivo», quando annulli la fine | Revoca prima la disdetta del mandato. |

Se finisce tutto il mandato, termini i suoi immobili in una volta: [Disdire un mandato](../mandate/mandat-kuendigen.md).
