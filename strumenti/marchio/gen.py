#!/usr/bin/env python3
"""
Studio Dal Bianco Razzini - generatore marchio.
Tutta la geometria deriva dal manuale: M = H/10, simbolo 6M x 10M.
Il testo viene convertito in tracciati, quindi gli SVG non dipendono dai font.
"""
import math, os, sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.misc.transform import Transform

FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'Newsreader-full.ttf')
BLU, BIANCO, AVORIO, NERO = '#1E3D58', '#FFFFFF', '#F5F0E5', '#000000'


# ---------------------------------------------------------------- simbolo
def simbolo(gap=6.0, ki=50.0):
    """viewBox 0 0 60 100 (1 unita = M/10). gap = fuga; ki = centro cerchio interno.

    Due sottotracciati separati, uno per blocco: la fuga e' lo spazio fra i due,
    non un foro ritagliato in un rettangolo pieno. Nella versione a foro il bordo
    orizzontale del foro cadeva sul bordo esterno e il rasterizzatore lasciava una
    righina grigia in cima e in fondo alla fuga. Disgiunti, i due sottotracciati
    danno lo stesso identico riempimento con evenodd e con nonzero.
    """
    g = gap / 2.0
    ri = math.hypot(16.0, 62.0 - ki)          # passa sempre per le corna (14,62)/(46,62)
    yo = 62 + math.sqrt(16.0 ** 2 - g * g)
    yi = ki + math.sqrt(ri * ri - g * g)
    xl, xr = 30 - g, 30 + g
    sinistra = (f"M0 0H{xl:g}V{yi:.4f}"
                f"A{ri:.4f} {ri:.4f} 0 0 1 14 62"
                f"A16 16 0 0 0 {xl:g} {yo:.4f}"
                f"V100H0Z")
    destra = (f"M{xr:g} 0H60V100H{xr:g}V{yo:.4f}"
              f"A16 16 0 0 0 46 62"
              f"A{ri:.4f} {ri:.4f} 0 0 1 {xr:g} {yi:.4f}"
              f"V0Z")
    return sinistra + destra


SYM = simbolo()                       # standard: fuga 0,6 M, mezzaluna spessa 0,8 M
SYM_SMALL = simbolo(gap=9.0, ki=42.0)  # sotto 32 px: fuga e sorriso ispessiti


# ---------------------------------------------------------------- testo
_cache = {}


def _inst(wght):
    if wght not in _cache:
        f = instantiateVariableFont(TTFont(FONT), {'wght': wght, 'opsz': 18},
                                    inplace=False, updateFontNames=False)
        _cache[wght] = (f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm)
    return _cache[wght]


def advance(s, wght, size):
    gs, cmap, upem = _inst(wght)
    for c in s:
        if ord(c) not in cmap:
            raise SystemExit(f'glifo mancante nel font: {c!r}')
    return sum(gs[cmap[ord(c)]].width for c in s) * size / upem


def text_path(s, wght, size, x, baseline, tracking=0.0):
    gs, cmap, upem = _inst(wght)
    k, d = size / upem, []
    for ch in s:
        g = gs[cmap[ord(ch)]]
        pen = SVGPathPen(gs, ntos=lambda v: f'{v:.3f}'.rstrip('0').rstrip('.') or '0')
        g.draw(TransformPen(pen, Transform(k, 0, 0, -k, x, baseline)))
        if pen.getCommands():
            d.append(pen.getCommands())
        x += g.width * k + tracking
    return ''.join(d), x


# ---------------------------------------------------------------- lockup
SD, N1, N2 = 'STUDIO DENTISTICO', 'Dott. Dal Bianco', 'Dott.ssa Razzini'
CAP = 1340 / 2000          # altezza maiuscole Newsreader

# Proporzioni del blocco di testo, tutte in frazioni di H (altezza del simbolo).
#
# v1 e' il manuale del 2026: «STUDIO DENTISTICO» alto 0,10 H e spaziato fino a
# essere largo quanto i nomi. Funziona, ma a quell'altezza la spaziatura che
# serve e' 0,41 em: il risultato e' tirato.
#
# v3 tiene la stessa regola - riga spaziata esattamente alla larghezza dei nomi,
# blocco rettangolare col bordo destro a filo - ma alza la maiuscola a 0,13 H.
# La larghezza naturale della riga cresce, quindi la spaziatura necessaria scende
# a circa 0,17 em, che e' un maiuscoletto spaziato normale. E stringe l'interlinea
# fra i due nomi da 0,45 a 0,39 H, cosi' si legano in un blocco solo.
# L'ultima linea di base resta a 1,00 H: marchio e testo appoggiano sulla stessa riga.
PROPORZIONI = {
    'v1': dict(sd_cap=0.10, base_n1=0.55, base_n2=1.00, larghezza=2.50, stacco=0.30),
    'v3': dict(sd_cap=0.13, base_n1=0.61, base_n2=1.00, larghezza=2.50, stacco=0.30),
}
VER = os.environ.get('LOCKUP', 'v3')


def proporzioni(ver=None):
    return PROPORZIONI[ver or VER]


LIMITE_SPAZIATURA = 0.05   # oltre questo si accetta la bandiera, non si forza


def misure_blocco(H, ver=None):
    """Numeri derivati del blocco di testo, per il CSS del sito e per il manuale.

    Tutte e tre le righe finiscono sulla stessa verticale. La larghezza di
    riferimento e' quella naturale di «Dott. Dal Bianco», che non viene toccata;
    le altre due ci arrivano spaziando le lettere. Per STUDIO DENTISTICO la
    spaziatura e' consistente (0,17 em) ed e' voluta; per «Dott.ssa Razzini» e'
    un ritocco ottico di 0,024 em, sotto la soglia percettiva.

    Se un cambio di nomi portasse una spaziatura sopra LIMITE_SPAZIATURA la riga
    si vedrebbe piu' chiara delle altre: in quel caso la si lascia a bandiera.
    """
    p = proporzioni(ver)
    larg = p['larghezza'] * H
    f_nomi = larg / advance(N1, 400, 1.0)
    f_sd = p['sd_cap'] * H / CAP
    tracking = (larg - advance(SD, 500, f_sd)) / (len(SD) - 1)
    tracking_n2 = (larg - advance(N2, 400, f_nomi)) / (len(N2) - 1)
    if tracking_n2 / f_nomi > LIMITE_SPAZIATURA:
        tracking_n2 = 0.0
    return dict(larghezza=larg, f_nomi=f_nomi, f_sd=f_sd, tracking=tracking,
                tracking_em=tracking / f_sd, tracking_n2=tracking_n2,
                tracking_n2_em=tracking_n2 / f_nomi, base_sd=p['sd_cap'] * H,
                base_n1=p['base_n1'] * H, base_n2=p['base_n2'] * H,
                totale=(0.6 + p['stacco'] + p['larghezza']) * H, stacco=p['stacco'] * H)


def blocco_testo(H, x0, y0, ver=None):
    """Blocco di testo. y0 = sommita delle maiuscole di STUDIO DENTISTICO."""
    m = misure_blocco(H, ver)
    d = [text_path(SD, 500, m['f_sd'], x0, y0 + m['base_sd'], m['tracking'])[0],
         text_path(N1, 400, m['f_nomi'], x0, y0 + m['base_n1'])[0],
         text_path(N2, 400, m['f_nomi'], x0, y0 + m['base_n2'], m['tracking_n2'])[0]]
    return ''.join(d), m['larghezza']


def svg(width, height, body, titolo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:g} {height:g}" '
            f'width="{width:g}" height="{height:g}" role="img" aria-label="{titolo}">'
            f'<title>{titolo}</title>{body}</svg>\n')


TITOLO = 'Studio Dentistico Dott. Dal Bianco e Dott.ssa Razzini'


def orizzontale(colore=BLU, fondo=None, H=100.0, ver=None):
    p = proporzioni(ver)
    testo, w = blocco_testo(H, (0.6 + p['stacco']) * H, 0.0, ver)
    tot = (0.6 + p['stacco'] + p['larghezza']) * H
    bg = f'<rect width="{tot:g}" height="{H:g}" fill="{fondo}"/>' if fondo else ''
    body = (bg + f'<g fill="{colore}">'
            f'<path fill-rule="evenodd" d="{SYM}" transform="scale({H/100:g})"/>'
            f'<path d="{testo}"/></g>')
    return svg(tot, H, body, TITOLO)


def verticale(colore=BLU, fondo=None, S=100.0, ver=None):
    k = 0.75                       # il blocco di testo scende a 0,75 S
    p = proporzioni(ver)
    testo, w = blocco_testo(S * k, 0.0, 0.0, ver)
    tot_w, tot_h = p['larghezza'] * S * k, 2.05 * S
    sym_x = (tot_w - 0.6 * S) / 2
    bg = f'<rect width="{tot_w:g}" height="{tot_h:g}" fill="{fondo}"/>' if fondo else ''
    body = (bg + f'<g fill="{colore}">'
            f'<path fill-rule="evenodd" d="{SYM}" transform="translate({sym_x:.4f} 0) scale({S/100:g})"/>'
            f'<g transform="translate(0 {1.30*S:g})"><path d="{testo}"/></g></g>')
    return svg(tot_w, tot_h, body, TITOLO)


def solo_simbolo(colore=BLU, fondo=None, piccolo=False, H=100.0):
    d = SYM_SMALL if piccolo else SYM
    bg = f'<rect width="{0.6*H:g}" height="{H:g}" fill="{fondo}"/>' if fondo else ''
    body = bg + f'<path fill="{colore}" fill-rule="evenodd" d="{d}" transform="scale({H/100:g})"/>'
    return svg(0.6 * H, H, body, 'Studio Dal Bianco Razzini')


if __name__ == '__main__':
    out = sys.argv[1]
    col = sys.argv[2] if len(sys.argv) > 2 else BLU
    os.makedirs(out, exist_ok=True)
    files = {
        'logo-orizzontale.svg':        orizzontale(col),
        'logo-orizzontale-bianco.svg': orizzontale(BIANCO),
        'logo-orizzontale-nero.svg':   orizzontale(NERO),
        'logo-verticale.svg':          verticale(col),
        'logo-verticale-bianco.svg':   verticale(BIANCO),
        'simbolo.svg':                 solo_simbolo(col),
        'simbolo-bianco.svg':          solo_simbolo(BIANCO),
        'simbolo-piccolo.svg':         solo_simbolo(col, piccolo=True),
        'simbolo-piccolo-bianco.svg':  solo_simbolo(BIANCO, piccolo=True),
    }
    for n, s in files.items():
        open(os.path.join(out, n), 'w', encoding='utf8').write(s)
        print(f'{n:34} {len(s):7,} byte')
    m = misure_blocco(100.0)
    print('\nmisure del blocco (H = 100):')
    for k, v in m.items():
        print(f'   {k}: {v:.4f}')
