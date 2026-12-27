---
modul: atrion_kai
version: 20.0.1.0.0
quelle: 7aa9210
description: "Che cosa fa KAI: domande sulla gestione immobiliare, fonti, file delle conoscenze, scelta del modello e uso tramite MCP."
---

# KAI

Qui chiedi all'esperto immobiliare di atrion e vedi su che cosa si basano le sue risposte.

## Scopo

Quanto può essere alta una cauzione? Quale termine vale per la notifica dei difetti? KAI risponde a domande su diritto di locazione, proprietà per piani, amministrazione, costruzione e stima in Svizzera. Risponde solo dal suo **file delle conoscenze**: leggi, sentenze, pubblicazioni delle autorità, manuali e articoli specialistici. Ogni affermazione porta i numeri delle sue fonti. Se KAI non trova nulla, lo dice.

Le fonti recenti e vincolanti contano più di quelle vecchie. Se la legge è cambiata dopo una fonte, KAI lo segnala. KAI non sostituisce una consulenza legale: verifica i punti importanti nella fonte.

## Installazione

Cerca *atrion KAI* sotto **App** e installala. Dipende da `atrion_ai`. Il tuo partner di hosting imposta prima la chiave del file delle conoscenze sul server. Poi KAI ha bisogno di due cose, entrambe sotto **KAI › Configurazione**: il file delle conoscenze e un modello.

## Funzioni

| Funzione | Dove |
|---|---|
| Fare una domanda e continuare | **KAI › Domande** |
| Ritrovare domande per numero o parola, archiviarle e ripristinarle | **KAI › Domande**, a sinistra |
| Vedere la citazione di una fonte, aprire la sua pagina o l'originale | clic su un numero nella risposta |
| Copiare la risposta o segnarla come **Utile** o **Non corretto** | sotto la risposta |
| Cercare in tutte le fonti, con tema, tipo e data | **KAI › Fonti** |
| Vedere cosa è stato chiesto e cosa è rimasto aperto | **KAI › Registro** |
| Scegliere il modello e sostituire il file delle conoscenze | **KAI › Configurazione** |

Ogni domanda ha un titolo breve e un numero, per esempio **#2 Höhe der Mietkaution**.

Di una fonte KAI mostra brevi citazioni, mai il documento intero. Se è pubblicata sul web, un link porta all'originale.

Assistenti IA come Claude possono interrogare KAI tramite [MCP](../../mcp/index.md), con le stesse fonti.

## Impostazioni

| Impostazione sotto **KAI › Configurazione** | Significato |
|---|---|
| **Modello** | Il modello di chat che scrive le risposte. Scegli tra i modelli dei tuoi fornitori di IA che possono ricevere dati personali. |
| **Fare domande** | **Tutte le persone con accesso ad atrion** o **Solo l'amministrazione atrion** |
| **KAI tramite MCP** | Se gli assistenti IA possono interrogare KAI |
| **Sostituisci knowledge.sqlite** | Carica un nuovo file delle conoscenze. Sostituisce quello attuale; se atrion non può leggerlo, resta quello attuale. |

Il file delle conoscenze è cifrato. Senza la chiave sul server non si apre.

## Diritti

Chi lavora in atrion può fare domande, a meno che tu non lo limiti all'amministrazione. In KAI vedi solo le tue domande. Solo **atrion Administrator** vede la configurazione.

L'audit registra tutto ciò che accade con KAI, per migliorarlo continuamente: ogni domanda e risposta con i passaggi trovati, le domande senza risposta, gli errori, le valutazioni, le ricerche e le fonti aperte. **KAI › Registro** mostra queste voci. Vede la voce di menu solo chi può leggere l'audit, e quindi anche le domande di tutti gli altri.

Con una domanda, la domanda e i passaggi trovati vanno al fornitore scelto. Finché non è scelto un modello, non esce nulla. Non scrivere nomi di inquilini in una domanda se non servono.
