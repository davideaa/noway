# Report 09 — Statistiche complete, cause dei cali, prevedibilità dai tassi

Protocollo: `fasi/PROTOCOLLO_09_statistiche_e_prevedibilita.md` (committato prima del test).
Codice: `codice/esperimento_09.py`. Risultati: `esperimenti/E09_statistiche.json`.
Nessuna deviazione dal protocollo.

## A. Statistiche (futuro "come gli ultimi 20 anni", valori tipici su 10.000 percorsi)

| | Tranquilla | Equilibrata | Crescita | S&P 500 |
|---|---|---|---|---|
| Rendimento annuo netto | 4,6% | 5,6% | 6,3% | 9,8% |
| Volatilità | 4,0% | 4,9% | 5,5% | 14,5% |
| Sharpe | 0,62 | 0,77 | 0,87 | 0,68 |
| Sortino | 0,94 | 1,21 | 1,54 | 1,07 |
| Profit factor mensile | 2,66 | 2,61 | 2,76 | 1,90 |
| Calo massimo: medio / più frequente / 1 su 20 | 7,7 / 4,5 / 15,2% | 8,2 / 5,5 / 14,5% | 6,5 / 5,5 / 10,7% | 27,6 / 19,5 / 46,0% |
| Cali >5% ogni 10 anni | 0,9 | 1,5 | 1,0 | 5,4 |
| Cali >10% ogni 10 anni | 0,2 | 0,3 | 0,1 | 3,4 |

Nel futuro prudente lo Sharpe scende a 0,36 / 0,38 / 0,31 / 0,30, nel pessimista a
0,29 / 0,26 / 0,14 / 0,17: con rendimenti bassi le scelte con pavimento tengono meglio.
La Crescita ha lo Sharpe migliore solo se il futuro somiglia agli ultimi 20 anni.

## B. Cause dei cali

- Equilibrata: nel calo più grande di ogni percorso, in media −3,3% dal BTP e −4,9% da
  azioni e oro; il BTP è la causa principale 41 volte su 100.
- Tranquilla: il BTP è la causa principale 89 volte su 100.
- Storia 2006–2026 (BTP rinnovato a 10 anni): episodi oltre il 5% nel 2008 (azioni),
  2011 (spread), 2015, 2018 (spread), 2020 (Covid), 2021–22 (rialzo dei tassi, −21%).
  Cinque su sei vengono soprattutto dal BTP, cioè sono cali "sulla carta".

## C. Prevedibilità (criteri: t NW > 2,5; R² fuori campione > 0; Sharpe regola ≥ tenere + 0,10)

| | t NW | R² fuori campione | Sharpe regola / tenere | Esito |
|---|---|---|---|---|
| H1 pendenza → BTP | 5,9 | 24% | 0,27 / 0,27 | non passa |
| H2 spread BTP−Bund → BTP vs Bund | 4,5 | 31% | 0,26 / 0,27 | non passa |
| H3 variazione 12 mesi → BTP | 0,4 | negativo | 0,27 / 0,27 | non passa |
| H4 pendenza tedesca → azioni | 1,6 | negativo | 0,79 / 0,63 | non passa |

Lettura: H1 e H2 prevedono **quanto** renderà il BTP (il rendimento di partenza è il
miglior stimatore del rendimento futuro), ma non danno una regola di entrata/uscita
che guadagni. Le t sono gonfiate da segnali molto persistenti e finestre sovrapposte
(distorsione di Stambaugh): per questo conta il fuori campione. H4 migliora lo Sharpe
evitando il 2008, ma è un solo episodio e fallisce gli altri due criteri.
Per la scelta Equilibrata non cambia nulla: il BTP tenuto a scadenza incassa già il
rendimento di oggi.
