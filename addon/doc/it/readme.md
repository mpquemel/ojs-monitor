# OJS Monitor Reader — Manuale utente

**Versione 1.0.0** · Autore: **Melhym Quemel** — [mpquemel@gmail.com](mailto:mpquemel@gmail.com) · [Pagina del progetto](https://github.com/mpquemel/ojs-monitor)

## 1. Descrizione

**OJS Monitor Reader** (`ojs_monitor`) è un componente aggiuntivo per NVDA che consente la lettura, il monitoraggio e la ricerca accessibili e incentrati sulla tastiera di riviste scientifiche basate sulla piattaforma **Open Journal Systems (OJS)**.

Con un'unica scorciatoia puoi:

- Aprire un **Pannello OJS** strutturato e ottimizzato per screen reader per qualsiasi rivista configurata.
- Monitorare le tue **proposte di manoscritti private** (tramite chiave API di OJS 3.x), raggruppate per fase del flusso editoriale, complete di stato editoriale, date, DOI, pagine, parole chiave, argomenti, licenza, link ai PDF/galley e abstract espandibili.
- Sfogliare i **fascicoli pubblicati delle riviste** e leggere gli articoli recenti tramite le API REST di OJS o i feed RSS/Atom.
- Eseguire una **ricerca globale in parallelo** tra le riviste monitorate o tutte le riviste registrate, con filtri opzionali per anno e per campo.
- Convalidare gli URL delle riviste e le chiavi API direttamente dalle Impostazioni di NVDA, nonché importare o esportare l'elenco delle riviste in formato JSON senza esporre per impostazione predefinita le chiavi API.

## 2. Requisiti

- **NVDA 2026.1 o successivo** (Python 3.13, 64-bit).
- **Windows 10 o successivo**.
- **Connessione Internet attiva** per raggiungere le riviste OJS configurate.
- Una **chiave API OJS 3.x** (opzionale — necessaria solo per visualizzare le proposte private).

## 3. Installazione

1. Scarica il pacchetto `ojs_monitor-1.0.0.nvda-addon`.
2. Apri direttamente il file oppure vai su **Menu NVDA → Strumenti → Store dei componenti aggiuntivi → Installa da sorgente esterna** e seleziona il file scaricato.
3. Conferma la richiesta di installazione e riavvia NVDA quando richiesto.

## 4. Comandi e scorciatoie da tastiera

| Scorciatoia | Categoria | Azione |
|---|---|---|
| **NVDA+Shift+O** | OJS Monitor | Apre la finestra di selezione delle riviste e di accesso alla ricerca globale di OJS Monitor. |

Puoi personalizzare questo gesto in qualsiasi momento in **Menu NVDA → Preferenze → Gesti di immissione → OJS Monitor**.

## 5. Configurazione passo passo

1. Apri le Impostazioni di NVDA premendo **NVDA+N**, poi **P**, poi **I** (oppure **NVDA+Control+G**).
2. Nell'elenco delle categorie, seleziona **OJS Monitor - Gestore**.
3. In **Impostazioni globali**, configura le preferenze di monitoraggio automatico e l'intervallo di controllo (in minuti, da 1 a 1440).
4. In **Riviste registrate**, fai clic su **Aggiungi** (o premi **Alt+A**) per registrare la tua prima rivista.
5. Compila i campi della finestra di dialogo:
   - **Nome della rivista**: Un nome descrittivo per la rivista, ad esempio: `Brazilian Journal of Information Science`.
   - **URL**: L'indirizzo di base della rivista OJS, che inizi con `http://` o `https://`, ad esempio: `https://revistas.example.edu/index.php/bjis`.
   - **Chiave API (opzionale)**: Incolla la tua chiave API OJS personale se desideri monitorare le tue proposte. Lascia vuoto per la sola lettura pubblica.
   - **Monitora gli aggiornamenti**: Mantieni selezionata l'opzione per includere questa rivista quando cerchi in "Solo riviste monitorate".
6. Fai clic su **Testa connessione / Convalida chiave API** per verificare subito che la rivista sia raggiungibile e che la chiave API sia accettata.
7. Premi **OK** per aggiungere la rivista, quindi premi **OK** nelle Impostazioni di NVDA per salvare.

Puoi selezionare qualsiasi rivista registrata nell'elenco e usare in qualsiasi momento **Modifica**, **Rimuovi** (chiede conferma mostrando il nome della rivista) o **Testa selezionata**.

## 6. Come ottenere una chiave API OJS

Una chiave API è **opzionale** per leggere i fascicoli pubblici e gli ultimi articoli, ed è **necessaria** per visualizzare la sezione **Le mie proposte** nel Pannello privato.

Per generare una chiave API in una rivista OJS 3.x:

1. Accedi al sito web della rivista dal browser con il tuo account di autore, revisore o editor.
2. Apri il tuo profilo utente (di solito nel menu in alto a destra → **Modifica profilo**).
3. Vai alla scheda **Chiave API**.
4. Seleziona l'opzione per abilitare l'accesso alle API e fai clic su **Genera nuova chiave API** (oppure copia il segreto esistente).
5. Salva il profilo sul sito web della rivista.
6. Incolla la chiave nel campo **Chiave API (opzionale)** in **Impostazioni di NVDA → OJS Monitor - Gestore**.
7. Fai clic su **Testa connessione / Convalida chiave API** per confermare che il server restituisca una risposta valida (nessun errore HTTP 401 o 403).

## 7. Uso del Pannello OJS

Premi **NVDA+Shift+O** per aprire la finestra **OJS Monitor - Lettore**, scegli una rivista e premi **Invio** (o fai clic su **Leggi / Sfoglia**).

### 7.1 Lettura di una rivista con chiave API (Pannello privato)

Quando la rivista selezionata dispone di una chiave API configurata, OJS Monitor apre direttamente il **Pannello privato** in una finestra HTML navigabile e accessibile di NVDA intitolata `<Nome della rivista> — Pannello OJS`.

Il pannello è organizzato con una rigorosa gerarchia di intestazioni (`h1` per la rivista, `h2` per ciascuna sezione, `h3` per ogni elemento) e senza emoji decorative:

- **Intestazione**: Nome della rivista, URL cliccabile, indicatore di modalità (`Pannello privato`), data e ora di consultazione formattate nella lingua di NVDA e descrizione della rivista quando disponibile.
- **Sezione 1 — Le mie proposte** (mostrata per prima):
  - Mostra il riepilogo del conteggio per fase (ad esempio: `3 proposte: 1 in Revisione esterna, 2 in Produzione`).
  - Elenca le proposte raggruppate per fase del flusso di lavoro. Ogni voce include l'`#id` della proposta e il link al flusso di lavoro, autori, fase del flusso ed etichetta di stato, data di invio, data dell'ultima attività, abstract espandibile (`Leggi l'abstract completo`) e — quando forniti da OJS 3.x — data di pubblicazione, DOI, pagine, lingua, parole chiave, argomenti, URL di pubblicazione, link alla licenza e link diretti ai galley/PDF.
- **Sezione 2 — Ultimi articoli della rivista** (mostrata dopo le proposte):
  - Mostra il numero di articoli e ogni pubblicazione recente con titolo cliccabile, autori, data di pubblicazione, sommario e abstract completo espandibile.

### 7.2 Lettura di una rivista senza chiave API (Browser fascicoli e fallback su feed)

1. Il componente aggiuntivo interroga i fascicoli pubblicati della rivista tramite l'API REST di OJS.
2. Se sono elencati dei fascicoli, si apre la finestra **Seleziona il fascicolo da leggere**. Scegli un fascicolo e premi **Invio** per caricarne gli articoli nel pannello.
3. Se la rivista limita l'API dell'archivio dei fascicoli (restituendo un elenco vuoto senza errori di rete), NVDA annuncia *"Archivi con accesso limitato. Caricamento degli ultimi articoli..."* e carica automaticamente gli ultimi articoli dal feed RSS/Atom della rivista.
4. Se si verifica un vero errore di rete o del server (timeout, errore DNS, HTTP 500), NVDA annuncia l'errore esatto invece di indicare che gli archivi sono limitati.

### 7.3 Navigazione nel pannello con la modalità navigazione di NVDA

All'interno della finestra del pannello, usa i tasti standard della modalità navigazione di NVDA:

- **H** / **Shift+H**: Spostati tra le intestazioni.
- **2**: Salta tra le sezioni principali (*Le mie proposte*, *Ultimi articoli della rivista*).
- **3**: Salta da una proposta o articolo al successivo.
- **K**: Salta ai link (pagine degli articoli, pagine del flusso di lavoro, galley PDF, licenze).
- **Invio** o **Spazio** su **Leggi l'abstract completo**: Espandi o comprimi l'abstract.
- **Escape**: Chiudi la finestra del pannello.

## 8. Ricerca globale e filtri

La ricerca globale consente di interrogare più riviste in parallelo utilizzando una singola richiesta di rete leggera per ciascuna rivista.

### Esempio passo passo

1. Premi **NVDA+Shift+O**.
2. Fai clic su **Ricerca globale...** (o premi **Alt+R**).
3. In **Motore di ricerca OJS**:
   - **Termine da cercare**: Digita una parola chiave o una frase, ad esempio `accessibility`.
   - **Filtro anno (opzionale, es. 2026)**: Lascia vuoto per tutti gli anni, oppure inserisci un anno a quattro cifre come `2026`.
   - **Ambito di ricerca**: Scegli **Solo riviste monitorate** oppure **Tutte le riviste registrate**.
   - **Cerca nei campi**: Seleziona o deseleziona **Titolo**, **Autori**, **Sommario** e **Abstract** (tutti e quattro sono selezionati per impostazione predefinita).
4. Premi **Invio**. NVDA annuncia l'avvio della ricerca e rimane silenzioso fino al completamento, quindi annuncia il totale delle corrispondenze e gli eventuali errori delle riviste.
5. I risultati si aprono in una finestra HTML accessibile:
   - L'intestazione mostra il termine cercato, i filtri attivi, il totale delle corrispondenze e l'ora di consultazione.
   - Ogni rivista riceve una sezione `h2` che riporta il suo stato esatto: `N trovati`, `0 trovati` oppure `errore di rete: <motivo>` — le riviste con errori non vengono mai nascoste silenziosamente.
   - Gli articoli corrispondenti sono ordinati cronologicamente (dal più recente) con link `h3`, autori, date, sommari e abstract espandibili.

## 9. Importazione ed esportazione degli elenchi di riviste

In **Impostazioni di NVDA → OJS Monitor - Gestore**:

- **Esporta elenco...**: Salva le riviste registrate in un file `.json` e segnala quante riviste sono state esportate.
  - **Impostazione predefinita di sicurezza**: Le chiavi API sono **escluse** per impostazione predefinita dai file esportati, così da poter condividere in sicurezza l'elenco delle riviste. Seleziona **Includi le chiavi API durante l'esportazione** solo quando crei un backup personale cifrato o privato.
- **Importa elenco...**: Carica le riviste da un file `.json`, convalida gli URL, ignora i duplicati e segnala quante nuove riviste sono state importate.

Esempio di struttura JSON:

```json
[
    {
        "name": "Brazilian Journal of Information Science",
        "url": "https://revistas.example.edu/index.php/bjis",
        "enabled": true
    }
]
```

## 10. Privacy e utilizzo della rete

- Il componente aggiuntivo si connette esclusivamente agli URL delle riviste OJS configurati esplicitamente dall'utente.
- Quando è configurata una chiave API per una rivista, questa viene inviata esclusivamente al server di tale rivista tramite l'intestazione HTTP `Authorization: Bearer <key>`.
- Non viene effettuata alcuna telemetria, analisi o tracciamento da parte di terzi.
- Le impostazioni locali vengono salvate nella directory di configurazione utente di NVDA (`ojs_monitor_storage.json`). Nella modalità sicura di NVDA o quando la scrittura su disco non è consentita (`shouldWriteToDisk()` restituisce `False`), il componente aggiuntivo evita di scrivere su disco.

## 11. Limitazioni

- Il **Pannello privato** e il **Browser fascicoli** si basano sull'API REST di OJS 3.x (`/api/v1/submissions` e `/api/v1/issues`). Le installazioni più datate di OJS 2.x o le riviste con API REST disabilitate ricorrono ai feed RSS/Atom per gli articoli pubblici.
- La **Ricerca globale** esegue una singola richiesta leggera per rivista (feed RSS2 per le riviste pubbliche oppure `/api/v1/submissions` quando è impostata una chiave API), pertanto la copertura della ricerca dipende dagli elementi esposti dal feed o dall'API di ciascuna rivista.
- Le **notifiche automatiche di aggiornamento in background** sono riservate nelle impostazioni globali per una versione futura e non inviano ancora avvisi pop-up in background.

## 12. Risoluzione dei problemi

- **Autenticazione non riuscita (HTTP 401)**: La chiave API non è valida o è scaduta. Genera una nuova chiave API nel tuo profilo OJS e aggiornala nelle Impostazioni di NVDA.
- **Accesso negato (HTTP 403)**: Il tuo account OJS o la tua chiave API non dispongono dell'autorizzazione per accedere all'endpoint richiesto.
- **URL non valido. Usa http:// o https://**: Assicurati che l'indirizzo della rivista inizi con `https://` (o `http://`) e includa un nome di dominio valido.
- **Feed RSS non trovato**: Alcune riviste disabilitano il plugin WebFeedGatewayPlugin. Prova a far puntare l'URL della rivista direttamente all'indirizzo del feed RSS o Atom se ti serve solo la lettura pubblica, oppure configura una chiave API se possiedi un account.
- **Errore di connessione / Timeout**: Controlla la connessione Internet o verifica dal browser che il server della rivista sia attualmente online.

## 13. Licenza e autore

- **Versione**: 1.0.0
- **Autore**: Melhym Quemel ([mpquemel@gmail.com](mailto:mpquemel@gmail.com))
- **Repository**: [https://github.com/mpquemel/ojs-monitor](https://github.com/mpquemel/ojs-monitor)
- **Licenza**: GNU General Public License v2.0 (GPL-2.0)
