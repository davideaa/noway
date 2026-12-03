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
