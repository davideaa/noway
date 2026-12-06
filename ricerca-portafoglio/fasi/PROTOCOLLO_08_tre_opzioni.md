# Protocollo 08 — Le 3 opzioni finali, tre futuri, quanto è disponibile subito

Scritto e committato **prima** di eseguire `codice/esperimento_08.py`.

## Correzione dichiarata prima del test

Nei protocolli 05–07 il BTP "certo" valeva 366k e i pavimenti erano calcolati
reinvestendo le cedole al 4,68%. Quel reinvestimento **non è garantito**.

Il pavimento garantito si ricalcola senza reinvestimento:
- 1 € di BTP a scadenza = 1 + 10 × 4,68% × 0,875 − 10 × 0,2% di bollo = **1,3895**;
- per avere 300k servono 215,9k in BTP (86%); per 250k ne servono 179,9k (72%).

Nella simulazione le cedole incassate restano disponibili e rendono come la liquidità
dello scenario (2,6% lordo, 12,5% di tasse). Il BTP da solo, quindi, garantisce
**347k** (250k × 1,3895) e con le cedole in liquidità arriva a circa 359k: non 366k.

## Le tre opzioni

1. **Tranquilla:** pavimento 300k. BTP 10 anni 86%, il resto in Mondo 50%,
   Tecnologia 25%, Oro 25%.
2. **Equilibrata:** pavimento 250k. BTP 72%, il resto come sopra.
3. **Crescita (A):** Mondo 10, Tech 10, Oro 30, BTP 25, Liquidità 25, ribilanciato.

## I tre futuri (come li ha chiesti Davide)

Bootstrap a blocchi di 12 mesi, 10.000 percorsi di 10 anni, dai **mesi degli ultimi
20 anni** (ottobre 2006 – settembre 2026).

| | Azioni mondo | Tecnologia | Oro | BTP | Liquidità |
|---|---|---|---|---|---|
| **Base** = ultimi 20 anni | storico 9,3% | storico 17,3% | storico 11,0% | 4,68% (oggi) | 2,6% (oggi) |
| **Prudente** = peggio degli ultimi 20 | 6% | 6% | 4% | 4,68% | 2,6% |
| **Pessimista** = alla peggio | 4% | 4% | 2% | 4,68% | 2,6% |

BTP e liquidità sono ai tassi di oggi in tutti e tre: sono noti oggi, non vanno
indovinati.

- **Inflazione:** 2,5% all'anno per i valori "di oggi". Si riporta anche il 3,5%.
- **Prezzo del BTP prima della scadenza:** si rivaluta ogni mese con le variazioni
  storiche del rendimento del decennale italiano negli stessi mesi ricampionati,
  private della loro media.

## Misure

- Valore finale netto (5/25/50/75/95) sul conto e in euro di oggi; P(≥ 400k);
  P(perdere potere d'acquisto); P(sotto il BTP da solo).
- Ventaglio anno per anno.
- Calo massimo sulla carta (mediana, 1 su 20), P(> 15%).
- **Disponibilità agli anni 1, 3, 5 e 7:**
  - quanto si può prelevare **senza toccare il pavimento** (parte a rischio, al netto
    delle tasse);
  - quanto vale il BTP se lo si vende prima della scadenza (prezzo su 100: mediana,
    1 su 20, P(sotto 100)).
  - Per A: valore totale e P(sotto 250k).

Nessuna soglia nuova: si riporta tutto. La raccomandazione resta la Tranquilla, a
meno che i numeri la rovescino. In quel caso si dice.
