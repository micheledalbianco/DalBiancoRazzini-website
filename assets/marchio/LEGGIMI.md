# Marchio — Studio Dentistico Dott. Dal Bianco e Dott.ssa Razzini

File vettoriali del marchio, generati sulla griglia del manuale.
**Il testo è convertito in tracciati**: non serve installare nessun font, i file
si aprono identici ovunque e vanno in stampa così come sono.

## I file

| File | Uso |
|---|---|
| `logo-orizzontale.svg` | la versione principale: carta, targa, sito, firma e‑mail |
| `logo-orizzontale-bianco.svg` | negativo, su fondo blu |
| `logo-orizzontale-nero.svg` | fax, timbri, fotocopie, un solo colore |
| `logo-verticale.svg` / `-bianco` | quando lo spazio è più alto che largo |
| `simbolo.svg` / `-bianco` | solo simbolo: profilo social, icona, oggetti piccoli |
| `simbolo-piccolo.svg` / `-bianco` | sotto i 32 px: fuga e sorriso ispessiti perché restino leggibili |
| `pdf/` | gli stessi file in PDF, per lo stampatore |

## La regola

Tutto si misura su **H**, l'altezza del simbolo. Il simbolo è una griglia di
**M = H/10**: due blocchi da 2,7 M separati da una fuga di 0,6 M, totale 6 × 10 M.
La mezzaluna è la differenza fra due cerchi (esterno r 1,6 M centrato a 6,2 M,
interno r 2,0 M centrato a 5,0 M): si incontrano esattamente sulle corna, quindi
il sorriso è largo 3,2 M e spesso 0,8 M al centro.

Il simbolo è disegnato come **due tracciati separati**, uno per blocco: la fuga
è lo spazio fra i due, non un foro ritagliato in un rettangolo pieno. Nella
versione a foro il bordo del foro cadeva esattamente sul bordo esterno e in
stampa ad alta risoluzione comparivano due righine grigie, sopra e sotto la
fuga. Disgiunti, i due tracciati danno lo stesso riempimento sia con `evenodd`
sia con `nonzero`. **Non ricomporli in un tracciato solo.**

### Il blocco di testo

Nel logo orizzontale: simbolo 0,6 H — stacco 0,3 H — blocco di testo 2,50 H,
**larghezza totale 3,40 H**. Area di rispetto 0,3 H su ogni lato.

Linee di base, dalla sommità del simbolo:

| Riga | Linea di base | Corpo |
|---|---|---|
| STUDIO DENTISTICO | 0,13 H | maiuscola alta 0,13 H (corpo 0,194 H) |
| Dott. Dal Bianco | 0,61 H | 0,368 H |
| Dott.ssa Razzini | 1,00 H | 0,368 H |

L'ultima linea di base è a 1,00 H: **marchio e nomi appoggiano sulla stessa
riga**, il blocco è un rettangolo con il bordo destro a filo.

**La regola della spaziatura.** La larghezza di riferimento è quella naturale di
«Dott. Dal Bianco», che non si tocca mai. Le altre due righe ci arrivano
spaziando le lettere, così **tutte e tre finiscono sulla stessa verticale**:

| Riga | Spaziatura | Perché |
|---|---|---|
| STUDIO DENTISTICO | **0,168 em** | consistente e voluta: è un maiuscoletto spaziato |
| Dott. Dal Bianco | 0 | è lei a definire la misura |
| Dott.ssa Razzini | **0,024 em** | ritocco ottico, sotto la soglia percettiva |

Se si cambia l'altezza di una riga va ricalcolata la sua spaziatura, non
viceversa: è la larghezza a dover combaciare.

**Il limite.** «Dott.ssa Razzini» è naturalmente più corto del 5,3 %: distribuito
sui 15 spazi fa 0,024 em, cioè 0,4 px su una riga da 16 px. Non si vede. Se un
cambio di nomi portasse la spaziatura necessaria **sopra 0,05 em**, quella riga
si vedrebbe più chiara delle altre e il rimedio sarebbe peggio del male: in quel
caso **si lascia a bandiera**. Il generatore applica da sé questo limite.

> Nella prima versione del manuale la maiuscola era 0,10 H e la spaziatura
> necessaria saliva a 0,41 em — stessa regola, risultato tirato. L'interlinea fra
> i due nomi è passata da 0,45 a 0,39 H perché si leggano come un blocco solo.

Le tre larghezze coincidono al decimale. I bordi dell'inchiostro differiscono
fino allo 0,26 % della larghezza totale, perché le righe finiscono con lettere
diverse — una «O» tonda, una «o», una «i» — e ognuna ha il suo avvicinamento
laterale. È normale e non va corretto.

Il sorriso e la fuga sono **tagli**, non elementi bianchi sovrapposti: sotto
passa il fondo. Per questo il marchio è identico in positivo, in negativo e a
un colore solo.

## Colori

| | |
|---|---|
| Blu | `#274F73` |
| Bianco | `#FFFFFF` |
| Carta avorio (quando serve un fondo caldo) | `#F5F0E5` |

**Un solo blu**, lo stesso sul sito e su tutti gli stampati. Niente ombre,
niente sfumature, niente oro.

In HSL il blu è tinta 208°, saturazione 49 %, chiarezza 30 %. Se mai servisse
un tono più chiaro o più scuro (fondi di riserva, gradienti), si ricava
cambiando **solo la chiarezza** e tenendo fermi tinta e saturazione: è così
che restano riconoscibili come lo stesso blu.

Bianco su `#274F73` dà un contrasto di 8,6:1, ben oltre il minimo di
accessibilità. Nel piede del sito i testi grigi sono bianco avorio a opacità
ridotta: il minimo in uso è 5,6:1, sopra la soglia di 4,5:1.

### Superficie e inchiostro non sono lo stesso valore

Un tono abbastanza chiaro da fare un bel fondo è troppo chiaro per scriverci
sopra in corpo piccolo. Sono due mestieri e vogliono due valori: stessa tinta,
stessa saturazione, chiarezza diversa. Sul sito la scala è questa.

| | superficie | inchiostro su fondo chiaro |
|---|---|---|
| Blu, tinta 208° sat 49 % | `#274F73` — L 30 % | `#1E3D58` — L 23 % |
| Ottone, tinta 40° sat 39 % | `#B1904E` — L 50 % | `#776134` — L 34 % |

La colonna di sinistra è quella del marchio: fondi, filetti, pallini, bordi, e
l'oro chiaro `#E7CF9C` sopra il blu. La colonna di destra serve solo quando il
colore diventa testo su carta o sabbia — sopralinee, ruoli dell'équipe,
etichette — e quando una scritta blu finisce sopra il champagne dei pulsanti.

### Il testo corrente è nero, non blu

Su fondo chiaro il testo è `#2B2620`, un nero caldo: il nero puro fa un buco
sulla carta avorio. Vale per tutto quello che si legge — titoli, nomi,
paragrafi, orari, schede.

**Sul fondo chiaro il blu resta solo dove è link o marchio.** È una regola di
leggibilità prima che di gusto: finché anche il testo era blu, in «dove siamo»
l'indirizzo, gli orari e il link a Google Maps avevano tutti lo stesso colore
e niente diceva cosa fosse cliccabile. Adesso il colore fa quel lavoro.

Sui fondi blu non cambia nulla: lì il testo è bianco o avorio.

I due valori di destra sono tarati su 4,5:1 contro il fondo più scuro in uso,
la sabbia `#EBE2D2`. Non schiarirli: l'ottone `#B1904E` usato come testo su
sabbia sta a 2,3:1, cioè metà del minimo.

Il sito oggi non ha nessun testo sotto soglia: il punto più tirato è 4,61:1.
Chi tocca i colori rifaccia il conto su **tutti** i testi, compresi quelli con
`opacity` ridotta — l'opacità entra nel contrasto e si dimentica facilmente.

**Non schiarire ancora il blu senza rifare i conti.** Il vincolo non è il
bianco, che ha margine da vendere: sono i testi piccoli a opacità ridotta e
l'oro `#E7CF9C` delle sopralinee, che mette un tetto a 35 % di chiarezza.
Oltre quel punto bisognerebbe scurire l'oro, e quello cambierebbe il marchio.

**Per la stampa offset**: la conversione in CMYK va fatta dallo stampatore sul
suo profilo (ISO Coated v2 / Fogra39 per la patinata, PSO Uncoated per le carte
naturali). Non convertire con la conversione automatica di Office o del browser:
un blu così scuro diventa opaco. Se serve una tinta piatta, chiedere allo
stampatore l'abbinamento Pantone più vicino partendo da `#274F73`.

## Misure minime

| Versione | Stampa | Schermo |
|---|---|---|
| Orizzontale | H 12 mm | H 48 px |
| Verticale | S 14 mm | S 56 px |
| Solo simbolo | 6 mm | 16 px |

Sotto i 32 px usare `simbolo-piccolo`.

## Carattere

**Newsreader** (Google Fonts, licenza SIL Open Font — libera anche per stampa,
insegne e incisione). Regular per i nomi, Medium per «STUDIO DENTISTICO».
Nei file qui sopra è già in tracciati, quindi non serve possederlo.

## Il logo FACExp

Sulla carta intestata e sul ricettario compare il logo del Centro FACExp, in
basso a sinistra, **monocromatico nel blu del marchio**: è una convenzione del
sistema, non il logo originale a colori. Il tracciato vettoriale è ricavato dal
file del sito e coincide con l'originale al 99,88 % dei pixel. Se FACExp
fornisce un vettoriale ufficiale, va sostituito.

## Immagini per i social (`social/`)

| File | Uso |
|---|---|
| `profilo-social-1024.png` | foto profilo: Facebook, Instagram, Google Business, LinkedIn |
| `icona-app-512.png` | icona quadrata ad angoli arrotondati, per app e scorciatoie |
| `copertina-link-1200x630.png` | anteprima quando si condivide un link al sito |

La foto profilo è quadrata di proposito: i social la ritagliano in tondo da
soli e il fondo è blu fino agli angoli, quindi non compaiono spigoli bianchi.
Il simbolo è dimensionato per restare dentro il cerchio di sicurezza.

La copertina **non è ancora collegata al sito**: perché WhatsApp, Facebook e
Google la mostrino quando si condivide il link servono i tag Open Graph in
`index.html`, che oggi non ci sono.

## Dove è usato nel sito

Il marchio nel sito **non** usa questi file: è composto in CSS con lo stesso
font già incorporato in `index.html`, così resta nitido a ogni corpo. Le regole
stanno nel blocco `<style id="logo-2026">` in fondo al file e derivano tutte da
una sola variabile, `--H`. Per cambiare la dimensione del marchio basta cambiare
quella. La geometria è stata verificata: coincide con questi SVG.

Il blocco deve restare **in fondo al documento**: `index.html` contiene due
`</head>` e il foglio di stile principale viene dopo il secondo, quindi solo da
lì in fondo le regole del marchio vincono nella cascata.
