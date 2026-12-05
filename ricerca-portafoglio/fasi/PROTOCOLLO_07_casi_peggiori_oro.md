# Protocollo 07 — Casi peggiori, confronto con il BTP "certo", oro al 30%

Scritto e committato **prima** di eseguire `codice/esperimento_07.py`.

## Domande di Davide

1. I numeri sono troppo ottimisti? Servono i casi brutti, non solo la mediana.
2. Il BTP dà circa 366k quasi certi; il portafoglio A dà 400k una volta su due. Dove
   arriva A **nella maggior parte dei casi**, e quante volte fa peggio del BTP?
3. L'oro al 30% è troppo? Come si comporta su 2, 3, 5 e 10 anni?

## Scenari di rendimento (dichiarati ora, sono ipotesi)

I rendimenti mensili 1991–2026 di ogni attività vengono spostati di una costante,
così che il composto annuo sia quello indicato. Volatilità, crolli e correlazioni
restano quelli storici.

| Attività | S1 storico | S2 prudente | S3 pessimista |
|---|---|---|---|
| Azioni mondo (AZ) | storico 9,0% | 6,0% | 4,0% |
| Tecnologia (INNOV) | storico 14,4% | 6,0% (nessun vantaggio) | 4,0% |
| Oro | storico 7,4% | 4,0% | 2,0% |
| BTP | 4,68% (oggi) | 4,68% | 4,68% |
| Liquidità | storico 2,6% | 2,6% | 2,6% |

S2 è vicino alle stime dei grandi gestori per le azioni (J.P. Morgan 2026: 6,7% per le
grandi aziende USA, in dollari) e all'oro come "inflazione + poco". S3 è un decennio
perso.

## Portafogli

- **A:** Mondo 10, Tech 10, Oro 30, BTP 25, Liq 25.
- **Mix di Davide:** Tech 20, Oro 20, BTP 25, Liq 35.
- **Equilibrato:** Mondo 30, Oro 20, BTP 25, Liq 25.
- **C:** tutto in BTP decennale tenuto a scadenza. Valore finale deterministico:
  250k × (1 + 4,68% × 0,875 − 0,2%)^10. Cedole reinvestite allo stesso tasso: ipotesi.
- **D "pavimento":** la parte in BTP a scadenza garantisce un minimo nominale; il resto
  va in Mondo 50, Tech 25, Oro 25 (ribilanciati, tasse 26%).
  - **D250:** pavimento 250k.
  - **D300:** pavimento 300k.

## Misure (bootstrap a blocchi di 12 mesi, 10.000 percorsi, 10 anni)

- Valore finale netto in € ai percentili 1, 5, 10, 25, 50, 75, 90, 95.
- P(< 250k), P(< 300k), **P(< valore di C)**, P(≥ 400k).
- Perdita massima, mediana e 95° percentile. Per D si calcola sul portafoglio
  intero, con il BTP valutato ai prezzi di mercato.

## Oro (descrittivo, nessuna soglia)

- **Dati:** oro mensile dal 1971 (prima il prezzo era fisso).
  - In euro nominali (marco tedesco convertito prima del 1999).
  - In dollari reali (CPI USA): la valuta e l'inflazione restano coerenti.
- **Finestre di 2, 3, 5 e 10 anni:** quota in perdita, peggiore, mediana, migliore.
- **Stesse misure** per il mercato azionario USA in euro, come confronto.
- **La caduta dal picco del 1980:** quanto, e quanti anni per recuperare.
