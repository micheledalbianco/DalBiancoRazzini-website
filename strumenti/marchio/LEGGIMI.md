# Generatore del marchio

Rigenera tutti i file di `assets/marchio` dalla geometria, senza passare da un
programma di disegno. Serve solo Python.

```bash
pip install fonttools cairosvg
python3 gen.py    ../../assets/marchio     # i nove SVG
python3 social.py ../../assets/marchio     # immagini social + i nove PDF
```

`gen.py` stampa anche le misure del blocco di testo: sono le stesse costanti che
stanno nel CSS del sito, nel blocco `<style id="logo-2026">` in fondo a
`index.html`. Se si tocca una proporzione, i due vanno riallineati a mano.

La variante del lockup si sceglie con la variabile d'ambiente `LOCKUP`
(`v3`, quella in uso; `v1` è il primo manuale). Il font è Newsreader, licenza
SIL Open Font, incluso in `fonts/`.

I modelli di carta intestata, ricettario e biglietti **non stanno qui**: sono
fogli in bianco con l'intestazione dello studio, e questo repository viene
pubblicato per intero su Netlify (`publish = "."` in `netlify.toml`), quindi
finirebbero scaricabili da chiunque. Stanno nella cartella di lavoro locale.
