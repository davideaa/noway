# Report 04 — Il mix di Davide e la tesi tecnologia

Protocollo: `fasi/PROTOCOLLO_04_mix_davide.md` (committato prima del test).
Dati: `esperimenti/E04b_mix_davide.json`, script `codice/esperimento_04.py`.

## Verdetto sui criteri dichiarati

| Portafoglio | Perdita max storica | P(perdita > 15% in 10 anni) | Compatibile |
|---|---|---|---|
| M0 mix di Davide (INNOV20 ORO20 BTP25 LIQ35) | 17,7% | 8,8% | **NO** (storia oltre il 15%) |
| M1 (AZ15 INNOV10 ORO20 BTP30 LIQ25) | 14,0% | 6,8% | sì |
| 15% equilibrato | 12,3% | 6,9% | sì |
| M0 con tech equal weight (non investibile) | 15,6% | 16,1% | no |
| M0 se la tech non battesse più il mondo | 18,7% | 12,1% | no |

Tesi 4 ("tra 5 anni non meno soldi"): **sostenuta** in nominale (2,5% delle partenze
storiche e 1,9% nel bootstrap, soglia 5%). In termini reali il 4,9% delle partenze
ha perso potere d'acquisto a 5 anni.

## Storia 1991–2026

| | M0 | M1 | Equilibrato |
|---|---|---|---|
| Lordo (senza costi e tasse) | 7,92% | 7,76% | 7,14% |
| Netto | 6,40% | 6,33% | 5,81% |
| Netto reale | 3,79% | 3,71% | 3,21% |
| Volatilità | 6,1% | 5,9% | 5,7% |
| Sharpe / Sortino | 0,69 / 1,09 | 0,70 / 1,10 | 0,64 / 0,99 |
| Peggiori 12 mesi | −13,9% | −11,7% | −9,8% |
| Peggiori 5 anni reali | −14,5% | −10,0% | −7,2% |

## Bootstrap 10 anni, 250.000 € (10.000 percorsi)

| M0 | 5° pct | mediana | 95° pct |
|---|---|---|---|
| Lordo | 334k | 483k | 687k |
| Netto tasse | 319k | 442k | 608k |
| Netto reale (€ di oggi) | 240k | 346k | 486k |

Senza il vantaggio della tech sul mondo (5,4%/anno nel 1991–2026): mediana reale 319k,
netto reale storico 2,88%, peggio dell'equilibrato con più rischio.

## Tesi tecnologia, USA 1926–2026, dollari reali

| | Mercato USA | HiTec pesato | HiTec equal weight* |
|---|---|---|---|
| Rendimento reale annuo | 7,3% | 8,3% | 10,0% |
| Perdita massima | 78,9% | 88,9% | 88,1% |
| Mesi sott'acqua più lunghi | 171 | 263 | 162 |
| Finestre di 10 anni in perdita reale | 11,6% | 15,7% | 6,8% |
| Finestre di 10 anni che battono il mercato | — | 55% (68% dal 2001) | 73% |

*Pesa anche le microcap: non investibile, limite ottimista.

Bolla 2000: HiTec −80% (marzo 2000 → settembre 2002), 196 mesi per tornare al picco
in dollari; in euro 198 mesi, in euro reali 216 (agosto 2018). Il mondo in euro:
−52%, 150 mesi.

## Inflazione italiana 1991–2025

Aritmetica 2,46%, geometrica 2,43%, mediana 2,24%, deviazione standard annua 2,24%.
Si usa la geometrica; il reale si calcola con Fisher (1+n)/(1+i)−1.
