# Protocollo 11 — Ribilanciare o no la parte a rischio dell'Equilibrata, e anatomia del caso brutto

Scritto e committato **prima** di eseguire `codice/esperimento_11.py`.

## Perché

Davide propone: ribilanciare la parte a rischio solo nei primi anni, poi lasciarla
correre, perché quando il conto è cresciuto un calo lo riporta al massimo verso
250.000 € e lasciar correre potrebbe rendere di più. Finora (E08–E10) la parte a
rischio era simulata ricampionando i rendimenti mensili di un portafoglio già
ribilanciato sulla storia: pesi in pratica fissi. Per confrontare regole diverse
serve simulare **ogni strumento separatamente, percorso per percorso**.

## Il modello nuovo

Equilibrata, BTP al 4,28% tenuto a scadenza (73,8%, invariato). Parte a rischio
50% mondo, 25% tecnologia, 25% oro, simulata per strumento con gli stessi blocchi
di 12 mesi di E08 (seme 8, 10.000 percorsi). Costi: TER del modello (0,20%,
0,35%, 0,15%), bollo 0,2%, 0,10% su ogni euro scambiato. Tasse: 26% sul guadagno
realizzato quando si vende per ribilanciare (pagate subito, escono dal conto);
26% sul guadagno latente alla fine. Inflazione 3,5%.

## Le regole (4 prove)

- **R0 mai:** si compra all'inizio e non si tocca più.
- **R1 ogni anno** (quella usata finora): ogni dicembre si torna a 50/25/25.
- **R2 a bande:** si controlla ogni mese, si ribilancia solo se un peso si allontana
  di più di 5 punti dal suo obiettivo.
- **R3 di Davide:** ogni anno per i primi 3 anni, poi mai più.

## Misure

Valore finale netto (tipico, 1 su 20, 1 su 20 buono), probabilità di 400k e di
perdere potere d'acquisto, calo massimo (tipico e 1 su 20), probabilità che il
conto scenda **sotto 250.000 € dopo il terzo anno**, tasse pagate, peso finale
dell'oro e della tecnologia.

## Criterio, dichiarato ora

Una regola sostituisce R1 solo se, **in tutti e tre i futuri**:
1. caso tipico ≥ quello di R1;
2. caso brutto (1 su 20) ≥ quello di R1 meno 1%;
3. calo 1 su 20 ≤ quello di R1 più 1 punto;
4. probabilità di scendere sotto 250.000 € dopo il terzo anno ≤ quella di R1 più 1 punto.

## Anatomia del caso brutto (descrittivo)

Nei percorsi dell'Equilibrata (R1) con calo massimo oltre il 95° percentile: di
quanto è salito il rendimento del BTP fino al punto più basso, quanto ha perso il
BTP sulla carta, quanto la parte a rischio, dopo quanti mesi, e da quali anni
storici vengono i mesi peggiori.
