# Protocollo 03: titoli indicizzati all'inflazione (ILB)

Scritto il 2026-12-05, prima dei calcoli.

## Domanda
Il report 02 ha trovato un buco: nessun pezzo del portafoglio ha protetto dall'inflazione.
Un titolo indicizzato all'inflazione chiude quel buco?

## Dato (sostituto dichiarato)
Per i titoli europei indicizzati (BTP€i, OAT€i, Bund€i) non è stata trovata una serie storica gratuita.
Si usano quindi i **TIPS americani a 10 anni con il cambio coperto in euro**. Su Borsa Italiana esiste l'ETF
corrispondente (iShares $ TIPS EUR Hedged), da verificare.

Rendimento mensile costruito così:
- prezzo del titolo calcolato dal rendimento reale a 10 anni (FRED FII10, media mensile; stesso metodo dei BUND);
- più l'inflazione USA del mese (FRED CPIAUCNS);
- più la copertura del cambio: tasso a 3 mesi tedesco o euro meno tasso a 3 mesi USA, diviso 12
  (FRED IR3TIB01DEM156N e IR3TIB01USM156N).

Costi: TER 0,12%. Tassa 12,5%, come titoli di Stato di un paese della lista bianca.
Periodo: 2003-02 → 2026-09.

**Limite:** segue l'inflazione americana, non quella italiana. Il test verifica il ruolo con
l'inflazione italiana, quindi è un test severo.

## Prove (decise ora)
1. **Ruolo:** rendimento reale medio, rispetto all'inflazione italiana, negli anni con inflazione italiana
   sopra il 3%, a confronto con BUND, BTP, ORO e LIQ negli stessi anni.
   Il ruolo è svolto se il rendimento è positivo e se è il migliore tra le attività non azionarie.
2. **Il 2022:** rendimento nell'anno, a confronto con BUND e BTP.
3. **Nel portafoglio:** quattro portafogli fissati ora, sul periodo 2003-02 → 2026-09.
   - P1 "senza senno di poi": AZ30 BTP25 LIQ25 ORO20.
   - P1+ILB: AZ30 BTP25 LIQ15 ORO20 ILB10 (10 punti tolti dalla liquidità).
   - P2 "con senno di poi": AZ10 INNOV10 BTP20 LIQ20 ORO40.
   - P2+ILB: AZ10 INNOV10 BTP20 LIQ10 ORO40 ILB10.

   **ILB si adotta** se, in entrambe le coppie:
   - il rendimento reale negli anni di inflazione alta migliora;
   - la perdita massima non peggiora di più di 1 punto;
   - il rendimento annuo netto sull'intero periodo non scende di più di 0,3 punti.
