# Idea da testare su BTC: compressione delle candele → esplosione

Annotata il 3 dicembre 2026, **prima di qualsiasi test**. È un'idea di
Davide, non ancora formalizzata: le regole precise si decidono nella chat
dedicata, e vanno scritte qui **prima** di guardare i risultati (regola 1
di CLAUDE.md).

## L'idea, con le parole di Davide

- Per un certo numero di giorni il **volume resta nella media** (non crolla),
  ma le **candele si comprimono**: l'ampiezza (massimo − minimo) diventa
  piccola.
- Dopo la compressione arriva una **candela esplosiva** in una direzione o
  nell'altra.
- Si entra **in quella direzione**, probabilmente con un ordine stop. Come
  e dove mettere lo stop è da decidere.

## Domande da chiudere prima del test

1. **Compressione:** come si misura? Range medio degli ultimi N giorni
   rispetto a un periodo più lungo, ATR corto/ATR lungo, ampiezza delle
   bande di Bollinger? Quanti giorni (N)?
2. **Volume "nella media":** volume degli ultimi N giorni entro una fascia
   attorno alla media lunga. Quale fascia?
3. **Candela esplosiva:** range della candela maggiore di X volte il range
   medio compresso? Chiusura vicino all'estremo?
4. **Direzione:** si seguono entrambe le direzioni o solo i rialzi?
5. **Ingresso:** ordine stop sopra/sotto il massimo/minimo della candela
   esplosiva, oppure a mercato alla chiusura?
6. **Stop e uscita:** stop dall'altra parte della candela esplosiva o della
   zona di compressione? Uscita a multiplo di R, a tempo o trailing?
7. **Timeframe:** giornaliero (come detto), da confrontare con H4.

## Come si misura (stesso metodo del progetto oro)

- Risultati in multipli di R; t = somma(R) / (dev. std × √n).
- Dati in campione e fuori campione separati **prima** di ottimizzare.
- Cercare un plateau, non un picco; estendere la griglia se l'ottimo è sul
  bordo.
- Benchmark: stesso numero di ingressi casuali (vedi
  `mt5/GoldRandomNull.mq5`), per capire se la compressione aggiunge
  qualcosa rispetto al caso.

## Esempio reale: 3 dicembre 2026 (aggiunto lo stesso giorno, prima di testare)

**Grafico BTCUSD giornaliero (screenshot TradingView di Davide).**
- Dopo il crollo di novembre, da metà novembre a inizio dicembre circa 15
  candele **compresse tra ~57.000 e ~62.000**, con corpi piccoli e ombre.
- Supporto evidenziato a **~54.000** (linea azzurra), media EMA 35 in discesa
  sopra il prezzo: tendenza di fondo ribassista.
- **3 dicembre: candela esplosiva ribassista −10,45%** (da ~58.900 a
  52.710, minimo intraday ~51.000), che rompe la compressione e il supporto.
  Causa: notizia su AI e crittografia post-quantistica.
- È esattamente il caso descritto sopra: compressione → candela di
  espansione nella direzione della tendenza.

**Operazioni di un trader quantitativo (storia Instagram, non verificabile).**

| Chiusura (ora server) | Lotti | Ingresso → uscita | Punti | Profitto |
|---|---|---|---|---|
| 04:47 | 2,69 sell | 58.743 → 58.698 | 45 | 121,50 |
| 05:25 | 2,69 sell | 57.822 → 57.775 | 48 | 128,36 |
| 05:27 | 2,69 sell | 57.688 → 57.675 | 13 | 34,37 |
| 05:29 | 2,69 sell | 57.675 → 57.371 | 304 | 817,81 |
| 10:18 | 2,70 sell | **59.023 → 53.604** | **5.419** | **14.630,87** |

Profitto totale 15.732,91 (swap −348, commissioni −229). Profitto ≈ punti ×
lotti, cioè circa 1 $ a punto per lotto.

Lettura (ipotesi, non certezze):
- Sono **tutte vendite**, quindi la strategia ha seguito la direzione della
  rottura.
- Le prime 4 chiudono dopo pochi minuti con 13–304 punti: probabilmente
  **stop spostato a pareggio (o trailing stretto)** che è scattato, oppure
  ingressi multipli in scala. Non è possibile capirlo dallo screenshot.
- L'ultima è entrata più in alto (**59.023**, forse il giorno prima, vicino
  al massimo della compressione) e ha chiuso a **53.604**, appena sotto il
  supporto dei 54.000. Il target potrebbe essere un **multiplo
  dell'ampiezza della compressione** (range ~5.000 → 5.419 punti, quasi 1:1)
  o il **supporto a 54.000** rotto. Da verificare nel test.
- Attenzione: è uno screenshot promozionale. Si vedono solo le operazioni
  vincenti di un giorno; non si vedono perdite, drawdown né quante volte il
  segnale ha fallito (bias di sopravvivenza).

## Varianti da confrontare nel test (proposta di Claude)

1. **Giornaliero puro:** dopo N candele compresse, ingresso con ordine stop
   oltre il massimo/minimo della zona di compressione. Stop dall'altra parte
   della zona. Target = 1× l'ampiezza della zona (come l'ultima operazione).
2. **Compressione su D1, ingresso su H1/H4:** la compressione si misura sul
   giornaliero, ma l'ingresso scatta alla rottura intraday (è probabilmente
   quello che ha fatto il trader: chiusure alle 5 e alle 10 del mattino).
3. **Filtro di tendenza:** entrare solo nella direzione della EMA 35
   (il 3 dicembre la rottura era a favore della tendenza). Da confrontare
   con la versione senza filtro.
4. **Uscita:** target fisso a 1× ampiezza vs pareggio dopo +0,5× ampiezza
   vs trailing. Le prime 4 operazioni fanno pensare a un pareggio.

Rischio principale: entrare **dopo** la candela esplosiva vuol dire spesso
comprare/vendere alla fine del movimento. Per questo l'ingresso con ordine
stop sulla rottura (variante 1 e 2) va confrontato con l'ingresso alla
chiusura della candela.
