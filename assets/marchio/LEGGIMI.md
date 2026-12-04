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

Nel logo orizzontale: simbolo 0,6 H — stacco 0,3 H — blocco di testo 2,50 H,
**larghezza totale 3,40 H**. Area di rispetto 0,3 H su ogni lato.
Linee di base: «STUDIO DENTISTICO» a 0,10 H, «Dott. Dal Bianco» a 0,55 H,
«Dott.ssa Razzini» a 1,00 H.

Il sorriso e la fuga sono **tagli**, non elementi bianchi sovrapposti: sotto
passa il fondo. Per questo il marchio è identico in positivo, in negativo e a
un colore solo.

## Colori

| | |
|---|---|
| Blu | `#14293B` |
| Bianco | `#FFFFFF` |
| Carta avorio (quando serve un fondo caldo) | `#F5F0E5` |

Due soli colori: blu e bianco. Niente ombre, niente sfumature, niente oro.

**Per la stampa offset**: la conversione in CMYK va fatta dallo stampatore sul
suo profilo (ISO Coated v2 / Fogra39 per la patinata, PSO Uncoated per le carte
naturali). Non convertire con la conversione automatica di Office o del browser:
un blu così scuro diventa opaco. Se serve una tinta piatta, chiedere allo
stampatore l'abbinamento Pantone più vicino partendo da `#14293B`.

## Misure minime

| Versione | Stampa | Schermo |
|---|---|---|
| Orizzontale | H 12 mm | H 48 px |
| Verticale | S 14 mm | S 56 px |
| Solo simbolo | 6 mm | 16 px |

Sotto i 32 px usare `simbolo-piccolo`.

## Carattere

**Newsreader** (Google Fonts, licenza SIL Open Font — libera anche per stampa,
insegne e incisione). Regular per i nomi, Medium per «STUDIO DENTISTICO»,
spaziato fino alla larghezza esatta di «Dott. Dal Bianco».
Nei file qui sopra è già in tracciati, quindi non serve possederlo.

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
