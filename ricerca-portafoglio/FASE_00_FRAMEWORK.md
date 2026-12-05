# Fase 0 — Framework di ricerca

Progetto: ricerca e allocazione del capitale TFR (250.000 €).
Data: 2026-12-05. Stato: **Fase 0 completata, in attesa di "PROCEDI"**.

Questo progetto è **separato** dal laboratorio di arbitraggio (`quant-lab/`) e dal
lavoro sull'oro (`mt5/`). Non ne riusa risultati né conclusioni. Riusa solo alcuni
metodi già collaudati: bootstrap a blocchi, criteri dichiarati prima dei test,
registri in git.

Legenda usata in tutto il progetto, per ogni numero:
- **[O] osservato**: dato misurato da una fonte;
- **[S] stima**: calcolato da noi a partire da dati osservati;
- **[I] ipotesi**: assunzione dichiarata, da verificare;
- **[P] previsione**: affermazione sul futuro;
- **[M] risultato di modello**: output di un modello, valido solo entro le sue ipotesi.

---

## 1. Struttura operativa del progetto

Il lavoro è organizzato in cinque blocchi. Ognuno produce dei file che il
blocco successivo usa.

| Blocco | Fasi | Domanda a cui risponde | Prodotto |
|---|---|---|---|
| A. Vincoli | 0, 1 | Cosa deve fare questo capitale, e quanto può perdere? | scheda vincoli e misure di rischio |
| B. Universo | 2, 3 | Cosa si può comprare davvero in Italia, e cosa c'è dentro? | elenco strumenti con ISIN, matrice delle esposizioni effettive |
| C. Ricerca fondamentale | 4, 5, 6 | Dove sono le opportunità, a che prezzo, e cosa può andare storto? | schede settore, schede società, mappa dei rischi macro |
| D. Ricerca quantitativa | 7, 8, 9, 10 | Come si sono comportati gli strumenti, e quali regole migliorano davvero il rapporto rendimento/rischio? | database storico, bande calibrate, portafogli alternativi, confronto delle regole di gestione |
| E. Implementazione | 11, 12, 13 | Quanto costa in tasse e commissioni, cosa si compra, e come si controlla nel tempo? | allocazioni finali, piano operativo, cruscotto di monitoraggio |

**Principio guida.** Prima i vincoli, poi le opportunità. Se la Fase 1 conferma
che il drawdown deve restare intorno al 5–10%, la parte azionaria tematica
(Fasi 4–5) avrà un peso piccolo. In quel caso va studiata in proporzione, non
come centro del progetto.

---

## 2. Ordine delle fasi e dipendenze

```
0 Framework
└─ 1 Vincoli e misure di rischio
   └─ 2 Universo investibile (ISIN, disponibilità)
      ├─ 3 Look-through ─────────────────────────┐
      ├─ 4 Trasformazioni strutturali            │
      │  └─ 5 Fondamentali e valutazioni         │
      ├─ 6 Macro e crisi storiche ───────────┐   │
      └─ 7 Database e analisi quantitativa   │   │
         ├─ 8 Bande statistiche              │   │
         └─ 9 Costruzione allocazioni ◄──────┴───┘
            └─ 10 Gestione dinamica e ribilanciamento ◄── 8, 11
               └─ 12 Portafogli finali ◄── 3, 5, 11
                  └─ 13 Validazione e piano operativo
11 Fiscalità: serve a 10 e 12
```

Dipendenze principali:
- La Fase 3 richiede gli strumenti candidati della Fase 2.
- La Fase 7 richiede i prezzi storici. È il collo di bottiglia dei dati: vedi §3.
- Le Fasi 8 e 9 richiedono il database della Fase 7.
- La Fase 10 richiede le bande (8), le allocazioni (9) e **le regole fiscali (11)**.
  In Italia vendere un ETF in guadagno fa pagare subito le tasse. Le perdite sugli
  ETF, inoltre, non si compensano con i guadagni sugli stessi ETF. Ogni
  ribilanciamento ha quindi un costo fiscale che cambia il confronto tra le
  strategie.
- La Fase 6 serve alla 9 e alla 13: gli scenari di crisi diventano gli stress test.

**Proposta da decidere (§8, decisione D1).** Anticipare una parte della Fase 11,
le sole regole fiscali di base, prima della Fase 10. Altrimenti la Fase 10
confronterebbe strategie al lordo delle tasse e andrebbe rifatta. Non la
anticipo senza la tua autorizzazione.

---

## 3. Strumenti e fonti

### Strumenti di calcolo

- Python con pandas, numpy, scipy e statsmodels per statistica, regressioni, ARIMA,
  regressione quantile e test.
- `arch` per i modelli GARCH; scikit-learn per la covarianza Ledoit-Wolf.
- Ottimizzazione con cvxpy o scipy.
- Machine learning solo se batte un modello semplice fuori campione (Fase 8).
- Bootstrap a blocchi e Monte Carlo scritti da noi, con test a risposta nota,
  come già fatto nel laboratorio.
- Ogni numero è prodotto da uno script che si può rieseguire. Nessun numero è
  scritto a mano.

### Fonti

Il registro completo è in [registri/FONTI_DATI.csv](registri/FONTI_DATI.csv).
Ogni fonte è stata **provata oggi da qui**, non presunta.

| Tipo di dato | Fonte primaria | Raggiungibile da qui? |
|---|---|---|
| Macro area euro e Italia (tassi, curva, inflazione) | BCE, Eurostat, Banca d'Italia | **sì** (BCE: rendimento 10 anni area euro AAA 3,31% al 2026-12-03 [O]) |
| Macro USA | FRED, Federal Reserve | **sì** |
| Macro globale | FMI, Banca Mondiale | **sì** (BIS: endpoint da correggere) |
| Storia lunga di azioni e fattori | Kenneth French (dal 1926) | **sì**, ma in dollari e senza costi |
| Bilanci società USA | SEC EDGAR | **sì**, identificandosi come agente di ricerca |
| Partecipazioni degli ETF | file degli emittenti (iShares, Amundi, Xtrackers) | **da verificare**: il link automatico iShares oggi non restituisce il file |
| Elenco ETF UCITS e ISIN | justETF, Borsa Italiana, siti emittenti | **sì** (pagine) |
| Indici | MSCI (sì), S&P DJI (bloccato) | in parte |
| Fisco | Agenzia delle Entrate, MEF | **sì** |
| Energia | EIA (sì), IEA (bloccato) | in parte |
| **Prezzi storici giornalieri degli ETF UCITS** | Yahoo (429), Stooq (anti-bot), Investing (403) | **NO** |

### Il limite più importante

**Non ho una fonte gratuita, raggiungibile da qui, dei prezzi storici degli ETF
quotati in Italia.** Senza, le Fasi 7–10 non si fanno sugli strumenti veri. Le
protezioni dei siti non vanno aggirate.

Strade possibili (decisione D2, §8):

| Strada | Costo | Pro | Contro |
|---|---|---|---|
| a. Usare gli **indici** come sostituti (French, FRED, BCE, factsheet MSCI) | 0 € | storia lunga, anche 30–90 anni | non sono gli ETF: mancano costi, cambio e errore di replica. Va dichiarato ogni volta |
| b. Tu esporti i prezzi dalla piattaforma della banca o del broker, o da justETF, e me li mandi | 0 € | sono gli strumenti veri | lavoro manuale; storie brevi per ETF recenti |
| c. Chiave **Tiingo** gratuita, inserita nelle impostazioni dell'ambiente | 0 € | automatico | copertura degli ETF italiani da verificare |
| d. **EODHD** (~20 €/mese) | a pagamento | copre Borsa Italiana | serve la tua approvazione esplicita |

La mia proposta è **a + b**: indici per la storia lunga e le crisi, ETF veri per
il periodo in cui esistono, con il raccordo tra le due serie dichiarato e misurato.

---

## 4. Metriche (definite ora, prima di vedere i dati)

**Rendimento**
- Rendimento composto annuo (CAGR).
- Rendimento totale.
- Rendimento reale, cioè al netto dell'inflazione italiana (HICP).
- Rendimento sopra la liquidità, usando come liquidità il tasso €STR o i BOT.

**Rischio: la volatilità non basta**
- Volatilità annua e volatilità mobile su 63 e 252 giorni.
- **Drawdown massimo**, drawdown medio e **tempo di recupero**: mesi per tornare
  al massimo precedente.
- **Probabilità di superare il 5% e il 10% di drawdown** entro 1, 5 e 10 anni,
  stimata con bootstrap a blocchi. È la metrica centrale per i vincoli di tuo padre.
- VaR ed Expected Shortfall al 95% e al 99%, su 1 mese e 1 anno: storici, da
  bootstrap e parametrici, mostrati tutti e tre.
- Asimmetria (skewness) e code (kurtosis).
- Beta rispetto all'azionario globale.
- Correlazioni mobili, separando i periodi normali da quelli di crisi.
- Contributo al rischio di ogni posizione: quanto rischio porta, non quanti soldi.
- Esposizione effettiva per società, paese, settore e valuta (Fase 3).

**Rapporto rendimento/rischio**
- Sharpe e Sortino calcolati sopra la liquidità in euro.
- Calmar, cioè rendimento diviso drawdown massimo.
- **Deflated Sharpe**, quando si confrontano più varianti, per correggere la
  fortuna dei tanti tentativi.

**Calibrazione delle bande (Fase 8)**
- Copertura effettiva contro copertura nominale (es. 95% dichiarato contro
  percentuale vera).
- Test di Kupiec e Christoffersen.
- Pinball loss per i quantili.

**Gestione (Fase 10)**
- Numero di operazioni e rotazione del portafoglio.
- Costi e tasse pagati.
- Guadagno perso con le vendite anticipate.
- Perdite evitate.
- Differenza netta rispetto al buy and hold.

---

## 5. Principali problemi metodologici da prevenire

| # | Problema | Dove colpisce | Come lo preveniamo |
|---|---|---|---|
| 1 | **Overfitting e data snooping** | 8, 9, 10 | criteri dichiarati e salvati in git **prima** di ogni test; numero di tentativi registrato; Deflated Sharpe |
| 2 | **Nessun dato vergine alla fine** | 13 | **riserviamo ora** un periodo fuori campione: dicembre 2023 – novembre 2026, cioè gli ultimi 3 anni. Non si guarda fino alla Fase 13 e si usa una volta sola |
| 3 | Look-ahead bias | 7–10 | segnale alla chiusura del giorno t, operazione al giorno t+1; test automatici che modificano i dati futuri e verificano che il passato non cambi |
| 4 | Survivorship bias | 2, 5, 7 | non usare solo gli ETF e le società sopravvissuti; per i temi (IA, spazio) confrontare con chi c'era 10–20 anni fa, non solo con i vincitori di oggi |
| 5 | **Indice scambiato per ETF** | 7 | sostituto dichiarato ogni volta; aggiunti TER, cambio ed errore di replica stimato; mai attribuire a un ETF nato nel 2019 una storia dal 1990 senza dirlo |
| 6 | **Correlazioni considerate stabili** | 9 | covarianze con shrinkage (Ledoit-Wolf); stress con le correlazioni delle crisi. Nel 2022 azioni e obbligazioni sono scese insieme: da verificare con i dati in Fase 7 |
| 7 | **Il vincolo del 5–10% può essere irrealistico** | 1, 9 | va misurato, non presunto. Calcoleremo la frontiera tra drawdown accettato e rendimento atteso e diremo quanto rendimento costa ogni punto di drawdown in meno |
| 8 | Intervallo di confidenza scambiato per intervallo di previsione | 8 | sono due grandezze diverse: la prima dice dove sta la media, la seconda dove può finire il prezzo. Le calcoliamo e le mostriamo separate |
| 9 | Bande non calibrate presentate come affidabili | 8 | si verifica la copertura fuori campione; se un modello non è calibrato, lo dichiariamo e non lo usiamo per decidere |
| 10 | "Il settore cresce, quindi l'azione sale" | 4, 5 | si separa la qualità dell'azienda dal prezzo pagato; si stima la crescita già scontata nella valutazione |
| 11 | Costi e tasse ignorati | 10, 12, 13 | ogni simulazione al netto di commissioni, spread, cambio, TER e imposte italiane vigenti, verificate in Fase 11 |
| 12 | Complessità usata come apparenza | tutte | un modello complesso entra solo se batte quello semplice fuori campione |
| 13 | Numeri inventati per riempire i buchi | tutte | un dato mancante resta mancante e si dichiara; nessuna fonte, nessun numero |
| 14 | Dati sbagliati | 7 | controlli automatici: giorni mancanti, salti anomali, valute, dividendi |

**Avvertenza sul ruolo di questa ricerca.** È un lavoro di analisi, non una
consulenza finanziaria autorizzata. Prima di muovere i soldi di tuo padre, il
risultato finale va fatto rivedere da un consulente indipendente iscritto
all'albo OCF, pagato a parcella e senza commissioni sui prodotti. Tutto è
documentato apposta perché possa verificarlo.

---

## 6. Come si conservano i risultati

```
ricerca-portafoglio/
├── FASE_00_FRAMEWORK.md      questo documento
├── STATO_FASI.md             a che punto siamo, cosa è aperto
├── fasi/FASE_NN_*.md         un rapporto per fase, con fonti e limiti
├── registri/
│   ├── FONTI_DATI.csv        ogni fonte, con l'esito della prova di accesso
│   ├── ACCESSI_DATI.md       ogni download: data, URL, hash SHA-256
│   ├── DECISIONI.md          ogni decisione: chi, quando, perché, con quali numeri
│   └── IPOTESI.md            ogni ipotesi dichiarata, e quando è stata verificata
├── codice/                   script Python che producono ogni numero
├── dati/raw|processed|quality  dati grezzi (non in git), puliti e controlli
└── report/                   rapporti finali e cruscotto
```

Regole:
1. **Una fase = un commit** (o più), con messaggio "Fase N: …". Il rapporto di
   fase dichiara cosa è completato, i risultati, cosa resta da verificare, le
   decisioni aperte e il passo successivo.
2. **Criteri dichiarati prima:** prima di ogni test un file di protocollo va in
   git. Il test si esegue dopo. La data del commit lo dimostra.
3. **Dati grezzi intoccabili:** si salvano come scaricati, con hash. Ogni
   trasformazione avviene in codice.
4. **Ogni numero ha un'etichetta** [O]/[S]/[I]/[P]/[M] e una fonte con data del
   dato e data di pubblicazione.
5. **Gli errori si scrivono** in `DECISIONI.md`, con la correzione.

---

## 7. Piano dettagliato della Fase 0 e stato

| # | Sottocompito | Stato |
|---|---|---|
| 0.1 | Leggere il progetto e identificare fasi e dipendenze | fatto (§1–2) |
| 0.2 | Classificare i dati: fondamentali, macro, finanziari, quantitativi | fatto (§3, registro fonti) |
| 0.3 | Provare l'accesso reale a ogni fonte | fatto: 29 fonti provate; 19 raggiungibili, 5 da verificare o con chiave o a pagamento, 5 bloccate |
| 0.4 | Definire le metriche prima di vedere i dati | fatto (§4) |
| 0.5 | Elencare i limiti dei dati | fatto (§3): manca la fonte gratuita dei prezzi degli ETF italiani |
| 0.6 | Elencare i rischi metodologici e le contromisure | fatto (§5) |
| 0.7 | Definire come si conservano i risultati e creare la struttura | fatto (§6, cartelle e registri creati) |
| 0.8 | Riservare il periodo fuori campione | fatto: dicembre 2023 – novembre 2026, da non toccare fino alla Fase 13 |

**Non fatto apposta:** nessuna analisi di mercato, nessun titolo, nessuna
allocazione.

---

## 8. Decisioni aperte e informazioni che mi servono

### Decisioni di metodo

- **D1.** Anticipare le regole fiscali di base prima della Fase 10? *Proposta: sì.*
- **D2.** Come procurarsi i prezzi degli ETF: a, b, c o d (§3)? *Proposta: a + b.*
- **D3.** SEC EDGAR chiede a chi scarica di identificarsi con un contatto.
  Funziona anche con un'identificazione generica di ricerca. Vuoi indicare
  un'email dedicata, oppure va bene così? *Non uso la tua email senza un tuo sì.*
- **D4.** Confermi il periodo fuori campione riservato, dicembre 2023 –
  novembre 2026?

### Informazioni per la Fase 1

Le domande che seguono non sono curiosità: senza queste risposte la Fase 1 si
baserebbe su ipotesi inventate. Rispondi su quello che sai. "Non lo so" è una
risposta valida e verrà trattata come ipotesi dichiarata.

1. Età esatta di tuo padre, e se è già in pensione o quando ci andrà.
2. Importo indicativo della pensione al mese, e se basta per le spese senza
   toccare questo capitale.
3. Il TFR è già sul conto, oppure è ancora in azienda o in un fondo pensione?
4. Altri beni: casa di proprietà, altri risparmi, debiti o mutui.
5. È previsto un fondo emergenze **separato** dai 250.000 €? Se no, quanto
   tenere sempre liquido?
6. Spese grandi previste nei prossimi 10 anni: casa, figli, salute.
7. Con quale banca o broker verrebbe investito, e in regime amministrato
   (le tasse le paga la banca)?
8. Chi gestirà davvero il portafoglio, e quanto spesso si può intervenire:
   ogni mese, ogni trimestre, ogni anno?
9. Va bene detenere singole azioni, oppure solo ETF e titoli di Stato?
10. Ci sono esclusioni etiche o preferenze, per esempio armi, energia fossile,
    "solo Europa"?
11. Il "drawdown intorno al 5%" è una perdita che tuo padre accetta **senza
    vendere in panico**? Come reagirebbe vedendo −25.000 € sul conto?
12. Obiettivo di rendimento: basta battere l'inflazione, oppure c'è una cifra
    attesa?

---

## 9. Compito successivo

**Fase 1 — Analisi del capitale e definizione dei vincoli**, appena scrivi
"PROCEDI" e rispondi alle domande del §8, anche solo in parte. Poi mi fermo di nuovo.
