# Report 06 — Guardare solo gli anni recenti prevede meglio?

Protocollo: `fasi/PROTOCOLLO_06_finestre_recenti.md`. Dati: `esperimenti/E06_finestre.json`.

## A. Previsione del rendimento dei 10 anni dopo (USA, 66 date 1951–2016, 12 serie)

Errore medio (RMSE, punti % all'anno). Più basso è meglio.

| Serie | ultimi 5 anni | 10 | 15 | 20 | 25 | tutta la storia |
|---|---|---|---|---|---|---|
| Mercato USA | 9,3 | 8,5 | 8,3 | 7,7 | 7,1 | **5,7** |
| HiTec | 14,9 | 12,4 | 11,5 | 10,7 | 10,1 | **8,5** |

Le finestre recenti battono tutta la storia in **0 serie su 12, per ogni lunghezza**.
**Tesi non sostenuta** per i rendimenti. Le correlazioni tra passato e futuro sono
negative (da −0,05 a −0,8): dopo anni molto buoni sono venuti in media anni peggiori.
Avvertenza: i casi davvero indipendenti sono circa 7.

## B. Il vincitore continua a vincere?

| Finestra | Il settore migliore degli ultimi L anni batte il mercato nei 10 dopo |
|---|---|
| 5 anni | 44% delle volte (HiTec da vincitrice: 2 su 11, 18%) |
| 10 anni | 39% (HiTec: 5 su 10) |
| 20 anni | 45% (HiTec: 4 su 10) |

Peggio del lancio di una moneta.

## Esplorativo, non pre-registrato: il rischio

Per prevedere la **volatilità** dell'anno dopo, gli ultimi 1–5 anni sbagliano meno di
tutta la storia: mercato 5,9–6,1 contro 8,9; HiTec 7,6–8,5 contro 11,2.
Per il rischio la fotografia recente funziona, per il rendimento no.

## C. P(≥ 400k netti), usando solo i dati da un certo anno (BTP ai rendimenti di oggi)

| Dati dal | A (Mondo10 Tech10 Oro30 BTP25 Liq25) | Mix di Davide | Equilibrato |
|---|---|---|---|
| 1991 | 56% | 60% | 49% |
| 1995 | 59% | 60% | 51% |
| 2000 | 55% | 47% | 44% |
| 2005 | 76% | 73% | 64% |
| 2010 | 77% | 77% | 70% |

La risposta dipende dall'anno di partenza: dal 44% al 77%. Dal 2005 e dal 2010
mancano la bolla del 2000 (e dal 2010 anche il 2008). Il portafoglio A è il più
stabile, e dal 2000 batte il mix di Davide.
