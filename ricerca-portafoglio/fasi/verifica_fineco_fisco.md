# Verifica Fineco e fisco italiano — 2026-12-05

Etichette: [O] fonte primaria verificata, [S2] solo fonte secondaria, [NV] non verificato.
Limite: WebFetch su agenziaentrate.gov.it pagina bollo = HTTP 403 (bloccato, non aggirato). I contenuti Fineco sono letti tramite estrazione automatica della pagina, senza data di aggiornamento visibile salvo dove indicato.

## A. Costi Fineco

| # | Fatto | Valore | Fonte | Data pagina | Etichetta |
|---|---|---|---|---|---|
| A1 | ETF/azioni/obbligazioni Borsa Italiana, conto **Fineco One/Classic/Max**: fisso per ordine in base alle commissioni mensili generate | 19 EUR (<100 EUR/mese), 9,95 (da 100), 6,95 (da 1.500), 2,95 (oltre 2.500). Nuovi clienti 9,95 per mese apertura + successivo. Under 30: 2,95 | https://it.finecobank.com/trading/commissioni/ | non indicata (contiene scadenze fino al 2028) | [O] |
| A1b | Conto **Fineco Trading** (ETF, azioni, certificati, Borsa Italiana) | 0,19% del controvalore, min 2,95, max 19 EUR | idem | idem | [O] |
| A1c | ETC su Borsa Italiana: commissione ordinaria | la pagina non riporta una riga separata per gli ETC (solo PAC Replay: 2,95/periodo per 1 ETP). Probabile stessa tariffa degli ETF, ma non scritto | idem | | [NV] |
| A2 | ETF a commissione zero in acquisto | Emittenti e scadenza promo: Fineco Asset Management fino al 31/12/2027; Xtrackers fino al 01/12/2027; Amundi fino al 01/07/2027; iShares-BlackRock fino al 31/03/2028. Nessun limite di controvalore; nessun holding period indicato; vale per acquisti singoli e PAC Replay su dossier ordinario; solo acquisto (vendita non coperta). Selezione di ETF aggiornata mensilmente (elenco "30 più negoziati": es. Amundi Physical Gold ETC FR0013416716, Xtrackers MSCI World IE00BJ0KDQ92, Xtrackers FTSE All-World IE000L6ZMMC4, Amundi FTSE MIB). Non tutti gli ETF dell'emittente sono inclusi | https://it.finecobank.com/trading/etf/etf-zero-commissioni/ e /trading/commissioni/ | senza data | [O] |
| A3a | BTP in asta (collocamento) | Sottoscrivibili da 1.000 EUR. Commissione Fineco in asta: non trovata | https://it.finecobank.com/trading/obbligazioni/ (via ricerca) | | [NV] |
| A3b | BTP su MOT | Conto Trading: 0,19% min 2,95 (o 5,95) max 19 EUR; min 2,95 solo per obbligazioni in lista Fineco. Conto One: stesso fisso a fasce di A1. "~2,95 EUR a ordine sui titoli di Stato" riportato anche da guida terza | /trading/commissioni/ [O]; sfadvisor.it [S2] | | [O] per la struttura; titoli di Stato = 2,95 solo [S2] |
| A4a | Canone conto | Fineco One e Fineco Trading: 0 EUR. Classic: 3,95 EUR/mese; Max: 29,95 EUR/mese (solo canone conto). Classic azzerato con giacenza media >= 50.000 EUR (fonti recenti; una guida luglio 2026 dice ancora "stipendio": discordante) | https://it.finecobank.com/banking/fineco-one/ (snippet) ; https://it.finecobank.com/trading/conto-trading/ ("nessun canone mensile e zero costi di custodia titoli") | senza data | [O] per One/Trading=0; [S2] per condizioni azzeramento Classic |
| A4b | Imposta di bollo titoli | 0,20% annuo sul valore di mercato; **nessun tetto per persone fisiche**; tetto 14.000 EUR solo per soggetti diversi da persone fisiche | Risoluzione AdE 84/E 16/09/2014 conferma il 14.000 per non persone fisiche (comparsa nei risultati, non letta per intero); sintesi quifinanza.it/italiaoggi [S2]. Una fonte (ItaliaOggi) dice 20.000: ritenuto errore, non verificato | | [S2] (testo normativo DPR 642/72 art.13 nota 2-ter non letto) |
| A4c | Bollo conto corrente persone fisiche | 34,20 EUR/anno (non verificato in questa sessione; esente se giacenza media < 5.000 EUR) | — | | [NV] |
| A5 | Regime amministrato | Fineco calcola e versa le imposte sul trading ("regime amministrato" sulla pagina Conto Trading). Che sia il default per persone fisiche residenti: non dichiarato esplicitamente nella pagina | https://it.finecobank.com/trading/conto-trading/ | | [O] che esiste; default [NV] |
| A6 | Prodotti consulenza | Fineco Advice+ (consulenza evoluta a pagamento, riservata ai correntisti, tramite PFA); Fineco Advice; "Portafoglio Remunerato". Commissioni annue e minimi: non indicati nella pagina. Promo "Porta titoli e fondi" 01/10/2026-31/12/2026 (bonus per +100.000 EUR trasferiti) | https://it.finecobank.com/investing/ | senza data | [O] elenco; costi [NV] |

Nota per 250.000 EUR: con ordini rari le commissioni a fascia One costano 19 EUR/ordine se non si generano 100 EUR di commissioni al mese; per il buy-and-hold conviene verificare gli ETF a commissione zero (A2) o il conto Trading (0,19% min 2,95 max 19).

## B. Fiscalità

| # | Fatto | Esito | Fonte | Etichetta |
|---|---|---|---|---|
| B1a | Aliquota proventi/redditi OICR (ETF UCITS) | 26% sui proventi realizzati dal 01/07/2014 | Istruzioni 730/2026 AdE, https://www.agenziaentrate.gov.it/portale/documents/d/guest/730_-istruzioni_2026 (via ricerca); circ. 19/E 27/06/2014 | [O] |
| B1b | ETF armonizzato: guadagno = reddito di capitale, perdita = reddito diverso; quindi le perdite ETF non compensano i guadagni ETF | confermato da fonti specializzate; le minusvalenze (redditi diversi) compensano altri redditi diversi (azioni, ETC, ecc.) | fiscoetasse.com, justetf.com | [S2] |
| B2a | Titoli di Stato italiani e white list | 12,5% | fonti MEF/AdE (circ. 19/E 2014 per la quota OICR); aliquota diretta confermata [S2] | [O] per OICR-quota; [S2] per titolo diretto |
| B2b | ETF obbligazionari governativi | 26% applicato sulla quota 48,08% dei proventi riferibile a titoli pubblici (= 12,5% effettivo), proporzionale alla % media dell'attivo in titoli pubblici/white list | circ. AdE 19/E 27/06/2014 | [O] |
| B2c | Minusvalenze realizzate nel regime 12,5% | utilizzabili al 48,08% | circ. 19/E 2014 | [O] |
| B3 | ETC oro fisico | non sono OICR: plusvalenze = redditi diversi 26%; minusvalenze compensabili con redditi diversi, riportabili 4 anni. Nota: gli ETC non danno luogo alla tassazione agevolata | justetf, fiscoinvestimenti, fiscoetasse; AdE non trovata | [S2] |
| B4 | ETF a distribuzione vs accumulazione | Distribuzione: ritenuta 26% al pagamento dei proventi. Accumulazione: nessuna tassa fino alla vendita (26% sul guadagno al riscatto). Meccanismo generale non cercato su fonte primaria | — | [NV] (nozione generale, non verificata) |
| B5 | Bollo 0,20% | vedi A4b; nessun tetto per persone fisiche | | [S2] |
| B6 | Limite di utilizzo minusvalenze | 4 anni (non oltre il quarto successivo) | circ. 19/E 2014 / AdE (via ricerca) | [O] |
| B7 | Crypto 2026 | 33% dal 01/01/2026 (L. 199/2025 legge di bilancio 2026); 26% solo per stablecoin EUR MiCA (EMT). ETF su Bitcoin restano al 26% (una fonte dissente) | blog/fiscalisti (moneyviz, fiscomania, okipo...), testo di legge non letto | [S2] |

## Cambiamenti legge di bilancio 2025-2026 sugli strumenti tradizionali
Nelle fonti trovate: nessuna variazione dell'aliquota 26% su ETF/ETC né dell'aliquota 12,5% sui titoli di Stato; l'unico rialzo rilevato e' quello crypto. Non letto il testo normativo: [NV] come esclusione assoluta.
