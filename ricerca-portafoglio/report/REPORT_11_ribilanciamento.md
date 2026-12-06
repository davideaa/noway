# Report 11 — Ribilanciare o no, e da dove viene il caso brutto

Protocollo: `fasi/PROTOCOLLO_11_ribilanciamento.md` (committato prima). Codice: `codice/esperimento_11.py`.
Risultati: `esperimenti/E11_ribilanciamento.json`. Equilibrata, BTP 4,28% (73,8%), inflazione 3,5%.

## Regole (valore finale netto: tipico / 1 su 20; calo 1 su 20; sotto 250k dopo il 3° anno; tasse pagate lungo la strada)

| | Come il passato | Prudente | Pessimista |
|---|---|---|---|
| R0 mai | 429k / 355k; 15,3%; 6,6%; 0 € | 358k / 315k; 16,7%; 15,3% | 343k / 306k; 17,2%; 19,1% |
| R1 ogni anno | 423k / 353k; 15,0%; 7,1%; 5.403 € | 358k / 316k; 16,6%; 15,6% | 343k / 306k; 17,2%; 19,2% |
| R2 bande 5 punti | 424k / 352k; 15,1%; 7,1%; 6.170 € | 359k / 315k; 16,7%; 15,6% | 344k / 305k; 17,2%; 19,4% |
| R3 3 anni poi mai | 425k / 354k; 15,1%; 7,1%; 737 € | 358k / 315k; 16,6%; 15,4% | 343k / 306k; 17,2%; 19,2% |

Criterio: **R2 lo passa** (in tutti i futuri ≥ R1 nel tipico, entro i margini negli altri); R0 e R3
falliscono la condizione 1 nei futuri prudente e pessimista per meno di 1.000 €.
Lettura onesta: **le differenze sono di 0–6.000 € su 400.000**, dentro il rumore. La parte a
rischio è solo il 26%: la regola di ribilanciamento conta poco. Non ribilanciare fa pagare
meno tasse lungo la strada ma lascia crescere l'oro fino a circa metà della parte a rischio
(1 caso su 20). Il modello a pesi fissi di E08 dà numeri vicini (417k/350k nel futuro come il passato).

## Anatomia del caso brutto (R1, futuro come il passato, 501 percorsi peggiori)

- Calo medio 16,8%: **11,6 punti dal BTP sulla carta**, 5,3 dalla parte a rischio.
- Il rendimento del BTP sale in mediana di **3,8 punti** (da 4,3% a circa 8%) in circa 16 mesi.
- Il punto più basso arriva in mediana dopo circa 2 anni.
- Mesi storici coinvolti: 2022 (56%), 2008 (19%), 2011 (6%), 2021, 2018.
- Il conto scende sotto 250.000 € almeno una volta nel 62–72% dei futuri (quasi sempre nei
  primi mesi o anni); dopo il terzo anno nel 7–19%.
