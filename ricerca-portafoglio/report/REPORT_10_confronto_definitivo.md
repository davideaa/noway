# Report 10 — Confronto definitivo

Protocollo: `fasi/PROTOCOLLO_10_confronto_definitivo.md` (committato prima). Codice:
`codice/esperimento_10.py`. Risultati: `esperimenti/E10_confronto.json`. Pagina: `app/confronto.html`.
Inflazione centrale 3,5% (stress 4,5%), deviazione P10.

## T2 — La Crescita è migliore dell'Equilibrata? **Non dimostrato (0 condizioni su 3).**

1. Permutazione appaiata a blocchi sul passato 2006–2026: p = 0,17 (serviva < 0,05).
2. Tipico e 1 su 20, Crescita contro Equilibrata: come il passato 461/351k contro 430/358k;
   prudente 352/271k contro 365/321k; pessimista 326/252k contro 350/311k. Peggio in due futuri su tre.
3. Calo oltre il 15%: <1% contro 4%; 8% contro 8%; 15% contro 9%. Peggio nel pessimista.

## T1 — Lo Sharpe passato è vero? (p < 0,05 e DSR > 0,95, N = 4.224 prove, SR0 annuo 0,25)

| | t | p permutazione | DSR | Esito |
|---|---|---|---|---|
| Tranquilla | 1,92 | 0,11 | 0,78 | non dimostrato |
| Equilibrata | 2,78 | 0,03 | 0,94 | non dimostrato (per poco) |
| Crescita | 4,44 | 0,001 | 1,00 | sì, ma pesi scelti su questi anni |
| S&P 500 | 3,35 | 0,001 | 0,98 | sì |

Le scelte con BTP sono penalizzate nella storia: BTP rinnovato a 10 anni, colpito dal 2022.

## Rimescolamento contro blocchi

Con i mesi rimescolati uno a uno il calo 1 su 20 scende (Equilibrata 14,5% → 11,1% nel
futuro come il passato): conferma che rompere le serie di mesi cattivi sottostima il rischio.
Il metodo di riferimento resta quello a blocchi.

## Errore dichiarato

Calmar e rendimento lordo della storia in E09 erano calcolati su 10 anni invece di 20
(registro P09). Corretti.
