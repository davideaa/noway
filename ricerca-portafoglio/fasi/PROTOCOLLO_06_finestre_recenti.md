# Protocollo 06 — Guardare solo gli anni recenti prevede meglio?

Scritto e committato **prima** di eseguire `codice/esperimento_06.py`.

## La tesi (di Davide)

Il mondo e la tecnologia cambiano. Per le proiezioni conviene guardare gli anni
recenti (per esempio dal 2000), con una finestra mobile sempre aggiornata, invece
di tutta la storia.

## A. Test di previsione (USA 1926–2026, rendimenti reali in dollari)

- **Serie (12):** le 10 industrie di French, il mercato USA intero, HiTec equal weight.
- **Date di decisione:** ogni fine anno dal 1951 al 2016. Dal 1951 esistono 25 anni di
  storia; fino al 2016 si conoscono i 10 anni dopo.
- **Previsione del rendimento reale annuo dei 10 anni successivi**, con:
  - la media composta degli ultimi L anni, L = 5, 10, 15, 20, 25;
  - tutta la storia disponibile fino a quella data (dal 1926).
- **Misure:** errore quadratico medio (RMSE) per serie e per metodo; correlazione tra
  previsione e realtà.
- **Criterio:** la finestra di L anni è "più affidabile" se il suo RMSE è minore di
  quello di tutta la storia in **almeno 8 serie su 12 e anche sul mercato**.
  Avvertenza: le finestre di 10 anni si sovrappongono, quindi i casi davvero
  indipendenti sono circa 7.

## B. Chi ha vinto continua a vincere?

A ogni data si prende l'industria migliore degli ultimi L anni (L = 5, 10, 20).
Si misura in quale quota di date batte il mercato nei 10 anni dopo. Il caso puro
sarebbe circa 50%. Si riporta lo stesso per HiTec da sola.

## C. I portafogli con solo i dati recenti

Bootstrap come nel protocollo 05 (blocchi di 12 mesi, 5.000 percorsi, BTP ai
rendimenti di oggi), usando solo i mesi dal 1991, 1995, 2000, 2005 o 2010 in poi.
- **Portafogli:**
  - A (Mondo 10, Tech 10, Oro 30, BTP 25, Liq 25);
  - mix di Davide (Tech 20, Oro 20, BTP 25, Liq 35);
  - equilibrato (Mondo 30, Oro 20, BTP 25, Liq 25).
- **Misure:** P(≥ 400k netti), mediana, caso brutto (5%), P(perdita > 15%).
- Nessuna soglia: si mostra quanto la risposta dipende dall'anno scelto come
  partenza.
