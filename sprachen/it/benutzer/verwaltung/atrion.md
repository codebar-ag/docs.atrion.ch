---
modul: atrion
version: 20.0.3.0.0
quelle: f191fce9
description: "L'app atrion: mandati, parti, contatti, amministrazioni e dati di base per l'amministrazione immobiliare su Odoo."
---

# atrion

Il cuore dell'amministrazione immobiliare: i mandati, i contatti e le parti che li detengono e l'organizzazione della tua amministrazione.

## Scopo

Con atrion accompagni i mandati della tua amministrazione dalla bozza all'archivio, con il titolare, l'amministrazione e ogni cambiamento di stato nella cronologia. I contatti sono persone e aziende con indirizzo svizzero, formula di saluto, comunicazione e conti bancari. Le parti riuniscono contatti, ad esempio una coppia sposata o una comunione ereditaria, con il ruolo e la quota di ogni membro.

| App sulla pagina iniziale | Cosa contiene |
|---|---|
| **Amministrazione** | **Panoramica** (l'app si apre su di essa), **Mandati** (amministrazioni e mandati), **Patrimonio immobiliare** (immobili, edifici, oggetti), **Contratti di locazione**, **PPP** (immobili in PPP e proprietari degli oggetti), **Contatti** (contatti e parti) e **Impostazioni** |
| **Autorizzazioni** | Chi vede cosa, i team, i loro membri e i mandati che seguono; solo per atrion Administrator |
| **Dati di base** | Gli elenchi di selezione per contatti, mandati, parti e patrimonio immobiliare, in ordine alfabetico, e sotto **Registri** gli elenchi ufficiali della Svizzera |

## Installazione

Cerca *atrion* sotto **Applicazioni** e installala. atrion porta i suoi ambiti come moduli propri e li installa tutti: base (amministrazioni, team, diritti), impostazioni, dati di base, contatti e parti, mandati, patrimonio immobiliare, contratti di locazione, qualità dei dati e il collegamento alla contabilità. Seguono le altre app della suite: API e MCP, IA, Kai, documenti, moduli di locazione, posta in arrivo e protezione dei dati; di solito il tuo partner di hosting installa tutto in una volta. La verifica preliminare deve prima essere tutta verde: atrion la controlla da sé durante l'installazione e non si installa finché un punto è rosso. È il passaggio 3 dell'installazione e richiede tra l'altro l'[audit](../administration/audit/audit_trail.md), [Azienda o persona](kontakte-und-parteien/partner_company_manual.md), le app svizzere per i [dati personali](kontakte-und-parteien/l10n_ch_person.md), i [dati aziendali](kontakte-und-parteien/l10n_ch_company.md), gli [indirizzi](kontakte-und-parteien/l10n_ch_address.md), [Località e comuni](../stammdaten/l10n_ch_locality.md) e l'[anagrafica bancaria](../stammdaten/l10n_ch_bank_master.md), oltre ai registri svizzeri per le aziende da ZEFIX e gli edifici dal REA.

## Funzioni

| Funzione | Dove |
|---|---|
| [Panoramica](uebersicht.md) | **Amministrazione › Panoramica**, la pagina iniziale dell'app |
| [Trovare mandati](mandate/mandate-finden.md) | **Amministrazione › Mandati › Mandati** |
| [Creare un mandato](mandate/mandat-anlegen.md) | **Amministrazione › Mandati › Mandati › Nuovo** |
| [Attivare un mandato](mandate/mandat-aktivieren.md) | Pulsante **Attivare** nel mandato; per atrion User **Richiedi l'attivazione** |
| [Disdire un mandato](mandate/mandat-kuendigen.md) | Pulsanti **Disdire** e **Revocare la disdetta** nel mandato |
| [Archiviare un mandato](mandate/mandat-archivieren.md) | Pulsanti **Archiviare** e **Riattivare** nel mandato |
| [Gestire i risultati dei controlli](../datenqualitaet/befunde-bearbeiten.md) | App **Qualità dei dati › Risultati**, **Applica** e **Scartare** anche per più risultati selezionati |
| [Impostare i controlli](../datenqualitaet/pruefungen-einstellen.md) | **Qualità dei dati › Configurazione** (atrion Administrator), pulsante **Controlla ora** per i controlli selezionati |
| [Confermare i conti bancari dei mandati](../datenqualitaet/index.md#confermare-i-conti-bancari-dei-mandati) | Mandato o contatto, scheda **Banca**, pulsante **Conferma**, oppure **Qualità dei dati › Risultati**, pulsante **Conferma i conti** |
| [Modificare i dati di base di un mandato attivo](mandate/mandat-anlegen.md#note) | Pulsante **Modificare i dati di base** nel mandato |
| [Creare un contatto](kontakte-und-parteien/kontakt-anlegen.md) | **Amministrazione › Contatti › Contatti › Nuovo** |
| [Consultare un contatto](kontakte-und-parteien/kontakt-ansehen.md) | **Amministrazione › Contatti › Contatti**; dall'app **Contatti** con **Apri in atrion** |
| [Aggiornare un contatto](kontakte-und-parteien/kontakt-pflegen.md) | **Amministrazione › Contatti › Contatti**, campi **E-mail**, **Telefono** e **Sito web**, scheda **Indirizzi e comunicazione** |
| [Persone di contatto di un'azienda](kontakte-und-parteien/ansprechpersonen.md) | Scheda **Persone di contatto** di un'azienda, pulsante **Aggiungi persona di contatto** |
| [Relazioni tra contatti](kontakte-und-parteien/beziehungen.md) | Scheda **Relazioni** di un contatto, pulsanti **Aggiungi relazione**, **Termina** e **Correggi** |
| [Registrare una parte](kontakte-und-parteien/partei-anlegen.md) | **Amministrazione › Contatti › Parti › Nuovo** |
| [Consultare le parti](kontakte-und-parteien/parteien.md) | **Amministrazione › Contatti › Parti** |
| [Amministrazioni](organisation/verwaltungen.md) | **Amministrazione › Mandati › Amministrazioni** |
| [Creare un'amministrazione](organisation/verwaltung-anlegen.md) | **Amministrazione › Mandati › Amministrazioni › Nuovo** |
| [Patrimonio immobiliare: immobili, edifici, oggetti, proprietà, sfitto](bestand/index.md) | **Amministrazione › Patrimonio immobiliare** |
| [Terminare un immobile, consegnare i contratti](bestand/index.md#terminare-un-immobile) | Pulsanti **Termina** e **Annullare la fine** nell'immobile (atrion Administrator) |
| [Contratti di locazione: conduttore, pigione, garanzia, disdetta, specchietto locativo](mietvertraege/index.md) | **Amministrazione › Contratti di locazione** |
| [Pigione teorica](bestand/soll-mietzins.md) | Scheda **Pigione** dell'oggetto, **Amministrazione › Patrimonio immobiliare › Pigioni teoriche** |
| [Oggetto per il contratto di locazione](bestand/objekt-mietvertrag.md) | Scheda **Contratto di locazione** dell'oggetto: designazione, locali accessori, uso comune, nota |
| [Numeri esterni di un oggetto](bestand/externe-nummern.md) | Scheda **Chiavi e numeri** dell'oggetto |
| [Finiture e dotazione di un oggetto](bestand/ausstattung.md) | Sezione **Finiture** dell'oggetto, filtri in **Amministrazione › Patrimonio immobiliare › Oggetti** |
| [Chiavi di ripartizione di un oggetto: superficie, quota di valore, sovrascritture](bestand/index.md#chiavi) | Scheda **Chiavi e numeri** dell'oggetto, scheda **Chiavi** dell'immobile |
| [Ipoteche di un immobile](bestand/index.md#finanziamento) | Scheda **Finanze** dell'immobile, solo a titolo informativo |
| [Proprietà per piani: proprietari degli oggetti, vista dell'immobile, quote di valore](bestand/index.md#proprieta-per-piani) | Scheda **Proprietà** dell'oggetto e dell'immobile, pulsante **Quote di valore** dell'immobile, **Amministrazione › PPP** |
| [EGID ed EWID dal REA](bestand/index.md#rea) | Pulsanti **Cerca nel REA** e **Proporre gli EWID** nell'edificio, filtri **Senza EGID** e **Senza EWID** nel **Patrimonio immobiliare** |
| [Come si struttura tutto](organisation/index.md) | Società di amministrazione, amministrazione, mandato, immobile, edificio, oggetto |
| [Impostazioni](atrion_settings.md) | **Amministrazione › Impostazioni** (atrion Administrator) |
| [Chi vede cosa](../administration/berechtigungen/wer-sieht-was.md) | **Autorizzazioni › Chi vede cosa**, la pagina iniziale dell'app |
| [Creare un team](../administration/berechtigungen/team-anlegen.md) | **Autorizzazioni › Team › Nuovo** |
| [Chi lavora per un'amministrazione](../administration/berechtigungen/personen-einer-verwaltung.md) | **Amministrazione › Mandati › Amministrazioni**, scheda **Team** |
| [Team di una persona](../administration/berechtigungen/verwaltungen-einer-person.md) | **Autorizzazioni › Utenti** |
| [Dati di base in sintesi](../stammdaten/stammdaten-uebersicht.md) | **Dati di base**, tutti gli elenchi (atrion Administrator) |
| [Consultare i dati di base](../stammdaten/stammdaten-ansehen.md) | **Dati di base › Contatti, Mandati, Parti, Patrimonio immobiliare** (atrion Administrator) |
| [Aggiornare i dati di base](../stammdaten/stammdaten-pflegen.md) | **Dati di base ›** elenco **› Nuovo** |
| [Numeri postali, comuni, distretti e vie](../stammdaten/l10n_ch_locality.md) | **Dati di base › Registri**, sola lettura |
| [Anagrafica bancaria](../stammdaten/l10n_ch_bank_master.md) | **Dati di base › Registri › Anagrafica bancaria**, sola lettura |
| [Consultare la cronologia](../im-alltag/datensaetze-bearbeiten/verlauf-ansehen.md) | Scheda **Cronologia** in ogni record di atrion |

In alto in ogni modulo, dei pulsanti portano a ciò che ne fa parte, ad esempio nel mandato all'amministrazione, alla proprietà, agli immobili, edifici, oggetti e oggetti sfitti, in una parte ai suoi contatti, immobili e mandati e in un contatto alle sue parti e ai suoi immobili. Ogni pulsante mostra il numero; se c'è un solo record, lo apre direttamente. Se non c'è posto per tutti, gli altri si trovano in **Altro**.

Ogni record di atrion ha la scheda **Cronologia** con le sue modifiche ed eventi dall'[audit](../administration/audit/audit_trail.md): quando, chi, tramite quale canale, prima e dopo. Le modifiche vi compaiono circa un minuto dopo il salvataggio.

Parti, mandati, immobili, edifici e oggetti non vengono mai eliminati, solo archiviati; solo una registrazione errata si può eliminare, con il ruolo **atrion Administrator**, nell'interfaccia web e tramite l'interfaccia (`delete_mistake`). Archivi anche un contatto che non ti serve più. **Elimina** lo rimuove definitivamente; funziona solo finché nulla vi fa riferimento, per esempio nessuna appartenenza e nessuna relazione. Se qualcosa impedisce l'archiviazione, atrion indica tutti i motivi in una volta in un elenco numerato, anche con il pulsante **Archivia** sotto **Azioni** in un elenco e tramite l'interfaccia.

Tutto ciò che fai nell'interfaccia, i programmi collegati e gli assistenti di IA possono farlo allo stesso modo tramite l'[API atrion](../../api/atrion_api.md), con le stesse regole e gli stessi diritti.

## Impostazioni

Le impostazioni di lavoro, per esempio la numerazione, si trovano in **Amministrazione › Impostazioni**, vedi [Impostazioni](atrion_settings.md). L'azienda che amministra è l'azienda principale del database. Per quanto tempo si conserva un mandato è indicato nel mandato (10 anni per impostazione predefinita).

La **Vista mappa** dei contatti è disattivata. Una persona con diritti di amministrazione in Odoo la attiva in **Impostazioni**, nella sezione dei contatti, per tutti insieme. Il browser invia allora gli indirizzi dei contatti mostrati, quindi anche quelli dei conduttori, a OpenStreetMap (nominatim.openstreetmap.org), con un token Mapbox a Mapbox (api.mapbox.com). Chiarisci prima se è consentito.

## Diritti

| Ruolo | Può |
|---|---|
| **atrion User** | Consultare, creare e modificare mandati, parti, contatti e il patrimonio immobiliare, archiviare contatti e parti, correggere registrazioni errate con una nota, richiedere l'attivazione di un mandato o di un immobile, assegnare team a un mandato, consultare i **Registri** in **Dati di base**, [esportare](../im-alltag/daten-austauschen/exportieren.md) elenchi; vede i mandati dei propri team (vedi [Autorizzazioni](../administration/berechtigungen/index.md)) e quelli che ha aperto finché sono in bozza |
| **atrion Administrator** | Inoltre attivare, disdire, archiviare e riattivare mandati, terminare immobili, rimuovere ciò che è stato registrato per errore con **Eliminare l'inserimento errato**, per esempio mandati in bozza, parti, contratti di locazione, ipoteche e sovrascritture di chiavi, aggiornare amministrazioni, team, [impostazioni](atrion_settings.md) e dati di base, registrare a mano l'[indice dei prezzi al consumo e il tasso di riferimento](../stammdaten/l10n_ch_rent_index.md), [confermare i conti bancari dei mandati](../datenqualitaet/index.md#confermare-i-conti-bancari-dei-mandati), [inserire i prezzi dell'IA e chiuderne i mesi](../administration/ki/ki-kosten.md), impostare e avviare i controlli dei dati e usare le app **Autorizzazioni**, **API** e **MCP**, con le loro chiamate nel log dell'audit; vede tutti i mandati |

Quali mandati una persona vede dipende solo da questi diritti, non dal selettore delle società in alto a destra. Un mandato scelto lì imposta solo il filtro **Mandati scelti** negli elenchi **Contatti**, **Parti**, **Mandati**, **Immobili**, **Edifici**, **Oggetti**, **Proprietari degli oggetti** e **Risultati**. Lo togli nella ricerca per vedere tutto dei tuoi mandati; se in alto a destra è scelta solo la società di amministrazione, o se tutte le voci sono spuntate, gli elenchi si aprono senza filtro e mostrano tutto. Contatti e parti restano una rubrica comune: un nuovo contatto senza mandato compare appena togli il filtro. Il filtro **Senza mandato** mostra i contatti che non appartengono a nessun mandato.

Imposti il ruolo sotto [Impostare i diritti di accesso](../administration/zugriffsrechte-setzen.md), nella sezione **atrion**. Con atrion l'account dell'amministrazione riceve anche **Audit: Amministrazione**, così vede tutto l'audit con la sua configurazione. I dati personali come data di nascita o nazionalità sono visibili solo alle persone con il diritto corrispondente.
