#!/usr/bin/env python3
"""Immagini social, favicon e PDF vettoriali del marchio."""
import os, sys, cairosvg
from gen import SYM, SYM_SMALL, blocco_testo, proporzioni, svg, BLU, BIANCO, TITOLO


def quadrato(lato, raggio):
    """Simbolo bianco centrato su fondo blu. H del simbolo = 0,52 del lato."""
    H = lato * 0.52
    x, y = (lato - 0.6 * H) / 2, (lato - H) / 2
    r = f' rx="{raggio:g}"' if raggio else ''
    body = (f'<rect width="{lato:g}" height="{lato:g}"{r} fill="{BLU}"/>'
            f'<path fill="{BIANCO}" d="{SYM}" '
            f'transform="translate({x:.3f} {y:.3f}) scale({H/100:.6f})"/>')
    return svg(lato, lato, body, 'Studio Dal Bianco Razzini')


def copertina(w, h):
    """Marchio orizzontale bianco centrato su fondo blu."""
    H = h * 0.26
    p = proporzioni()
    testo, _ = blocco_testo(H, (0.6 + p['stacco']) * H, 0.0)
    tot = (0.6 + p['stacco'] + p['larghezza']) * H
    x, y = (w - tot) / 2, (h - H) / 2
    body = (f'<rect width="{w:g}" height="{h:g}" fill="{BLU}"/>'
            f'<g transform="translate({x:.3f} {y:.3f})" fill="{BIANCO}">'
            f'<path d="{SYM}" transform="scale({H/100:.6f})"/>'
            f'<path d="{testo}"/></g>')
    return svg(w, h, body, TITOLO)


if __name__ == '__main__':
    base = sys.argv[1]
    soc = os.path.join(base, 'social')
    pdf = os.path.join(base, 'pdf')
    os.makedirs(soc, exist_ok=True)
    os.makedirs(pdf, exist_ok=True)

    immagini = {
        'profilo-social-1024': quadrato(1024, 0),
        'icona-app-512':       quadrato(512, 112),
        'copertina-link-1200x630': copertina(1200, 630),
    }
    for nome, s in immagini.items():
        open(os.path.join(soc, nome + '.svg'), 'w', encoding='utf8').write(s)
        cairosvg.svg2png(bytestring=s.encode('utf8'),
                         write_to=os.path.join(soc, nome + '.png'))
        print(f'social/{nome}.svg + .png')

    for f in sorted(os.listdir(base)):
        if f.endswith('.svg'):
            src = os.path.join(base, f)
            dst = os.path.join(pdf, f[:-4] + '.pdf')
            cairosvg.svg2pdf(url=src, write_to=dst)
            print(f'pdf/{f[:-4]}.pdf  {os.path.getsize(dst):,} byte')
