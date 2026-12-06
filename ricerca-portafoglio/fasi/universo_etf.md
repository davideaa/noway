# Universo investibile (Fase 2) e look-through (Fase 3, prima occhiata)

Data di lavoro: 2026-12-05. Fonte unica per tutti i dati: pagine justETF (`https://www.justetf.com/en/etf-profile.html?isin=<ISIN>`), lette il 2026-12-05.
**Limite dichiarato:** justETF e una fonte secondaria. Le pagine emittente (ishares.com, vanguard, ecc.) e Borsa Italiana NON sono state consultate per i singoli fondi. Nessun AUM riporta una data di riferimento sulla pagina: "data AUM = non verificato". Tutte le righe sono quindi "parziale" (verificato = parziale). Prima di investire: confrontare TER/AUM con KID e sito emittente.
Ticker Borsa Italiana = ticker della quotazione in EUR indicata da justETF (non confermato su borsaitaliana.it).

## 1. Mappa per categoria

| Cat. | Nome | ISIN | Ticker BIt | TER % | Replica | Distr. | Hedge | AUM mln EUR | Lancio | Dom. | Indice |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | iShares Core MSCI World (Acc) | IE00B4L5Y983 | SWDA | 0,20 | Fisica (campion. ott.) | Acc | No | 130.934 | 2009-09-25 | IE | MSCI World |
| 1 | Xtrackers MSCI World 1C | IE00BJ0KDQ92 | XDWD | 0,12 | Fisica (campion. ott.) | Acc | No | 22.290 | 2014-07-22 | IE | MSCI World |
| 2 | Vanguard FTSE All-World (Acc) | IE00BK5BQT80 | VWCE | 0,14 | Fisica (campion. ott.) | Acc | No | 60.155 | 2019-07-23 | IE | FTSE All-World |
| 2 | SPDR MSCI ACWI IMI (Acc) | IE00B3YLTY66 | IMIE | 0,17 | Fisica (campion. ott.) | Acc | No | 9.264 | 2011-05-13 | IE | MSCI ACWI IMI |
| 3 | iShares Edge MSCI World Min Vol (Acc) | IE00B8FHGS14 | MVOL | 0,30 | Fisica (campion. ott.) | Acc | No | 2.631 | 2012-11-30 | IE | MSCI World Min Vol |
| 3 | Invesco MSCI World Equal Weight (Acc) | IE000OEF25S1 | MWEQ | 0,20 | Fisica (campion. ott.) | Acc | No | 2.237 | **2024-09-04** | IE | MSCI World Equal Weighted |
| 4 | iShares Core Euro Government Bond (Dist) | IE00B4WXJJ64 | SEGA | 0,07 | Fisica (campion.) | Dist sem. | No (EUR) | 5.803 | 2009-04-17 | IE | Bloomberg Euro Treasury Bond |
| 4 | Xtrackers II Eurozone Govt Bond 1C | LU0290355717 | XGLE | 0,07 | Fisica (campion.) | Acc | No (EUR) | 2.245 | 2007-05-22 | LU | iBoxx EUR Sovereigns Eurozone |
| 5 | iShares Euro Govt Bond 1-3yr (Dist) | IE00B14X4Q57 | IBGS | 0,10 | Fisica (campion.) | Dist sem. | No (EUR) | 1.727 | 2006-06-05 | IE | Bloomberg Euro Govt Bond 1-3 |
| 5 | Xtrackers Eurozone Govt Bond 1-3 1C | LU0290356871 | X13E | 0,10 | Fisica (campion.) | Acc | No (EUR) | 3.527 | 2007-05-25 | LU | iBoxx EUR Eurozone 1-3 |
| 6 | Xtrackers II EUR Overnight Rate Swap 1C | LU0290358497 | XEON | 0,10 | **Sintetica** (swap) | Acc | No (EUR) | 24.181 | 2007-05-25 | LU | Solactive €STR +8.5 Daily (come da justETF; nome da riverificare) |
| 6 | Amundi EUR Overnight Return Acc (ex Lyxor Smart Overnight Return) | FR0010510800 | LEONIA | 0,10 | **Sintetica** (swap) | Acc | No (EUR) | 3.309 | 2007-09-13 | FR | Solactive Euro Overnight Return |
| 7 | iShares Euro Inflation Linked Govt Bond | IE00B0M62X26 | IBCI | 0,09 | Fisica (campion.) | Acc | No (EUR) | 1.814 | 2005-11-18 | IE | Bloomberg Euro Govt Inflation-Linked |
| 7 | Xtrackers Eurozone Inflation-Linked Bond 1C | LU0290358224 | XEIN | 0,15 | Fisica (campion.) | Acc | No (EUR) | 387 | 2007-06-08 | LU | Bloomberg Euro Govt Infl.-Linked (come da justETF; non verificato) |
| 8 | Invesco Physical Gold ETC | IE00B579F325 | SGLD | 0,12 | Fisica (oro) | Acc | No (USD) | 24.649 | 2009-06-25 | IE | Oro |
| 8 | iShares Physical Gold ETC | IE00B4ND3602 | SGLN | 0,12 | Fisica (oro) | Acc | No (USD) | 32.255 | 2011-04-08 | IE | Oro |
| 8 | Xtrackers Physical Gold ETC (EUR) | DE000A1E0HR8 | XAD5 | 0,25 | Fisica (oro) | Acc | classe EUR; dettaglio non verificato | 2.193 | 2010-08-27 | Jersey | Oro |
| 9 | iShares Core Global Aggregate EUR Hedged (Acc) | IE00BDBRDM35 | AGGH | 0,10 | Fisica (campion.) | Acc | Si (EUR) | 2.788 | **2017-11-21** | IE | Bloomberg Global Agg (EUR Hedged) |
| 9 | Vanguard Global Aggregate EUR Hedged Acc | IE00BG47KH54 | VAGF | 0,08 | Fisica (campion.) | Acc | Si (EUR) | 2.421 | **2019-06-18** | IE | Bloomberg Global Agg Float Adj. (EUR Hedged) |

Tutti i dati: pagina justETF dell'ISIN, 2026-12-05. Tutti elencati con quotazione su Borsa Italiana secondo justETF (quotato_borsa_it = si; non confermato su borsaitaliana.it). Tutti accessibili da Fineco in linea di principio, ma la disponibilita su Fineco non e stata verificata.

## 2. Note sulla storia reale (data di lancio)

- Storia lunga (>= 15 anni, lancio ante 2011): categorie 4, 5, 6, 7 (2005-2009), SGLD (2009), SWDA (2009).
- Storia corta: Invesco World Equal Weight (set 2024, circa 2 anni: inutilizzabile per statistiche); Vanguard FTSE All-World (lug 2019, circa 7 anni); Global Aggregate EUR Hedged (nov 2017 / giu 2019, circa 7-9 anni).
- Per backtest piu lunghi vanno usati gli indici sottostanti (serie MSCI/FTSE/Bloomberg), non l'ETF: da fare in fase dati, con avvertenza che la serie indice non include costi e tracking.
- Nota categoria 3: "equal weight" vero ha solo 2 anni di vita; iShares MSCI World Mid-Cap Equal Weight (IE00BP3QZD73, IWSZ, TER 0,30%, lancio 2014-10-03, AUM 431 mln) NON e equivalente (solo mid cap) e non e inserito nel CSV.
- Categoria 6: replica sintetica (swap) = rischio di controparte, da valutare. Amundi: nome attuale "Amundi EUR Overnight Return" secondo justETF; il ticker/nome "Lyxor Smart Overnight Return" citato nella richiesta e il vecchio nome (corrispondenza ISIN confermata da justETF).
- Oro: ETC non e UCITS ETF (e un titolo di debito garantito dall'oro fisico): trattamento fiscale italiano diverso dagli ETF, da verificare in fase fiscale. Non verificato qui.

## 3. Look-through (Fase 3)

Fonte: justETF, pagine IE00B4L5Y983 (SWDA) e IE00BK5BQT80 (VWCE), lette 2026-12-05. Date di riferimento riportate dalla pagina.

### 3.1 MSCI World (iShares SWDA) - dati al 2026-10-30 (1.247 titoli)

| # | Titolo | Peso % |
|---|---|---|
| 1 | Apple | 5,62 |
| 2 | NVIDIA | 5,23 |
| 3 | Microsoft | 4,09 |
| 4 | Amazon | 2,59 |
| 5 | Alphabet A | 1,82 |
| 6 | Broadcom | 1,64 |
| 7 | Meta Platforms | 1,50 |
| 8 | Alphabet C | 1,45 |
| 9 | Tesla | 1,27 |
| 10 | Eli Lilly | 1,26 |

Paesi (2026-10-30): USA 70,50; Giappone 5,70; Regno Unito 3,72; Canada 3,40; (altri 16,68). Si noti che justETF mostra solo 4 paesi nominati piu "Altri": i 5 principali non sono completi.
Settori (2026-10-30): Tecnologia 34,92; Finanza 17,62; Sanita 9,90; Industria 9,12; (altri 28,44).

Calcolo top 10: 5,62 + 5,23 + 4,09 + 2,59 + 1,82 + 1,64 + 1,50 + 1,45 + 1,27 + 1,26 = **26,47%** (coincide con il totale riportato da justETF).
Apple + NVIDIA + Microsoft = 5,62 + 5,23 + 4,09 = **14,94%**. Alphabet (A+C) = 1,82 + 1,45 = 3,27% (una sola societa; sale a 4a-5a posizione combinata).
USA = 70,50%. Tutti i 10 titoli principali sono USA, quindi USA fuori dai top 10 = 70,50 - 26,47 = 44,03%.

### 3.2 FTSE All-World (Vanguard VWCE) - holdings (data non riportata sulla pagina), paesi e settori al 2026-10-31 (3.559 titoli)

| # | Titolo | Peso % |
|---|---|---|
| 1 | Apple | 4,74 |
| 2 | NVIDIA | 4,55 |
| 3 | Microsoft | 3,69 |
| 4 | Amazon | 2,22 |
| 5 | TSMC | 1,68 |
| 6 | Alphabet A | 1,58 |
| 7 | Broadcom | 1,44 |
| 8 | Meta Platforms | 1,29 |
| 9 | Alphabet C | 1,23 |
| 10 | Tesla | 1,11 |

Paesi (2026-10-31): USA 60,35; Giappone 5,87; Regno Unito 3,28; Taiwan 3,28; (altri 27,22).
Settori (2026-10-31): Tecnologia 35,26; Finanza 18,19; Sanita 8,85; Industria 8,73; (altri 28,97).

Calcolo top 10: 4,74 + 4,55 + 3,69 + 2,22 + 1,68 + 1,58 + 1,44 + 1,29 + 1,23 + 1,11 = **23,53%** (coincide con justETF).
Apple + NVIDIA + Microsoft = 4,74 + 4,55 + 3,69 = **12,98%**.
USA = 60,35%. Top 10 USA = 23,53 - 1,68 (TSMC, Taiwan) = 21,85%; USA fuori dai top 10 = 60,35 - 21,85 = 38,50%.

### 3.3 Concentrazione e lettura

| Metrica | MSCI World | FTSE All-World |
|---|---|---|
| Top 10 | 26,47% | 23,53% |
| Primi 3 (AAPL, NVDA, MSFT) | 14,94% | 12,98% |
| USA | 70,50% | 60,35% |
| Tecnologia | 34,92% | 35,26% |
| N. titoli | 1.247 | 3.559 |

- Indici ampi per numero di titoli ma concentrati per peso: circa un quarto del patrimonio in 10 societa, quasi tutte USA tech/comunicazione; circa il 15% (World) o 13% (All-World) in tre sole societa.
- Due fondi sopra si sovrappongono quasi del tutto: tenere SWDA + VWCE insieme non diversifica (stessi titoli di testa). Differenza principale: All-World ha circa 10 punti in meno di USA (emergenti + small cap).
- Differenze di date (30 vs 31 ottobre) e di fonte (justETF, non scheda emittente) rendono i confronti indicativi.

## 4. Da verificare prima della fase successiva

1. TER, AUM (con data) e holdings sul sito emittente / KID (nessun AUM ha data).
2. Ticker e quotazione su borsaitaliana.it e disponibilita su Fineco.
3. Nome esatto indice XEON e XEIN.
4. Trattamento fiscale ETC oro (Italia) e ETF con replica sintetica.
5. Date holdings VWCE (non riportata).
