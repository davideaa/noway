# Report 07 — Casi peggiori, BTP "certo" contro A, oro al 30%

Protocollo: `fasi/PROTOCOLLO_07_casi_peggiori_oro.md`. Deviazione P07 in `registri/DEVIAZIONI.md`.
Dati: `esperimenti/E07_casi_peggiori.json`.

C (tutto BTP a scadenza, 4,68% lordo) = **366k netti** a 10 anni: nominali e salvo
rischio Italia. A un'inflazione del 2,5% valgono circa 286k di oggi.

## Valore finale netto (migliaia di €): percentili 5 / 25 / 50 / 75 e P(finire sotto C)

| Scenario | A | D250 (BTP 68%) | D300 (BTP 82%) |
|---|---|---|---|
| S1 storico | 304 / 361 / 412 / 471 — 27% | 336 / 378 / 420 / 474 — 18% | 349 / 373 / 397 / 428 — 18% |
| S2 prudente | 261 / 308 / 351 / 399 — 59% | 310 / 343 / 372 / 408 — 46% | 334 / 353 / 369 / 390 — 46% |
| S3 pessimista | 241 / 286 / 325 / 370 — 74% | 300 / 331 / 355 / 386 — 61% | 328 / 346 / 360 / 377 — 61% |

Minimo garantito a scadenza: D250 = 250k, D300 = 300k (nominali).
P(≥ 400k): A 56/25/14%; D250 61/30/17%; D300 47/17/8%.

## Cali "sulla carta" lungo la strada

| | Perdita massima mediana | 95° percentile | P(> 15%) |
|---|---|---|---|
| A (S1 / S2) | 9,0% / 11,0% | 15,6% / 20,1% | — |
| D250, BTP tenuto a scadenza (S1 / S2) | 10,7% / 11,0% | 18,6% / 19,6% | 17% / 20% |
| D300, BTP tenuto a scadenza (S1 / S2) | 8,2% / 8,5% | 17,4% / 18,2% | 11% / 14% |

I cali di D vengono soprattutto dai BTP nelle crisi dello spread: 1992 e 2011–12.
Se non si vende, a scadenza tornano a zero.

## Oro

| Finestra | Oro in € nominali: quota in perdita | peggiore annuo | Azioni USA in €: quota in perdita |
|---|---|---|---|
| 2 anni | 36% | −17% | 21% |
| 3 anni | 35% | −13% | 20% |
| 5 anni | 31% | −10% | 17% |
| 10 anni | 26% | −7,6% | 7% |

Nel 22% delle finestre di 10 anni l'oro in euro ha perso più del 20%.
- Dal picco del 1980: −62% in euro, 28 anni per tornare al picco. In dollari reali:
  −83%, 45 anni.
- Dal picco del 2012: −35%, 7 anni per recuperare.
- Mediana su 10 anni: +5,9% all'anno in euro; in dollari reali +1,6%.
