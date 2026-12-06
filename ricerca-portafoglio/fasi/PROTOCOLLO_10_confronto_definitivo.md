# Protocollo 10 — Confronto definitivo: Tranquilla, Equilibrata, Crescita, S&P 500

Scritto e committato **prima** di eseguire `codice/esperimento_10.py`.
Domanda di Davide: "la Crescita è la migliore?". Inflazione centrale **3,5%** (sua
richiesta, sopra la media storica italiana), stress **4,5%**.

## Cosa si misura (descrittivo)

Per le quattro scelte, nei tre futuri di E08 e sulla storia vera 2006–2026:
rendimento netto annuo (geometrico) e medio aritmetico, mediana e percentili del
valore finale, volatilità, Sharpe, Sortino, Calmar, profit factor, calo massimo
(medio, più frequente, 1 su 20), tempo sotto il massimo, durata delle discese,
distribuzione del valore finale e del calo massimo.

Tre modi di simulare, sugli stessi mesi 2006–2026:
1. **bootstrap a blocchi di 12 mesi** (quello usato finora);
2. **rimescolamento** dei singoli mesi (rompe le serie di mesi cattivi: ci si aspetta
   che sottostimi i cali);
3. la **storia vera**, un solo percorso.

## Test con soglia dichiarata

**T1 — lo Sharpe storico è vero o fortuna?** Per ogni scelta, sulla storia 2006–2026:
t dell'extra-rendimento mensile sulla liquidità; p del test di permutazione a
segni rovesciati a blocchi di 12 mesi (20.000 permutazioni); Deflated Sharpe con
N = 4.224 prove (3.086 di E02b + 1.138 di E05) e varianza degli Sharpe di E02b.
"Sharpe dimostrato" solo se **p < 0,05 e DSR > 0,95**.

**T2 — la Crescita è migliore dell'Equilibrata?** Si dice "sì" solo se tutte e tre:
1. test di permutazione appaiato (differenza mensile Crescita − Equilibrata, segni
   rovesciati a blocchi di 12) con **p < 0,05** sulla storia;
2. Crescita ≥ Equilibrata nel caso tipico **e** nel caso 1 su 20 in **tutti e tre** i futuri;
3. probabilità di calo oltre il 15% della Crescita ≤ quella dell'Equilibrata in tutti e tre i futuri.

Altrimenti la risposta è "non dimostrato", qualunque cosa dica la storia.

## Dichiarazione sulla Crescita, fatta ora

La Crescita (A: mondo 10, tecnologia 10, oro 30, BTP 25, liquidità 25) **è stata
scelta da una griglia di 1.138 combinazioni** (E05) usando la storia 1991–2026, che
contiene gli anni 2006–2026. I suoi numeri storici sono quindi in parte "in campione".
L'Equilibrata invece ha la quota BTP calcolata dal tasso di oggi e la parte a
rischio 50/25/25 fissata a priori. Il confronto storico favorisce la Crescita per
costruzione: è il motivo per cui T2 chiede anche i futuri prudente e pessimista.
