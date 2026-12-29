---
modul: atrion_settings
version: 20.0.1.0.0
quelle: 4373e9af
description: "Le impostazioni di atrion: un elenco con valore predefinito, valore per tutta l'istanza e, dove previsto, un valore proprio per mandato."
---

# Impostazioni

Le impostazioni di lavoro di atrion si trovano in un solo elenco, per esempio la numerazione e il link all'informativa sulla protezione dei dati.

## Scopo

Ogni impostazione ha un nome, una descrizione e un valore. Il valore vale per tutta l'istanza. Per alcune impostazioni un mandato può avere un valore proprio. Vale sempre il primo che esiste:

1. il valore proprio del mandato,
2. il valore dell'istanza,
3. il valore predefinito.

Le impostazioni tecniche di Odoo e i dati di accesso non si trovano qui.

## Installazione

Le impostazioni arrivano con [atrion](atrion.md), non le installi separatamente. Ogni app porta le proprie impostazioni; quando installi un'app, compaiono nell'elenco. Il partner di hosting può fornire i primi valori durante la configurazione (`ATRION_SETTINGS`). Questo non cambia né i numeri della numerazione né i valori già impostati.

## Funzioni

| Funzione | Dove |
|---|---|
| Vedere e cercare le impostazioni, anche per descrizione o chiave | **Amministrazione › Impostazioni** |
| Mostrare solo le impostazioni con un valore proprio | filtro **Valore impostato** |
| Mostrare solo le impostazioni che un mandato può stabilire da sé | filtro **Valore proprio per mandato** |
| Modificare un valore | aprire l'impostazione, campo **Valore** |
| Tornare al valore predefinito | svuotare il campo **Valore** e salvare, oppure pulsante **Ripristina il valore predefinito** |
| Dare a un mandato un valore proprio | pulsante **Valore per un mandato**, scegliere mandato e valore, **Applica** |
| Vedere e togliere i valori propri dei mandati | scheda **Mandati**, pulsante **Rimuovi** |

![Elenco delle impostazioni](../../assets/screenshots/atrion_settings/01-liste.png)

![Un'impostazione con valori propri di mandati](../../assets/screenshots/atrion_settings/02-einstellung.png)

![Finestra Valore per un mandato](../../assets/screenshots/atrion_settings/03-wert-fuer-ein-mandat.png)

Puoi scrivere i numeri come sei abituato, per esempio 1'500 o 2,5. Se un valore non corrisponde al tipo dell'impostazione o supera i suoi limiti, atrion dice che cosa non va e non salva.

Se togli il valore proprio di un mandato, lì vale di nuovo il valore dell'istanza.

I programmi collegati e gli assistenti IA fanno lo stesso tramite REST e MCP: `setting_search`, `setting_read`, `setting_update` e `setting_reset`. Con `mandate`, `setting_update` e `setting_reset` riguardano il valore proprio di quel mandato. Tutti i campi si trovano nel [riferimento API](../../api/referenz/einstellungen/index.md) e negli [strumenti MCP](../../mcp/werkzeuge/einstellungen.md).

## Impostazioni

| Categoria | Impostazione | Significato | Valore predefinito | Valore proprio per mandato |
|---|---|---|---|---|
| Numerazione | **Prossimo numero di amministrazione** | Numero della prossima nuova amministrazione se non ne indichi uno | nessuno, inizia da 1 | no |
| Numerazione | **Prossimo numero di mandato** | Numero del prossimo nuovo mandato se non ne indichi uno | nessuno, inizia da 1001 | no |
| Numerazione | **Prossimo numero di immobile** | Numero del prossimo nuovo immobile | nessuno, inizia da 1 | no |
| Protezione dei dati | **Informativa sulla protezione dei dati** | Link indicato nell'[informazione su una persona](../administration/datenschutz/auskunft-erteilen.md). Il link proprio di un mandato compare accanto al suo titolare. | nessuno | sì |
| Protezione dei dati | **Anonimizzazione** | Se un [contatto può essere anonimizzato](../administration/datenschutz/kontakt-anonymisieren.md). Non si può annullare. | No | no |
| Documenti | **Riconoscere scansioni e foto** | Se atrion riconosce anche il testo di scansioni e foto archiviate, così la ricerca le trova. La [posta in arrivo](eingang/atrion_inbox.md) lo riconosce sempre. | No | no |
| Documenti | **Dimensione massima di un file in MB** | atrion rifiuta i file più grandi, che vengano da persone o da programmi. Vale anche per i file che alleghi a un messaggio o a un record nel chatter. | 50 | no |
| IA | **Ricarico sui costi IA in percento** | Ricarico che atrion propone per un nuovo [prezzo](../administration/ki/ki-kosten.md), da 0 a 1000 | 0 | no |
| IA | **Giorni di conservazione di domanda e risposta** | Per quanto tempo il consumo di token conserva domanda e risposta quando un programma lo chiede; poi restano solo i numeri | 30 | no |
| IA | **Consumo di token: solo numeri** | Se atrion non conserva mai domanda e risposta, anche quando un programma lo chiede | No | no |

I numeri avanzano da soli e atrion salta quelli già assegnati. Poiché non hanno un valore predefinito, non puoi svuotare il campo: atrion chiede allora il prossimo numero.

## Diritti

Solo **atrion Administrator** vede la voce di menu e modifica le impostazioni; i diritti di amministrazione in Odoo da soli non bastano. Lo stesso vale per REST e MCP. Ogni modifica è nell'[audit](../administration/audit/audit_trail.md), con il mandato quando riguarda il suo valore proprio.
