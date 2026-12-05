# Deviazioni dal protocollo

Ogni scostamento dal protocollo scritto prima, con il motivo. Le deviazioni si registrano **prima** di vedere l'esito della modifica.

## Protocollo 01

1. **Griglia dell'oro estesa a 20, 25, 30%** (2026-12-05, dopo la prima esecuzione, prima di vedere l'estensione).
   Motivo: in tutte le scelte l'oro cadeva al 15%, cioè al bordo della griglia. È la regola del progetto: un ottimo sul bordo significa che la griglia era sbagliata e va estesa.
   La prima esecuzione (784 tentativi) resta salvata in `esperimenti/E01_*`; l'estensione va in `esperimenti/E01b_*`.
   I tentativi totali salgono e vanno contati tutti.
2. **Bootstrap sulla serie dei rendimenti del portafoglio**, non sui rendimenti congiunti delle attività.
   Per i portafogli statici è quasi equivalente. Per le regole dinamiche è un'approssimazione, perché la dipendenza dal percorso conta solo dentro i blocchi di 12 mesi.
3. **Liquidità tassata al 12,5%**, come BOT o ETF monetari su titoli di Stato. Il protocollo non la specificava.
4. **Primo acquisto senza costo di negoziazione**: lo 0,10% una tantum non è addebitato. Effetto inferiore allo 0,01% annuo.
5. **Rendimenti BUND e BTP calcolati da medie mensili.** Verifica: il BUND sintetico perde il 20,4% nel 2022 con drawdown del 25%, in linea con il crollo reale del Bund a 10 anni. Lo smussamento è piccolo.

## Protocollo 02

1. **Griglia estesa: oro fino al 50%, INNOV fino al 30%** (2026-12-05, dopo la prima esecuzione e prima di vedere l'estensione).
   Motivo: nella prima esecuzione (1.029 portafogli) la scelta "limite 15%" aveva ORO al 30% e INNOV al 10%, entrambi sul bordo.
   È la regola del progetto: un ottimo sul bordo vuol dire che la griglia era sbagliata e va estesa.
   La prima esecuzione resta in `esperimenti/E02_ruoli_risultati.json`, l'estesa va in `E02b_*`.
   **Avvertenza dichiarata ora:** oro e tecnologia USA sono i due vincitori noti del periodo. Estendere la griglia verso di loro aumenta il rischio di senno di poi.
   Per questo il giudizio vero lo dà il walk-forward (scelte fatte solo con il passato), non la scelta sull'intero periodo.
2. **La finestra di 30 anni non è mai calcolabile:** al 2021-01 mancano 3 mesi di storia (i dati partono dal 1991-04).
   Lo stesso vale per i 20 anni al 2011-01 e per i 10 anni al 2001-01.
   Non si accorcia la regola: queste finestre si dichiarano non calcolabili.
