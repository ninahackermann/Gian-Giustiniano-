# Evoluzione, inside the cell (1500-1876 m, game/cellula.js): the skin of water one goes through, the furnaces that beat like slow hearts, somebody in rubber boots who walks on a taut cord, two gates that open like flowers, a staircase of coloured glass that is played like a harp
from base import *
import mondo
from orchestra import corda
from fuga import _put, _corpo
def cella_pelle(): # a skin of water as tall as a house: it gives way, it closes again behind («blup»), and the drops run back
    sec = 1.5; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); g = rng(801)
    a = _corpo(t, [(0, 205), (.10, 128), (.16, 120), (.30, 395), (.42, 560), (sec, 590)], [(0, 0), (.012, .8), (.09, 1), (.15, .55), (.21, .95), (.33, .62), (.50, .10), (.70, 0), (sec, 0)], .62, .34); X += due(a) * .75
    for c in (0, 1): w = rng(803 + c).normal(size=n); X[c] += scivola(w, np.interp(t, [0, .10, .20, .45, 1.0, sec], [520, 900, 620, 1750, 900, 700]), 1.3) * inv(t, [(0, 0), (.02, .55), (.12, .30), (.20, .75), (.38, .34), (.80, .07), (1.3, 0), (sec, 0)]) * .62
    for q, r, p in ((.30, .0062, -.5), (.37, .0044, .45), (.455, .0052, .1), (.53, .0034, -.35), (.62, .0039, .6), (.74, .0029, -.1), (.90, .0033, .3)): _put(X, q, bolla(r, .42, .16), p)
    X = X + coda(X.mean(0), 1.1, .55, .02, .35, 81)[:, :n] * .30; colpo('cella_pelle', satura(X / np.percentile(np.abs(X), 99.8) * .85, 1.3), -15, .002, .4)
def mito_batte(): # a furnace that beats: two slow strokes, a big one and its answer, warm, with the embers that stir inside (it goes round)
    sec = 2.4; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n))
    def onda(q, k): u = ((t - q) % sec); return k * (1 - np.exp(-u / .055)) * np.exp(-u * 3.1)
    e = .16 + onda(.05, 1.) + onda(.62, .62)
    for f, a, d in ((116.666667, 1, 0), (175, .78, 1.1), (233.333333, .62, .4), (350, .50, 2.2), (466.666667, .26, .9), (700, .12, 1.7)):
        for c in (0, 1): X[c] += a * np.sin(2 * PI * round(f * sec) / sec * t + d + c * .35) * e ** (1 + f / 900)
    for c in (0, 1): X[c] += rumore(n, [(120, -20), (240, -6), (420, 0), (800, -5), (1600, -15), (4000, -34)], 811 + c) * .45 * e;
    G = grani(n, 15, (.010, .035), 420, 1500, 813, .8, 1.5); X += G / (G.std() + 1e-9) * .10; giro_dentro('mito_batte', satura(X / np.percentile(np.abs(X), 99.8) * .8, 1.25), -21)
def filo_passo(): # a rubber boot as big as a bus, on a cord as taut as a string: a soft «dum», the cord answers and gives a little
    sec = .85; n = N_(sec); t = np.arange(n) / SR; g = rng(821); x = np.zeros(n)
    for h in range(1, 10): x += np.sin(fase(146.8 * h * math.sqrt(1 + .0004 * h * h) * (1 + .055 * np.exp(-t / .05) - .012 * np.sin(2 * PI * 7.5 * t) * np.exp(-t * 4)))) * abs(math.sin(PI * h * .31)) / h ** .78 * np.exp(-t * (4.2 + 1.5 * h))
    k = filtro(g.normal(size=n), 'bandpass', (210, 760)) * np.exp(-t / .030); s = np.sin(fase(np.interp(t, [0, .05, .11, sec], [430, 610, 540, 540]))) * inv(t, [(0, 0), (.018, 0), (.045, .30), (.095, .12), (.13, 0), (sec, 0)]); x = x / np.abs(x).max() * .8 + k / np.abs(k).max() * .75 + s * .5
    x *= np.minimum(1, t / .002); X = due(x) + coda(x, .9, .6, .018, .35, 82)[:, :n] * .28; colpo('filo_passo', satura(X / np.abs(X).max() * .9, 1.3), -16, .001, .3)
def fiore_apre(): # the gate lets go: five petals as tall as a tower, one after the other, and the breath that comes out of them
    sec = 2.2; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); e = inv(t, [(0, 0), (.20, .35), (.62, 1), (1.05, .74), (1.7, .16), (sec, 0)])
    for c in (0, 1): w = rng(831 + c).normal(size=n); q = np.interp(t, [0, .35, .8, 1.3, sec], [330, 620, 1250, 1700, 1500]); X[c] += (scivola(w, q, 1.5) * .8 + scivola(w, q * 1.9, 3.5) * .35) * e * (1 + .16 * lento(n, 9, 833 + c))
    X /= np.percentile(np.abs(X), 99.5)
    for i, (q, f, p) in enumerate(((.04, 1.0, 0), (.125, 1.12, -.45), (.21, 1.19, .45), (.295, 1.34, -.75), (.38, 1.5, .75))): # a petal: thick, damp, it peels from the others
        m = N_(.34); u = np.arange(m) / SR; y = filtro(rng(835 + i).normal(size=m), 'bandpass', (260 * f, 900 * f)) * np.sin(PI * np.clip(u / .30, 0, 1)) ** 1.6 * (1 + .6 * np.sign(np.sin(2 * PI * (46 + 9 * i) * u))); y /= np.abs(y).max(); _put(X, q, y + .55 * _corpo(u, [(0, 175 * f), (.12, 250 * f), (.34, 330 * f)], [(0, 0), (.03, .8), (.14, .5), (.34, 0)]), p, .52)
    for k, (f, a) in enumerate(((349.23, .30), (523.25, .26), (698.46, .17), (1046.5, .09))): X += due(np.sin(fase(f * (1 + .003 * np.sin(2 * PI * (4.6 + .4 * k) * t + k)))) * a * inv(t, [(0, 0), (.35, .1), (.9, 1), (1.3, .7), (sec, 0)])) # and a hum of light behind it
    X = X + coda(X.mean(0), 2.2, .6, .03, .4, 83)[:, :n] * .30; colpo('fiore_apre', satura(X / np.percentile(np.abs(X), 99.7) * .8, 1.2), -17, .01, .5)
def arpa_vetro(): # one step of the staircase: a harp string (C5) and the pane of glass that rings with it
    sec = 1.9; n = N_(sec); t = np.arange(n) / SR; f = 523.2511; x = corda(f, 1.7, n, .72, [(260, 120, .8), (560, 260, 1.), (1250, 520, .8), (2600, 1100, .45)], .27, .00003, 1.15); x /= np.abs(x).max()
    v = modi([f * 2, f * 4.02, f * 5.43, f * 8.1], [.9, .55, .35, .2], [.34, .15, .07, .03], sec, 841); x = x + v; x /= np.abs(x).max(); X = due(x) + coda(x, 2.0, .5, .022, .4, 84)[:, :n] * .34; colpo('arpa_vetro', satura(X / np.abs(X).max() * .9, 1.1), -16, .0006, .5)
TUTTI = [cella_pelle, mito_batte, filo_passo, fiore_apre, arpa_vetro]
if __name__ == '__main__':
    for f in TUTTI: f(); print(f.__name__)
