# Protocollo 04 — Il mix di Davide e la tesi "tecnologia USA"

Scritto e committato **prima** di eseguire `codice/esperimento_04.py`.

## La tesi da testare (di Davide, presa sul serio)

1. Negli ultimi 30–40 anni la crescita è venuta dagli USA e dalla tecnologia.
2. La tecnologia è il futuro: anche se l'AI fosse una bolla, prima o poi si riprende.
3. Meglio la tecnologia "di settore", magari equal weight, che il Nasdaq dominato
   dai primi titoli.
4. In 5 anni non ci si aspetta di avere meno soldi di oggi; tra 5 anni si può
   ribilanciare.

## Portafogli

- **M0 (mix di Davide):** INNOV 20, ORO 20, BTP 25, LIQ 35. INNOV = settore HiTec
  USA di Kenneth French, pesato per capitalizzazione, in euro.
- **M0-EW:** come M0 ma con HiTec **equal weight** (French). Avvertenza dichiarata:
  l'equal weight di French pesa allo stesso modo anche le microcap, non è un
  indice investibile; è un limite superiore ottimista.
- **M1 (correzione proposta nel messaggio precedente):** AZ 15, INNOV 10, ORO 20,
  BTP 30, LIQ 25.
- **Riferimento:** 15% equilibrato (AZ 30, BTP 25, LIQ 25, ORO 20).

Costi, tasse e ribilanciamento annuale come nel protocollo 01.

## Cosa si misura

**A. Storia 1991–2026** (lordo senza costi e tasse; netto; netto reale):
rendimento composto, volatilità, Sharpe, Sortino, perdita massima, CVaR 5% mensile,
Ulcer index, mesi sott'acqua più lunghi, peggiori 12 mesi, peggiori 5 anni reali.

**B. Bootstrap 10 anni**, blocchi di 12 mesi, 10.000 percorsi, 250.000 € iniziali:
percentili 5/25/50/75/95 del valore finale lordo, netto di tasse e reale;
P(finale < 250k nominale), P(perdita reale), **P(valore al 5° anno < 250k)**,
P(perdita massima > 15% entro 10 anni), mediana e 95° percentile della perdita massima.

**C. Sensibilità "e se la tecnologia non battesse più il mondo"**: i rendimenti mensili
di INNOV vengono spostati di una costante perché il loro rendimento composto sia
uguale a quello di AZ sul periodo (stessa volatilità e stessi crolli, senza il
vantaggio passato). Anche metà vantaggio. Si ripete B.

**D. La tesi tecnologia sulla storia lunga USA, 1926–2026, in dollari reali**
(CPI USA): HiTec pesato e HiTec equal weight contro il mercato USA intero
(ricostruito pesando le 10 industrie con numero di imprese × dimensione media).
Si misurano: quota delle finestre di 10 anni in cui HiTec batte il mercato;
quota delle finestre di 10 anni con perdita reale; perdita massima e mesi per
recuperarla; peggior partenza (10 anni) per ciascuno.

**E. Partenze storiche del mix M0**: per ogni mese di partenza possibile, risultato a
5 e 10 anni; quota delle partenze con meno soldi dopo 5 anni (nominale e reale).

**F. Inflazione**: media aritmetica, geometrica, mediana annua; rendimento reale
con la formula di Fisher (1+n)/(1+i)−1.

## Criteri (gli stessi del protocollo 02)

**Compatibile** con l'obiettivo di tuo padre: perdita massima storica ≤ 15% **e**
P(perdita > 15% in 10 anni) ≤ 10%.

La tesi 4 ("tra 5 anni non meno soldi") si considera **sostenuta** se la quota di
partenze storiche con meno soldi nominali dopo 5 anni è ≤ 5% **e** la P bootstrap
del 5° anno sotto 250k è ≤ 5%.

Le tesi 1–3 non hanno una soglia: si riporta tutto, comunque vada.
