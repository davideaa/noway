# Protocollo 01: allocazione con vincolo di drawdown

Scritto il 2026-12-05, **prima** di eseguire qualunque calcolo sui rendimenti.
Il commit in git ne fa da data certa.

## Domanda

Quali combinazioni di azioni globali, obbligazioni governative, liquidità e oro
rispettano il vincolo di tuo padre: al massimo il 10% di perdita dal massimo, nel
caso peggiore? E quanto rendono, al netto di costi e tasse italiane?

## Dati (sostituti degli ETF, tutti in euro, mensili)

| Codice | Cosa rappresenta | Fonte | Costruzione |
|---|---|---|---|
| AZ | azioni dei paesi sviluppati (come MSCI World), senza copertura del cambio | Kenneth French, Developed Mkt (Mkt-RF + RF), in USD | convertito in euro: cambio di fine mese dal 1999 (FRED DEXUSEU), media mensile DEM/USD prima del 1999 (FRED EXGEUS ÷ 1,95583) |
| BUND | titoli di Stato tedeschi a 10 anni | FRED IRLTLT01DEM156N | rendimento sintetico di un titolo a scadenza costante: cedola più effetto prezzo da durata e convessità |
| BTP | BTP a 10 anni | FRED IRLTLT01ITM156N | come sopra |
| LIQ | liquidità | FRED IR3TIB01DEM156N (tasso interbancario a 3 mesi) | tasso ÷ 12 |
| ORO | oro fisico | Banca Mondiale, Pink Sheet, USD/oncia | convertito in euro come AZ |
| INFL | inflazione Italia | Eurostat HICP | per i rendimenti reali |

Periodo: aprile 1991 – ottobre 2026.

- **Dentro il campione:** 1991-04 → 2023-11. Contiene la crisi dei BTP del 1992,
  il crollo obbligazionario del 1994, le dot-com, il 2008, il 2011 e il 2022.
- **Fuori campione:** 2023-12 → 2026-10. Si usa **una volta sola**, alla fine,
  sulle allocazioni già scelte.

Limiti dichiarati ora:
1. I rendimenti dei titoli di Stato FRED sono **medie mensili**. Smussano i
   movimenti e sottostimano un po' volatilità e drawdown.
2. I dati mensili non vedono le cadute a metà mese. Per questo esiste la classe
   "rigorosa" qui sotto.
3. Questi sono indici, non ETF. Si aggiungono costi fissi (TER) dichiarati, ma
   non l'errore di replica.
4. Il periodo fuori campione non è del tutto "cieco": chi scrive conosce a grandi
   linee l'andamento dei mercati fino a metà 2026. Le regole sono fissate qui per
   limitare il danno.

## Costi e tasse (ipotesi, da riscontrare con la verifica Fineco e fisco)

| Voce | Valore |
|---|---|
| TER annuo: AZ / BUND / BTP / ORO / LIQ | 0,20% / 0,15% / 0,15% / 0,15% / 0,10% |
| Costo di negoziazione (commissione più spread) | 0,10% di quanto si compra o si vende |
| Imposta di bollo | 0,20% annuo sul valore totale |
| Tasse sui guadagni realizzati | 26% su AZ e ORO; 12,5% su BUND e BTP. Pagate alla vendita (ribilanciamento) con il metodo del costo medio |
| Perdite | non compensate (ipotesi prudente: sugli ETF le perdite non si compensano con i guadagni) |
| Fine periodo | si calcola anche il valore dopo aver venduto tutto e pagato le tasse |

## Portafogli provati (griglia dichiarata ora)

- Azioni AZ: 0, 10, 20, 30, 40, 50, 60%.
- Oro: 0, 5, 10, 15%.
- Il resto va a liquidità e obbligazioni. La quota obbligazionaria del resto è 0,
  50% o 100%, con obbligazioni BUND, BTP oppure metà e metà.
- Ribilanciamento annuale a gennaio.

In tutto 7 × 4 × (1 + 2 × 3) = **196 portafogli**. Il numero va registrato.

Più tre regole dinamiche, ciascuna con **un solo parametro fissato ora** e mai
ottimizzato. Si applicano alla quota azionaria e all'oro di ogni portafoglio.

- **R1 trend:** si tiene AZ, e separatamente ORO, solo se l'indice a fine mese è
  sopra la media degli ultimi 10 mesi. Altrimenti quella quota va in liquidità
  (Faber 2007).
- **R2 freno sul drawdown:** se il portafoglio perde più del 5% dal suo massimo,
  la quota AZ si dimezza (la metà va in liquidità). Torna piena quando il
  drawdown risale sotto il 2,5%.
- **R3 volatilità:** quota AZ moltiplicata per il minimo tra 1 e (15% ÷
  volatilità delle azioni sugli ultimi 12 mesi).

Le regole cambiano posizione al massimo una volta al mese, con costi e tasse
calcolati.

## Criteri (scritti prima)

**Il vincolo di tuo padre:**
- **Compatibile:** drawdown massimo storico dentro il campione ≤ 10% **e**
  probabilità di superare il 10% di drawdown entro 10 anni ≤ 10%. La probabilità
  si stima con un bootstrap a blocchi circolari di 12 mesi (5.000 percorsi sui
  rendimenti congiunti dentro il campione, con ricampionamento fino a 10 anni).
- **Rigorosa:** drawdown massimo storico ≤ 8% **e** probabilità ≤ 5%. È il
  margine per le cadute a metà mese e per le medie mensili dei rendimenti.

**Scelta del portafoglio:**
- Tra quelli compatibili si ordina per rendimento annuo composto dopo costi e
  tasse, dentro il campione.
- **Plateau:** il portafoglio scelto deve avere almeno 2 vicini (±10 punti di
  azioni oppure ±5 di oro, a parità del resto) anch'essi compatibili.
  Altrimenti si scende al successivo.

**Una regola dinamica si adotta solo se:**
- il miglior portafoglio compatibile che la usa rende almeno **0,5 punti annui
  in più**, dopo costi e tasse, del miglior portafoglio statico compatibile;
- e il vantaggio non dipende da un solo episodio: deve essere positivo in almeno
  2 delle 3 metà del campione 1991–2001, 2002–2012 e 2013–2023.

**Controllo fuori campione, una volta:**
- i portafogli scelti non devono superare il 10% di drawdown;
- si riportano il rendimento reale e il confronto con la liquidità.
- Se uno lo supera, **lo si dice** e non si cambia la regola dopo averlo visto.

**Confronto obbligatorio:**
- buy and hold senza ribilanciamento dello stesso portafoglio;
- 100% liquidità;
- 60/40 classico (60% AZ, 40% BUND).
