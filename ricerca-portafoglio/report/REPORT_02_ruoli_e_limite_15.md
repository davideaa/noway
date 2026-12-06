# Report 02: portafoglio con limite del 15% e verifica dei ruoli

Data: 2026-12-05.
- Regole scritte prima: `fasi/PROTOCOLLO_02_ruoli_15.md`.
- Calcoli: `codice/esperimento_02.py --esteso`.
- Dati: `esperimenti/E02b_ruoli_risultati.json`.
- Deviazioni: `registri/DEVIAZIONI.md` (griglia estesa perché l'ottimo cadeva sul bordo).

Periodo: aprile 1991 – settembre 2026, mensile, in euro. Tutti i numeri sono al
netto di costi, bollo e tasse italiane. Sono risultati di modello costruiti su
indici [M].

Configurazioni provate per questo report: 3.087 (1.029 prima dell'estensione).

## 1. Il portafoglio "limite 15%"

| | **Scelto con tutto il passato** | Senza scommesse "di senno di poi" | 60/40 classico |
|---|---|---|---|
| Azioni mondo | 10% | 30% | 60% |
| Tecnologia USA (innovazione) | 10% | — | — |
| Oro | 40% | 20% | — |
| BTP | 20% | 25% | — |
| Bund | — | — | 40% |
| Liquidità / BOT | 20% | 25% | — |
| Rendimento netto annuo 1991–2026 | **6,5%** | 5,8% | 6,2% |
| Sopra l'inflazione | 4,4% | — | 4,3% |
| Perdita massima | 14,3% (≈ 35.900 €) | 12,3% | 29,5% (≈ 73.800 €) |
| Anno peggiore | 2022: −7,5% | — | 2022: −17,4% |

**Attenzione: il primo portafoglio è costruito sapendo già chi ha vinto.** Oro e
tecnologia USA sono i due grandi vincitori di questi 35 anni. Togliendo quelle due
scommesse (tecnologia a 0, oro al massimo 20%) si perde circa 0,7 punti l'anno.
È una buona misura di quanto vale il "senno di poi".

### Le crisi, una per una

| Crisi | Scelto 15% | 60/40 | Azioni | Tecnologia | Bund | BTP | Oro | Liquidità |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTP e lira 1992 | +5,4% | +12,5% | +9,3% | +14,6% | +17,5% | +9,8% | −0,6% | +8,0% |
| Obbligazioni 1994 | −4,2% | −3,9% | −2,5% | +8,7% | −4,7% | −8,9% | −9,1% | +5,6% |
| Dot-com 2000–03 | −10,6% | −26,8% | −50,3% | **−78,6%** | +28,2% | +29,9% | +4,7% | +12,6% |
| 2008–09 | +4,3% | −23,9% | −45,7% | −39,3% | +17,1% | +7,8% | **+33,5%** | +6,4% |
| Debito sovrano 2011 | +8,1% | +3,4% | −3,1% | +3,0% | +13,8% | **−9,8%** | +26,0% | +1,1% |
| Shock 2018 | −1,1% | −7,3% | −12,7% | −16,4% | +1,9% | +0,6% | +5,9% | −0,1% |
| Covid 2020 | −3,0% | −11,4% | −20,4% | −15,6% | +2,3% | −2,4% | +2,6% | −0,1% |
| Tassi 2022 | −6,6% | −15,3% | −8,7% | −20,1% | **−21,3%** | **−24,4%** | +6,4% | −0,1% |

## 2. I ruoli: ognuno ha fatto il suo lavoro?

| Pezzo | Ruolo assegnato | Prova (decisa prima) | Esito | Quando ha fallito e perché |
|---|---|---|---|---|
| Azioni mondo | premio al rischio | batte la liquidità su 10 anni nel 70% dei casi | **SÌ (84%)** | decennio 2001–2010: −27% rispetto alla liquidità (dot-com e 2008 di fila) |
| Tecnologia USA | innovazione | batte le azioni su 10 anni nel 60% dei casi | **SÌ (69%)** | dot-com −79%; 2001–2010 −37% rispetto alle azioni. Il rischio è enorme |
| Bund | difesa nelle crisi | positivo nei mesi neri e in almeno 5 crisi su 8 | **SÌ (6/8)** | **1994 e 2022**: crisi da tassi e inflazione. Nel 2021–2026 nei mesi neri ha perso in media il 3,5% |
| BTP | rendimento extra (rischio Italia) | batte il Bund su 10 anni nel 60% dei casi | **SÌ (77%)** | 2001–2010 sotto il Bund; 2011 −9,8% (spread); 2022 −24% |
| Liquidità | riserva che tiene il passo dell'inflazione | batte l'inflazione su 5 anni nel 70% dei casi | **NO (52%)** | 2011–2020 tassi negativi (−9,4% contro inflazione); 2021–2026 inflazione (−9,7%) |
| Oro | protezione nelle crisi | positivo in almeno 5 crisi su 8 | **SÌ (6/8)** | 1992 e 1994; e dal 2011 al 2015 l'oro da solo ha perso circa il 35% |
| Oro | protezione dall'inflazione | reale positivo negli anni con inflazione sopra il 3% | **NO (−1,5% reale medio)** | 1991–95 era in calo; nel 2022 +6,4% con inflazione all'8,7% |

### Perché le protezioni smettono di funzionare

L'ipotesi è stata scritta prima e **confermata**. La correlazione tra azioni e
Bund vale:
- **+0,34 quando l'inflazione è sopra il 3%**: azioni e obbligazioni scendono insieme;
- **−0,14 quando l'inflazione è bassa**: le obbligazioni proteggono.

Per periodo: anni '90 +0,19; 2001–2010 −0,19; 2011–2020 −0,17; 2021–2026 +0,22.

Tradotto: **i titoli di Stato proteggono dalle crisi di crescita**, cioè dot-com,
2008 e Covid. **Non proteggono dalle crisi di inflazione e tassi**, come il 1994 e
il 2022. In quelle crisi, delle attività provate, ha tenuto solo l'oro, e solo in
termini nominali.

**Il buco del portafoglio è la protezione dall'inflazione.** In questi dati né la
liquidità né l'oro l'hanno garantita. Lo strumento pensato per quel ruolo sono i
titoli indicizzati all'inflazione (BTP Italia, BTP€i, ETF inflation-linked), ma
**non sono stati testati**: mancano serie storiche gratuite.

## 3. Se avessi scelto guardando solo il passato (5, 10, 20 anni)

Ogni scelta usa solo i dati disponibili a quella data. Poi si misurano i 5 anni
successivi.

| Decisione | Finestra | Scelta di allora | 5 anni dopo: rendimento | 5 anni dopo: perdita massima | Limite 15% rispettato? | 60/40 nello stesso periodo |
|---|---|---|---:|---:|:---:|---|
| 2001 | 5 anni | AZ10 INNOV20 BTP70 | 3,2% | 14,2% | sì | 2,7% (−24%) |
| 2006 | 5 | BTP50 ORO50 | 10,3% | 6,3% | sì | 2,7% (−26%) |
| 2006 | 10 | INNOV15 BTP85 | 2,8% | 6,0% | sì | 2,7% (−26%) |
| 2011 | 5 | INNOV25 BUND25 ORO50 | 4,7% | 13,9% | sì | 8,9% (−9%) |
| 2011 | 10 | BUND50 ORO50 | 1,8% | **18,8%** | **NO** | 8,9% (−9%) |
| 2016 | 5 | AZ30 INNOV30 BUND20 BTP20 | 10,1% | 10,9% | sì | 6,1% (−12%) |
| 2016 | 10 | INNOV30 BTP30 ORO40 | 10,6% | 5,2% | sì | 6,1% (−12%) |
| 2016 | 20 | INNOV15 BTP80 ORO5 | 6,1% | 8,3% | sì | 6,1% (−12%) |
| 2021 | 5 | AZ40 INNOV30 ORO30 | 15,8% | 13,2% | sì | 4,3% (−17%) |
| 2021 | 10 | AZ40 INNOV30 BTP10 ORO20 | 13,4% | **16,1%** | **NO** | 4,3% (−17%) |
| 2021 | 20 | AZ10 INNOV10 BTP30 ORO50 | 11,3% | 10,1% | sì | 4,3% (−17%) |

Le finestre di 30 anni, e le altre che superano la storia disponibile, non sono
calcolabili. I dati partono dal 1991, e la regola non è stata accorciata.

**Cosa insegna:**
1. **Il limite del 15% è stato rispettato in 9 casi su 11.** I due casi falliti
   sono istruttivi:
   - 2011: la scelta puntava sull'oro dopo dieci anni d'oro, poi l'oro è crollato
     nel 2013;
   - 2021: la scelta puntava sulla tecnologia dopo il suo boom, poi è arrivato il
     2022.
2. **Le scelte inseguono chi ha vinto di recente**: 50% oro nel 2006 e nel 2011,
   30% tecnologia nel 2016 e nel 2021. È il difetto principale di ottimizzare sul
   passato.
3. **Rendimento medio dei 5 anni successivi: 8,2% l'anno**, contro il 5,2% del
   60/40 negli stessi periodi, con perdite massime molto più piccole. Ma con 11 casi
   che si sovrappongono e un periodo finale eccezionale (2021–2026), è un indizio,
   non una prova.
4. **5, 10 o 20 anni di storia?** In media rispettivamente 8,8%, 7,2% e 8,7%, con
   5, 4 e 2 decisioni. **Troppo poche per dire quale finestra sia migliore.** È
   bene non fingere il contrario.

## 4. Conclusione onesta

- Un portafoglio con limite del 15% ha reso nel passato **circa 5,8–6,5% netto**,
  1,5–2 punti sopra quello con limite del 10%, con perdite massime di circa
  31.000–36.000 €.
- **I ruoli hanno funzionato in gran parte**: premio al rischio, innovazione,
  difesa nelle crisi di crescita, rendimento extra dei BTP. **Non ha funzionato la
  protezione dall'inflazione**, né quella della liquidità né quella dell'oro, e
  nelle crisi da inflazione e tassi saltano anche Bund e BTP.
- Il prossimo passo utile è testare i titoli indicizzati all'inflazione, il pezzo
  che manca. Prima va trovata una fonte di dati.
