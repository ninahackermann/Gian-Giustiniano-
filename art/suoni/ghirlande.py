"""The garlands of the macaws (coast course). When the kart takes one: the rustle of the flowers that wrap it, and three notes of ukulele, higher at every garland; when a garland goes away in the place of the kart:
a puff of petals and two notes that come down. In D, like the music of the course. All computed here, no recordings."""
from base import *
import mondo

def note(x, L, g=1.): # (when, note, how loud, side)
    for t, m, v, p in L:
        y = mondo.uke(m, v, .55) * .9; k = mondo.kalimba(m + 12, v, .4) * .20; z = np.zeros(max(len(y), len(k))); z[:len(y)] += y; z[:len(k)] += k; l, r = pan(p); somma(x[0], N_(t), z * l * g); somma(x[1], N_(t), z * r * g)
def fruscio(n, seme, su, giu, g=1.): # many small dry leaves and petals that slide on one another
    t = np.arange(n) / SR; e = np.minimum(1, t / su) * np.exp(-np.maximum(0, t - su) / giu); x = np.array([rumore(n, [(300, -40), (1400, -9), (3800, 0), (8000, -3), (15000, -18)], seme + c) * np.clip(.55 + .8 * lento(n, 38, seme + 5 + c), .05, 2.2) for c in (0, 1)]) * e
    return x / np.abs(x).max() * .30 * g + grani(n, 120, (.0008, .004), 2400, 9000, seme + 9, .9, 1.2, lambda k: float(np.interp(k * n / SR, [0, su, su + giu * 2], [.3, 1, 0]))) * .16 * g
def ghirlanda(j, L):
    n = N_(1.45); x = fruscio(n, 40 + 7 * j, .05, .17); note(x, L); y = np.array([coda(c, .7, .45, .012, .13, 3 + q)[q] for q, c in enumerate(orli(x, .003, .35))]); colpo('ghirlanda%d' % j, y, -16, .002, .35)
def ghirlanda1(): ghirlanda(1, [(.03, 74, .7, -.3), (.11, 78, .75, 0.), (.19, 81, .85, .3)])
def ghirlanda2(): ghirlanda(2, [(.03, 76, .7, .3), (.11, 81, .8, 0.), (.19, 85, .85, -.3)])
def ghirlanda3(): ghirlanda(3, [(.02, 78, .7, -.35), (.09, 81, .8, -.1), (.16, 86, .9, .15), (.25, 90, .9, .35)])
def petali_via(): # the flowers burst in the place of the kart
    n = N_(1.0); t = np.arange(n) / SR; x = fruscio(n, 91, .012, .15, 1.3); b = norma(np.sin(fase(np.interp(t, [0, .05, .2], [210, 120, 74]))) * np.exp(-t / .055)) * .05; p = filtro(rumore(n, [(200, 0), (1500, -3), (6000, -14)], 8), 'band', (260, 2600)) * np.exp(-t / .045); x += due(b) + due(p / np.abs(p).max()) * .26
    note(x, [(.06, 81, .6, .2), (.17, 74, .65, -.2)], .8); y = np.array([coda(c, .5, .4, .01, .11, 6 + q)[q] for q, c in enumerate(orli(x, .002, .3))]); colpo('petali_via', y, -16, .002, .3)

TUTTI = [ghirlanda1, ghirlanda2, ghirlanda3, petali_via]
if __name__ == "__main__":
    for f in TUTTI: f()
