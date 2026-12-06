# Protocollo 09 — Tutte le statistiche delle tre scelte, cause dei cali, prevedibilità dai tassi

Scritto e committato **prima** di eseguire `codice/esperimento_09.py`.

## Parte A — Statistiche descrittive (nessuna ipotesi, nessuna decisione)

Per Tranquilla, Equilibrata, Crescita e S&P 500, nei tre futuri di E08 (stessi
dati, stessi pesi, bootstrap a blocchi di 12 mesi, seme 8, 10.000 percorsi) e
sulla storia vera ottobre 2006 – settembre 2026.

Il valore mensile usato è quello **sul conto prima delle tasse latenti** (BTP al
prezzo del giorno più cedole incassate; per la storia, BTP rinnovato a 10 anni
come in E08). Le misure:

- rendimento annuo netto a 10 anni (dopo tasse), volatilità annua;
- Sharpe (rendimento mensile in eccesso sulla liquidità dello scenario, annualizzato),
  Sortino, Calmar (rendimento annuo / calo massimo);
- profit factor mensile (somma dei mesi positivi / somma dei mesi negativi),
  % di mesi positivi, peggior mese, peggiori 12 mesi;
- calo massimo nei 10 anni: media, mediana, valore più frequente (classe da 1 punto),
  1 caso su 20;
- quante volte in 10 anni il conto scende del 5% e del 10% da un massimo
  (episodi distinti), durata media sotto il massimo.

## Parte B — Da cosa vengono i cali

Nei percorsi delle scelte con pavimento, al punto più basso del calo massimo, si
divide la perdita tra parte BTP e parte a rischio. Sulla storia vera si
elencano gli episodi oltre il 5% con il contributo di ciascuno strumento.

## Parte C — Si può prevedere qualcosa dai tassi? (4 ipotesi, dichiarate ora)

Dati mensili: BTP 10 anni (FRED IRLTLT01ITM156N), Bund 10 anni
(IRLTLT01DEM156N), tasso a 3 mesi tedesco (IR3TIB01DEM156N, interbancario),
rendimenti di BTP, Bund, azioni mondo e liquidità di `mensile_02`.
Orizzonte: rendimento dei 12 mesi successivi.

| | Segnale (noto a fine mese) | Cosa dovrebbe prevedere |
|---|---|---|
| H1 | pendenza: BTP 10a − tasso 3 mesi | extra-rendimento BTP su liquidità, 12 mesi dopo (segno +) |
| H2 | spread BTP − Bund | extra-rendimento BTP su Bund, 12 mesi dopo (segno +) |
| H3 | variazione del BTP 10a negli ultimi 12 mesi | extra-rendimento BTP su liquidità (segno libero) |
| H4 | pendenza tedesca: Bund 10a − tasso 3 mesi | extra-rendimento azioni mondo su liquidità (segno +) |

**Un segnale si considera utilizzabile solo se passa tutti e tre i criteri:**

1. in campione, pendenza della regressione con t di Newey-West (12 ritardi) **> 2,5**
   in valore assoluto (soglia alzata da 2 per le 4 prove);
2. fuori campione dal 2006 (finestra che si allarga, solo dati noti a ogni data):
   **R² fuori campione > 0** rispetto alla media storica (Campbell-Thompson);
3. una regola semplice (dentro lo strumento se la previsione dei 12 mesi è positiva,
   altrimenti liquidità; decisione ogni mese, costo 0,1% a cambio) migliora lo
   Sharpe fuori campione di **almeno 0,10** rispetto al tenere sempre.

Se un segnale passa, si dice anche quanto conta per le tre scelte: il BTP tenuto
a scadenza ha il rendimento bloccato il giorno dell'acquisto, quindi un segnale
sui prezzi servirebbe al massimo per scegliere quando comprare o vendere prima.

Conteggio delle prove: 4 nuove, oltre alle precedenti del progetto.
