# Protocollo 02: portafoglio con perdita massima del 15% e verifica dei ruoli

Scritto il 2026-12-05, **prima** dei calcoli.

Le richieste di Davide:
- un portafoglio con un limite di perdita del 15%;
- vederlo in tutte le crisi;
- assegnare a ogni attività un ruolo e verificare se l'ha svolto davvero;
- vedere cosa si sarebbe scelto guardando gli ultimi 5, 10, 20 o 30 anni, e come è andata dopo;
- capire perché una protezione smette di funzionare.

## Dati

Restano quelli del protocollo 01 (AZ, BUND, BTP, LIQ, ORO), più:

| Codice | Cosa | Fonte | Costruzione |
|---|---|---|---|
| INNOV | tecnologia USA (settore HiTec, pesi per capitalizzazione) | Kenneth French, 10 Industry Portfolios | convertito in euro come AZ |
| INFL | inflazione italiana | FRED ITACPIALLMINMEI fino al 1995, poi Eurostat HICP | variazione mensile |

Periodo: 1991-04 → 2026-09, l'ultimo mese che ha INNOV.

Limite dichiarato: **i 40 anni non si possono fare** con dati in euro. La storia
parte dal 1991, quindi una finestra di 30 anni esiste solo dal 2021 in poi.

Tasse su INNOV: 26%. TER su INNOV: 0,35%, come un ETF settoriale.

## Ruoli e prove di ruolo (definite ora)

| Attività | Ruolo assegnato | Prova (calcolata su tutto il periodo e per decennio) | Ruolo svolto se… |
|---|---|---|---|
| AZ | **premio al rischio**: crescita di lungo periodo | rendimento sopra la liquidità su finestre mobili di 10 anni | sopra in almeno il 70% delle finestre |
| INNOV | **innovazione**: crescita superiore alle azioni generali | rendimento sopra AZ su finestre mobili di 10 anni | sopra in almeno il 60% delle finestre |
| BUND | **difesa**: sale o tiene quando le azioni crollano | rendimento medio nei mesi in cui AZ perde più del 5%, e nelle 8 crisi elencate | positivo in media **e** positivo in almeno 5 crisi su 8 |
| BTP | **rendimento con rischio Italia**: carry | rendimento sopra il BUND su finestre di 10 anni | sopra in almeno il 60% |
| LIQ | **riserva stabile**: non perde mai, tiene il passo dell'inflazione | rendimento reale su finestre di 5 anni | positivo in almeno il 70% delle finestre |
| ORO | **protezione da crisi e da inflazione** | come la difesa; in più, rendimento reale negli anni con inflazione italiana sopra il 3% | positivo in almeno 5 crisi su 8 **e** reale positivo negli anni di inflazione alta, in media |

Crisi (stesse date del protocollo 01): BTP e lira 1992, obbligazioni 1994,
dot-com 2000–03, 2008–09, debito sovrano 2011, shock 2018, Covid 2020, tassi 2022.

**Perché una protezione smette di funzionare: ipotesi da verificare.** La
correlazione tra azioni e titoli di Stato cambia segno a seconda di cosa
preoccupa il mercato:
- quando il problema è l'inflazione, azioni e obbligazioni scendono insieme;
- quando il problema è la crescita, le obbligazioni salgono mentre le azioni scendono.

Prova: correlazione mobile su 36 mesi tra AZ e BUND, confrontata con il livello
dell'inflazione nello stesso periodo. **L'ipotesi è confermata se la
correlazione è più alta quando l'inflazione è sopra il 3%** che quando è sotto.

## Portafoglio con limite 15%

Griglia:
- AZ: 0, 10, … 60%;
- ORO: 0, 5, … 30%;
- INNOV: 0, 5, 10%. Si aggiunge alle azioni, con AZ + INNOV ≤ 70%;
- il resto va a liquidità e obbligazioni come nel protocollo 01: quota del resto
  0, 50% o 100%, in BUND, BTP o metà e metà.

Ribilanciamento annuale. Costi e tasse come nel protocollo 01.

**Compatibile:**
- perdita massima storica ≤ 15%;
- **e** probabilità di superare il 15% in 10 anni ≤ 10%, calcolata con bootstrap
  a blocchi di 12 mesi.

**Rigorosa:** perdita massima ≤ 12% e probabilità ≤ 5%.

**Scelta:** il rendimento netto più alto tra i compatibili, con la regola del
plateau (almeno 2 vicini compatibili).

## Scelte nel tempo, senza sapere il futuro (walk-forward)

- **Date di decisione:** gennaio 2001, 2006, 2011, 2016, 2021.
- **Finestre di storia guardate:** ultimi 5, 10, 20 o 30 anni, quando esistono.
  Con meno storia di quella richiesta, la finestra non si calcola.
- **Il metodo di scelta è identico** a quello sopra, applicato solo ai dati della
  finestra. Per velocità il bootstrap usa 1.000 percorsi.
- **Approssimazione dichiarata:** i rendimenti di ogni portafoglio si calcolano
  una volta sola su tutto il periodo e poi si tagliano sulla finestra. Le tasse
  pagate dipendono quindi dalla storia completa.
- **Valutazione:** i 5 anni dopo la decisione (l'ultima, 2021, arriva al
  2026-09). Si misurano rendimento, perdita massima e se il limite del 15% è
  stato rispettato.
- **Domanda chiave:** quale finestra di storia ha dato scelte che hanno poi
  rispettato il limite più spesso, e con quale rendimento? È un confronto
  descrittivo: si riporta tutto, nessuna soglia.

## Cosa si riporta, comunque vada

- Il portafoglio 15% scelto, con il comportamento nelle 8 crisi, anno per anno e
  in euro su 250.000.
- La tabella dei ruoli: svolto, non svolto o a metà, per ogni decennio.
- La prova sul cambio di segno della correlazione.
- Le scelte del walk-forward e il loro esito.
- Il numero totale di configurazioni provate.
