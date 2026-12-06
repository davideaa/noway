# Protocollo 05 — Obiettivo "almeno 400.000 € in 10 anni con alta probabilità"

Scritto e committato **prima** di eseguire `codice/esperimento_05.py`.

## Obiettivo, come l'ha detto Davide

Da 250.000 € ad **almeno 400.000 € in 10 anni** (×1,6, cioè 4,81% annuo composto),
"con alta, alta probabilità".
- **Misura principale:** valore sul conto dopo aver venduto tutto e pagato le tasse
  (nominale netto).
- **Si riporta anche:** 400.000 € in potere d'acquisto di oggi (reale netto).

"Alta probabilità" si traduce in tre soglie, dichiarate ora: **80%** (principale),
70% e 90%.

## Griglia (si dichiara il numero di prove)

AZ 0–60 a passi di 10; INNOV 0–20 a passi di 5; ORO 0–40 a passi di 5;
AZ + INNOV + ORO ≤ 100%. Il resto va tutto in BTP, tutto in LIQ o metà e metà.
Ribilanciamento annuale, costi e tasse come nel protocollo 01.

## Misure, per ogni portafoglio

- Bootstrap a blocchi di 12 mesi, 5.000 percorsi di 120 mesi. Gli indici sono
  **gli stessi per tutti i portafogli**, così il confronto è alla pari.
- Si misurano:
  - P(netto ≥ 400k) e P(reale ≥ 400k);
  - perdita massima storica;
  - P(perdita > 15% in 10 anni).
- **Robustezza:** si ricalcola P(netto ≥ 400k) togliendo a INNOV il vantaggio sul
  mondo, come nel protocollo 04.

## Cosa si riporta, comunque vada

1. La P(netto ≥ 400k) più alta tra i portafogli **compatibili** con il limite
   (perdita storica ≤ 15% e P(> 15%) ≤ 10%).
2. Per ogni soglia (70/80/90%), il portafoglio con la **perdita storica più bassa**
   che la raggiunge, e quanto rischio richiede.
3. Le stesse due cose nella versione senza vantaggio della tecnologia.
4. Riferimento senza rischio: BTP decennale tenuto fino a scadenza. Il rendimento
   va verificato il giorno dell'acquisto.

Se nessun portafoglio compatibile raggiunge l'80%, **lo si dice**: obiettivo e
limite di rischio sono in conflitto, e la scelta tra i due spetta alla famiglia.
