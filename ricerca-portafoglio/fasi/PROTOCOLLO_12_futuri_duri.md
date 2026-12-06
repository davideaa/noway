# Protocollo 12 — Futuri peggiori degli ultimi 20 anni, e quale paracadute

Scritto e committato **prima** di eseguire `codice/esperimento_12.py`.

## Perché

Davide (6/12): «non basarti sugli ultimi 20 anni, lì è andato tutto su». Vuole
sapere se l'Equilibrata e le regole di ribilanciamento reggono anche in futuri
molto più brutti, quante volte si ribilancia, e se esiste un paracadute migliore
del solo BTP italiano (altri Stati, BTP indicizzato all'inflazione).

## A. Futuri per la parte a rischio (rendimento annuo composto imposto, oscillazioni storiche)

Stessi blocchi di 12 mesi di E08/E11 (seme 8, 10.000 percorsi); la media viene
spostata con `shift()` come per prudente e pessimista.

| Futuro | Mondo | Tecnologia | Oro | Da dove viene |
|---|---|---|---|---|
| pessimista (già usato) | 4% | 4% | 2% | |
| decennio perduto | 0% | −3% | 0% | azioni mondiali in euro 2000–2009 |
| disastro | −4% | −8% | −3% | peggio di qualunque decennio delle azioni mondiali in euro; tipo Giappone anni '90 |

L'S&P 500 riceve lo stesso rendimento del Mondo.

## B. BTP più nervoso

Variazioni mensili del rendimento italiano moltiplicate per 1,5 (crisi più forti
del 2011 e del 2022). Cambia solo il calo sulla carta, non il valore a scadenza.

## C. Inflazione

2%, 3,5% (centrale), 4,5%, 6%.

## D. Confronti

Equilibrata con le regole R0–R3 (come E11), Solo BTP (tutto in BTP 4,28% a
scadenza, cedole in liquidità), Tutto S&P 500. Si conta quante volte si
ribilancia in media.

## E. Paracadute alternativi (calcolo deterministico, non simulazione)

Quanto serve per garantire 250.000 € nominali nel 2036 con titoli decennali di:
Italia 4,28%, Spagna 3,82%, Portogallo 3,72%, Germania 3,34%, Francia 4,71%,
metà Italia e metà Germania (rendimenti di fine novembre/inizio dicembre 2026,
fonti secondarie). Più il BTP€i maggio 2036 a rendimento reale 1,65% lordo
(fonte secondaria): valore reale nel 2036 dello stesso importo dell'Equilibrata
(184.600 €) alle quattro inflazioni, e l'inflazione di pareggio con il BTP nominale.
Approssimazione dichiarata: cedole reinvestite allo stesso rendimento, tassa 12,5%
sul guadagno nominale, bollo 0,2% annuo; l'indice è l'inflazione europea, non italiana.

## Criteri, dichiarati ora

1. **Il paracadute regge** se in tutti i futuri, anche «disastro», il valore finale
   più basso tra 10.000 percorsi dell'Equilibrata è ≥ 250.000 € nominali (salvo
   insolvenza dello Stato, che qui non è simulata). Ci si aspetta di sì per
   costruzione: è un controllo del codice, non una scoperta.
2. **Ribilanciamento:** una regola sostituisce R1 solo se passa i criteri c1–c4 del
   Protocollo 11 in **tutti** i futuri duri (pessimista, decennio perduto,
   disastro). Se nessuna li passa, le regole si dichiarano equivalenti.
3. **Calo con BTP nervoso:** se il calo 1 su 20 supera il 20%, va scritto che
   sfora il limite di tuo padre.
4. **BTP€i:** preferibile al BTP nominale per il paracadute se dà più valore reale
   nel 2036 all'inflazione del 3,5% scelta da Davide. Si riporta comunque
   l'inflazione di pareggio, perché il risultato dipende da quell'ipotesi.
5. Equilibrata contro Solo BTP: descrittivo, si riporta in quali futuri il Solo BTP
   finisce sopra il caso tipico dell'Equilibrata.
