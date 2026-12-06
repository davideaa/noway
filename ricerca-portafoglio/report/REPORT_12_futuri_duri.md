# Report 12 — Futuri peggiori degli ultimi 20 anni, e quale paracadute

Protocollo: `fasi/PROTOCOLLO_12_futuri_duri.md` (commit d50bebd, prima del test).
Codice: `codice/esperimento_12.py`. Dati: `esperimenti/E12_futuri_duri.json`.
Equilibrata: BTP 4,28% per 184.570 €, parte a rischio 65.430 € (50 mondo, 25 tech, 25 oro).

## 1. Equilibrata nei futuri duri (regola R1, ogni anno)

| Futuro (mondo/tech/oro l'anno) | Tipico 2036 | 1 su 20 | Il più basso di 10.000 | Tipico in soldi di oggi (3,5%) | Sotto il Solo BTP |
|---|---|---|---|---|---|
| pessimista (4/4/2) | 343k | 306k | 277k | 243k | 56% |
| decennio perduto (0/−3/0) | 318k | 289k | 271k | 225k | 92% |
| disastro (−4/−8/−3) | 298k | 279k | 266k | 211k | 100% |

**Criterio 1 — il paracadute regge: SÌ.** In nessuno dei 30.000 percorsi il valore
finale scende sotto 250.000 € (minimo 266k nel disastro). Per costruzione, salvo
insolvenza dello Stato.

## 2. Solo BTP (tutto a scadenza, cedole in liquidità)

348.271 € nel 2036 in ogni futuro = 247k di oggi al 3,5% (286k al 2%, 224k al 4,5%,
194k al 6%). Sulla carta oscilla di più dell'Equilibrata (calo 1 su 20: 17,7%; con
BTP nervoso 27%), perché è tutto in un titolo decennale.

**Risultato scomodo:** l'Equilibrata batte il Solo BTP solo se la parte a rischio
rende più di circa il 4% l'anno. Nel futuro pessimista finisce sotto il Solo BTP il
56% delle volte, nel decennio perduto il 92%, nel disastro sempre.

## 3. Ribilanciamento nei futuri duri

Volte in 10 anni: R1 9, R2 circa 6, R3 3, R0 0. Differenze sul tipico: meno di
1.000 €. **Criterio 2:** R2 (bande 5 punti) passa c1–c4 in tutti e tre i futuri duri,
come in E11; R0 e R3 mancano c1 nel pessimista per meno di 500 €. Le regole sono in
pratica equivalenti.

## 4. BTP più nervoso (variazioni ×1,5)

| Futuro | Calo 1 su 20 normale | con BTP nervoso | Sotto 250k dopo il 3° anno |
|---|---|---|---|
| pessimista | 17,2% | 23,8% | 19% |
| decennio perduto | 18,4% | 25,2% | 30% |
| disastro | 19,7% | 26,8% | 42% |

**Criterio 3: sfora.** Con tassi più nervosi del 2011–2022 il calo sulla carta 1 su
20 supera il 20%, oltre il limite di tuo padre. È solo sulla carta: a scadenza il
BTP rimborsa 100.

## 5. S&P 500 al 100% (confronto)

| Futuro | Tipico | 1 su 20 | Calo 1 su 20 | Finisce sotto 250k |
|---|---|---|---|---|
| pessimista | 339k | 157k | 59% | 22% |
| decennio perduto | 250k | 106k | 67% | 50% |
| disastro | 166k | 70k | 76% | 81% |

## 6. Paracadute alternativi (deterministico)

Per garantire 250.000 € nominali nel 2036 servono:

| Titoli decennali | Rendimento | Servono | Restano a rischio |
|---|---|---|---|
| Francia | 4,71% | 179.582 | 70.418 |
| Italia | 4,28% | 184.570 | 65.430 |
| Spagna | 3,82% | 190.223 | 59.777 |
| metà Italia, metà Germania | 3,81% | 190.349 | 59.651 |
| Portogallo | 3,72% | 191.498 | 58.502 |
| Germania | 3,34% | 196.502 | 53.498 |

Dividere il paracadute a metà con la Germania costa circa 5.800 € di parte a rischio.

**BTP€i maggio 2036** (rendimento reale 1,65% lordo, fonte secondaria), stessi 184.570 €:

| Inflazione | BTP nominale, in soldi di oggi | BTP€i, in soldi di oggi | BTP€i nominale |
|---|---|---|---|
| 2% | 205k | 205k | 250k |
| 3,5% | 177k | 202k | 286k |
| 4,5% | 161k | 201k | 312k |
| 6% | 140k | 199k | 357k |

Inflazione di pareggio: **2,0%**. Con inflazione zero il BTP€i rende solo 209k nominali.
**Criterio 4:** con l'inflazione al 3,5% scelta da Davide il BTP€i è preferibile
(+25k di potere d'acquisto). Ma è una scommessa sull'inflazione: sotto il 2% vince il
nominale, e il BTP€i non garantisce più 250.000 € in euro.
Approssimazioni: cedole reinvestite allo stesso rendimento, tassa 12,5% su tutto il
guadagno nominale, indice europeo (non l'inflazione italiana).
