# Soluzioni per il TFR: 250.000 € con perdita massima del 10%

Data: 2026-12-05. Calcoli: `codice/esperimento_01.py` e `codice/scenari.py`.
Regole scritte prima dei test: `fasi/PROTOCOLLO_01_allocazione.md`.
Deviazioni: `registri/DEVIAZIONI.md`.
Etichette: [O] osservato, [S] stima, [M] risultato di modello, [P] previsione, [I] ipotesi.

## La risposta in breve

1. **Il vincolo del 10% si può rispettare, ma costa.** Rispettarlo vuol dire tenere
   solo il **10–20% in azioni**. Il resto va in oro, titoli di Stato e liquidità.
2. Dal 1991 al 2023 i portafogli che lo rispettano hanno reso **3,5–4,4% annuo
   netto**, dopo costi, bollo e tasse [M]. Al netto dell'inflazione sono
   **1,3–1,9%** [M]. Un 60/40 classico ha reso il 6,0% netto, ma ha perso fino al
   **30%**, cioè circa 74.000 € su 250.000 [M].
3. **Nessuna regola "furba" ha aiutato.** Le tre regole provate per uscire dal
   mercato nei momenti brutti hanno reso **meno** del portafoglio fermo ribilanciato
   una volta l'anno. Il motivo: costi e tasse sulle vendite. Sono bocciate secondo
   i criteri dichiarati prima.
4. **L'oro ha un ruolo importante**, non perché renda tanto ma perché non va nella
   stessa direzione di azioni e obbligazioni (correlazione circa 0 [O]). L'ottimo
   è il **20%**, all'interno della griglia estesa fino al 30%.

## Le soluzioni

| | A. Prudente | **B. Scelta dal protocollo** | C. Solo per confronto: limite 15% |
|---|---|---|---|
| Azioni mondo sviluppato | 20% · 50.000 € | 10% · 25.000 € | 30% · 75.000 € |
| Oro fisico | 15% · 37.500 € | 20% · 50.000 € | 20% · 50.000 € |
| Titoli di Stato euro | — | 35% · 87.500 € | 50% · 125.000 € |
| Liquidità / BOT / governativi brevi | 65% · 162.500 € | 35% · 87.500 € | — |
| **Rendimento netto annuo 1991–2023** [M] | 3,54% | **4,36%** | 5,89% |
| Rendimento reale 1996–2023 [M] | 1,30% | **1,90%** | — |
| Ultimo decennio 2013–2023 [M] | 2,3% | 1,7% | — |
| Perdita massima storica [M] | 7,9% (≈19.700 €) | **8,5% (≈21.200 €)** | 14,7% (≈36.700 €) |
| Probabilità di superare il 10% di perdita in 10 anni [M] | 2,8% | **6,1%** | 49% |
| Probabilità di superare il 5% di perdita in 10 anni [M] | 55% | **56%** | — |
| Anno peggiore [M] | 2008: −3,8% | 2022: −8,3% | 2022: −14,7% |
| Rispetta il vincolo? | sì, anche nella versione rigorosa | sì | **no** |

**Fuori campione, dicembre 2023 – ottobre 2026, controllato una volta sola:**
- A: +28,3% totale, perdita massima 1,7%;
- B: +25,8% totale, perdita massima 3,4%;
- liquidità: +8,4%.

Avvertenza: in quegli anni l'oro è salito di circa il 27% l'anno [O]. È un periodo
eccezionale e non si ripeterà per forza. Inoltre chi ha scritto le regole
conosceva a grandi linee quel periodo, quindi la prova non è cieca.

### Cosa vuol dire in pratica per tuo padre

- **Una discesa del 5%, cioè circa 12.500 €, è più probabile che no in 10 anni.**
  Va messa in conto da subito, per non vendere nel momento sbagliato.
- Una discesa oltre il 10% è rara nei dati: 3–6% di probabilità. **Non è
  impossibile.** Il futuro può contenere crisi peggiori di quelle del 1991–2023.
- Allargare il limite dal 10% al 15% vale circa **+1,5 punti l'anno**, ma la
  probabilità di superare il 10% passa a una su due. Oltre il 20% il rendimento in
  più è quasi nullo: 6,7% contro 6,9% del 60/40.

## Con quali strumenti (Fineco, Borsa Italiana)

Dati da justETF e dalle pagine Fineco, letti il 2026-12-05. Prima di comprare
vanno riscontrati sul KID dell'emittente.

| Ruolo | Strumento | ISIN | TER | Note |
|---|---|---|---|---|
| Azioni mondo | Xtrackers MSCI World 1C (XDWD) | IE00BJ0KDQ92 | 0,12% | ad accumulazione; nella lista Fineco a commissione zero in acquisto [O] |
| Azioni, alternativa | iShares Core MSCI World (SWDA) | IE00B4L5Y983 | 0,20% | il più grande |
| Oro | Amundi Physical Gold ETC | FR0013416716 | da verificare | nella lista Fineco a commissione zero [O] |
| Oro, alternativa | Invesco Physical Gold (SGLD) | IE00B579F325 | 0,12% | oro fisico in caveau |
| Titoli di Stato euro | Xtrackers Eurozone Government Bond (XGLE) | LU0290355717 | 0,07% | ad accumulazione, tutte le scadenze, durata media inferiore al 10 anni del modello. Alternativa: BTP comprati direttamente |
| Liquidità | Xtrackers Eurozone Govt Bond 1-3 (X13E) | LU0290356871 | 0,10% | in alternativa BOT diretti. **Non** gli ETF monetari a swap come XEON: tassati al 26% invece che al 12,5% |

**Tasse e costi** (fonti in `fasi/verifica_fineco_fisco.md`):
- Guadagni da ETF: 26% [O].
- ETF su titoli di Stato: 12,5% effettivo sulla parte in titoli di Stato [O].
- Perdite da ETF: non compensano i guadagni da ETF [S2]. Nel modello sono
  trattate in modo prudente.
- Imposta di bollo: 0,20% l'anno, circa 500 € su 250.000, senza tetto per le
  persone fisiche [S2]. È il costo più grosso, più dei TER.
- Commissioni Fineco: con 4 ordini l'anno al massimo circa 80 €, trascurabili.

**Ribilanciamento:** una volta l'anno, a gennaio, si riportano le quote ai pesi
obiettivo.

## Esposizione effettiva (look-through, prima parte)

Nella soluzione B ci sono 25.000 € in azioni MSCI World [S, su dati justETF al
2026-10-30]:
- circa il 70% è USA, quindi circa 17.600 €;
- il 26% sta in 10 società, quindi circa 6.600 €;
- Apple, NVIDIA e Microsoft valgono insieme circa 3.700 €, l'1,5% del capitale.

Il 35% del portafoglio azionario è tecnologia.

Comprare due ETF mondiali diversi, per esempio SWDA e VWCE, **non diversifica**:
contengono quasi le stesse società.

## Cosa NON è ancora stato fatto (detto chiaramente)

- **Fasi 4–5**, cioè IA, spazio, energia e analisi delle singole società: non
  fatte. Con il vincolo del 10% le azioni pesano solo il 10–20%, quindi un'idea a
  tema potrebbe stare solo dentro quella quota.
- **Fase 8**, le bande statistiche di prezzo: non fatta.
- I dati usati sono indici, non gli ETF veri. In più mancano:
  - l'errore di replica;
  - le cadute a metà mese, per cui esiste la versione "rigorosa";
  - i rendimenti dei titoli di Stato FRED sono medie mensili. Verifica: il Bund
    sintetico perde il 20,4% nel 2022, in linea con il dato reale.
- **1.372 configurazioni provate in tutto.** Le scelte sono state fatte con la
  regola del plateau, cioè anche i portafogli vicini devono rispettare il vincolo.
  Il numero esatto dei test resta comunque una fonte di ottimismo.
- **Le tasse sono un modello semplificato.** Per esempio non compensa le perdite
  dell'oro con altri guadagni.
- Questa è ricerca, non consulenza autorizzata. Prima di investire va fatta vedere
  a un consulente indipendente iscritto all'albo OCF.
