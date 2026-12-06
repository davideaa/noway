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
3. **Errore corretto: inflazione mancante** (2026-12-05).
   Eurostat ha spostato i dati 2026 nel nuovo dataset `prc_hicp_minr`, quindi da gennaio a settembre 2026 mancavano 9 mesi; mancava anche gennaio 1996.
   Il codice li trattava come inflazione zero: i rendimenti reali del report 02 erano leggermente gonfiati.
   Corretto in `dati_02.py`. E02b ed E03 sono stati rieseguiti: i rendimenti nominali non cambiano, cambiano solo quelli reali.

## Protocollo 03

1. **Buchi nei dati USA riempiti** (2026-12-05, scoperti costruendo l'app):
   - il tasso a 3 mesi USA manca a 2011-11 e a 2020-05 → si usa il valore del mese prima;
   - il CPI USA di ottobre 2025 non è stato pubblicato (chiusura del governo federale) → interpolato in scala logaritmica.
   E03 è stato rieseguito: l'esito non cambia (ruolo non svolto, ILB non adottato).
2. **Deflated Sharpe: esclusi i portafogli quasi tutti liquidità** dal calcolo della dispersione delle prove (volatilità dell'extra-rendimento sotto lo 0,1% al mese).
   Il loro Sharpe è numericamente enorme ma non ha senso, e falsava la soglia. Il numero delle prove N resta quello dei portafogli usati, dichiarato nell'app.

## P05 — deviazioni dal protocollo 05 (scritte dopo il primo giro, prima del secondo)

1. **Griglia dell'oro estesa a 50 e 60%.** Il miglior portafoglio compatibile del
   primo giro aveva ORO 40%, sul bordo della griglia: per la regola del plateau la
   griglia si estende.
2. **Aggiunto lo scenario "BTP ai rendimenti di oggi".** Nella storia 1991–2026 il
   BTP decennale sintetico rende 6,9% all'anno, perché nel 1991 i tassi partivano dal
   12–13% e poi sono scesi. Il rendimento di oggi è 4,68% (FRED, ottobre 2026). Nello
   scenario i rendimenti mensili del BTP si spostano di una costante, così che il
   composto sia 4,68%: stessa volatilità, senza il regalo del calo dei tassi.
   La liquidità non si corregge: storico 2,6%, Euribor 3 mesi di oggi 2,6–2,8%.
   Le azioni e l'oro restano storici, e anche questo è un limite (più ottimista).
3. Il risultato principale del primo giro resta riportato: nessun portafoglio
   compatibile arriva all'80%; il massimo è il 68,9%.

## P07 — deviazione dal protocollo 07 (dopo il primo giro)

La perdita massima dei portafogli D era calcolata con il BTP sintetico a scadenza
costante di 10 anni, ribilanciato ogni anno. Ma in D il BTP viene **tenuto fino a
scadenza**: la sua durata scende da 10 a 0 anni e oscilla sempre meno, quindi il
calcolo esagera. Si aggiunge una misura:
- il BTP comprato oggi (cedola 4,68%, 10 anni) si rivaluta ogni mese con il
  rendimento di quel momento;
- il rendimento si muove con le variazioni mensili storiche del decennale italiano
  1991–2026, ricampionate insieme agli altri mesi (stessi blocchi) e **private della
  loro media**, così il calo dei tassi dal 12% non diventa un regalo;
- cedole tenute in cassa, perdita massima calcolata sul valore lordo.

Si riportano entrambe le misure.

## P08 — aggiunte al protocollo 08 (dopo il primo giro, su richiesta di Davide)

1. **Confronto con l'S&P 500.** Si usa come sostituto il mercato azionario USA intero
   (Kenneth French, pesato per capitalizzazione), convertito in euro: correlazione con
   l'S&P 500 molto alta, ma non è lo stesso indice. Il confronto è con un ETF al
   100% (TER 0,07%, bollo 0,2%, tassa 26% alla vendita).
   - **Futuri:** base = storico 20 anni; prudente = 6%; pessimista = 4%, come le
     azioni mondo.
   - Solo confronto: non entra in nessuna scelta.
2. **Curve storiche ottobre 2006 – settembre 2026** delle tre opzioni con i loro
   pesi, ribilanciate ogni anno, e dell'S&P 500. In queste curve il BTP è quello
   sintetico a scadenza costante, perché nel 2006 non si poteva comprare "il BTP 2036":
   la curva mostra come si sarebbe mosso il portafoglio, non il pavimento.

## P08b — inflazione centrale 3% invece di 2,5% (5/12/2026)
Richiesta di Davide. Misurata sui dati Istat/Eurostat del progetto: 2,1% l'anno negli ultimi 20 anni, 2,5% dal 1991, 2,6% negli ultimi 10, 4,3% negli ultimi 5. Il 3% è quindi più alto della media storica: un'ipotesi prudente, non la media. La stress passa da 3,5% a 4%. Cambiano solo i valori "di oggi" e le probabilità di perdere potere d'acquisto; le cifre sul conto non dipendono dall'inflazione nel modello. Pareggio: 335.979 € (3%), 370.061 € (4%).

## P09 — errore dichiarato: Calmar sugli anni veri (6/12/2026)
In E09 il rendimento lordo e il Calmar della storia 2006–2026 erano calcolati come se il periodo fosse di 10 anni invece di 20: Calmar gonfiati (Crescita 1,48 invece di 0,72; Equilibrata 0,49 invece di 0,24; Tranquilla 0,32 invece di 0,16; S&P 500 0,53 invece di 0,25). Il rendimento netto mostrato era giusto. Corretto in `esperimento_09.py` e in `esperimento_10.py`; pagina rigenerata. Le simulazioni a 10 anni non erano toccate.

## P10 — inflazione centrale 3,5% (stress 4,5%) nel confronto definitivo (6/12/2026)
Richiesta di Davide, dichiarata nel protocollo 10. Applicata anche a E08 e alla pagina "tre scelte" (prima 3%, stress 4%), per avere un solo numero ovunque.

## P11 — errore dichiarato: rendimento BTP di partenza 4,68% → 4,28% (6/12/2026)
Il 4,68% usato da E05 a E10 era il valore mensile OCSE/FRED (IRLTLT01ITM156N) di ottobre 2026, una media e non il prezzo di mercato. Davide ha segnalato il decennale a circa 4,23–4,29%; verificato: 4,28% il 4/12/2026 (Soldionline), asta del BTP 1/10/2036 del 27/11 a 97,74, rendimento lordo 4,33%. Si usa **4,28%**, comprato alla pari (approssimazione: il titolo reale ha cedola 4% e prezzo sotto 100; il rendimento a scadenza è lo stesso, cambia di poco la tassazione dello scarto). Effetti: fattore pavimento 1,3545 invece di 1,3895; per 250k servono 184,6k di BTP (73,8%) invece di 179,9k; per 300k 221,5k (88,6%). Rifatti E08, E09, E10 e le pagine. I test di E09 (prevedibilità) non dipendono dal rendimento di oggi; T1 di E10 neppure (storia).
