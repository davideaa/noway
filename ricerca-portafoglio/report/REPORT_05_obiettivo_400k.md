# Report 05 — 400.000 € netti in 10 anni con perdita massima ≤ 15%

Protocollo: `fasi/PROTOCOLLO_05_obiettivo_400k.md`. Deviazioni: `registri/DEVIAZIONI.md` (P05).
Dati: `esperimenti/E05_griglia.csv` (1.138 portafogli provati), `E05_obiettivo_400k.json`.

## Risultato

**Nessun portafoglio compatibile con il limite del 15% raggiunge l'80%** di probabilità
di arrivare a 400.000 € netti. Né con i rendimenti storici, né con quelli di oggi.

| Scenario | Miglior P(≥ 400k) tra i compatibili | Senza vantaggio tech | Massimo assoluto (anche oltre il 15%) |
|---|---|---|---|
| Rendimenti storici 1991–2026 | 68,9% | 60,3% | 80,3% (perdita storica 17%, P(>15%) 24%) |
| **BTP ai rendimenti di oggi (4,68%)** | **59,4%** | **51,4%** | 75,0% (perdita storica oltre il 19%) |

Lo scenario "BTP di oggi" è il più onesto: nella storia i BTP rendevano 6,9% grazie
al calo dei tassi dal 12% del 1991, e oggi non può ripetersi.

## Portafogli di riferimento, scenario BTP di oggi

| Portafoglio | P(≥ 400k) | Senza vantaggio tech | Mediana netta | Caso brutto (5%) | Perdita storica |
|---|---|---|---|---|---|
| Mondo 10, Tech 10, Oro 30, BTP 25, Liq 25 | 56,7% | 48,7% | 413k | 304k | 13,8% |
| Tech 15, Oro 35, BTP 25, Liq 25 | 59,4% | 48,7% | 422k | 305k | 14,0% |
| Mondo 20, Tech 5, Oro 30, BTP 22,5, Liq 22,5 | 54,9% | 51,4% | 412k | 300k | 14,3% |
| Mix di Davide (Tech 20, Oro 20, BTP 30, Liq 30) | 61,3% | 45,6% | — | — | 18,5% |
| Equilibrato (Mondo 30, Oro 20, BTP 25, Liq 25) | 48,8% | 48,8% | — | — | 13,5% |

BTP decennale tenuto a scadenza, al rendimento di oggi: circa 366k netti quasi certi
(4,68% lordo − 12,5% di tasse − 0,2% di bollo ≈ 3,9% all'anno, cedole reinvestite
allo stesso tasso: ipotesi). Il rendimento va verificato il giorno dell'acquisto.

## Limiti dichiarati

- Azioni e oro restano ai rendimenti storici, che sono alti: anche lo scenario
  "BTP di oggi" è ottimista.
- I portafogli migliori hanno oro al 30–35%. L'oro nel 1991–2026 ha reso 7,4%
  all'anno, ma dal 1980 al 2001 ha perso circa il 60% in termini reali: anche
  questo è in parte senno di poi.
- Il ribilanciamento è annuale. Uno a bande, o fatto con le cedole, pagherebbe meno
  tasse: non è misurato.
