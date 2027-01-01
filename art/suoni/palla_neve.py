"""The giant snowball of the snow course (game/gol.js): the soft thump of packed snow, a stand full of penguins that cheers, the same one that is sorry. All computed here, no recordings."""
from base import *
from animali import voce

BECCO = [(820, 260, 1), (1750, 420, .85), (3100, 700, .42), (5200, 1300, .14)] # the throat of a penguin: a small trumpet with a cold
def pinguino(f, sec, P, seme, ruvido=1.5, su=1.0): # P: where the tone goes (part of the length, times f)
    n = N_(sec); t = np.linspace(0, 1, n); s, k = zip(*P); g = f * np.interp(t, s, k) * (1 + .018 * np.sin(2 * PI * 7.5 * t * sec + seme)); a = inv(t, [(0, 0), (.06, 1), (.72, .82), (1, 0)])
    w = voce(g, sec, [(c * su, l, v) for c, l, v in BECCO], 26, .82, ruvido, a, .10, seme); q = voce(g * 1.047, sec, [(c * su, l, v) for c, l, v in BECCO], 20, .9, ruvido, a, 0, seme + 50) # two voices at once, as they really have
    return norma(w + .55 * q) * .2

def neve_tump():
    n = N_(.62); t = np.arange(n) / SR; x = np.sin(fase(np.interp(t, [0, .03, .16, .62], [290, 215, 132, 104]))) * np.exp(-t * 17) * 1.0; x += filtro(rng(3).normal(size=n), 'band', (240, 900)) * np.exp(-t * 26) * 1.1
    c = grani(n, 620, (.003, .010), 1500, 5200, 7, .3, 1.5)[0] * inv(t, [(0, 0), (.006, 1), (.10, .55), (.34, .12), (.62, 0)]); x = norma(satura(x, 1.6)) * .19 + norma(c) * .062; colpo('neve_tump', coda(orli(x, .001, .1), .5, .4, .006, .10), -15, .001, .12)

def boato_pinguini(): # they jump, beat their wings and trumpet, each in its own way, for two seconds
    n = N_(2.7); L = np.zeros((2, n)); r = rng(11)
    for i in range(34):
        q = .02 + 1.9 * (i / 34) ** .85 + .05 * r.random(); f = 250 + 190 * r.random(); u = r.random()
        if u < .55: w = pinguino(f, .20 + .10 * r.random(), [(0, .82), (.3, 1.22), (1, .92)], i, 1.4, 1 + .25 * r.random())
        elif u < .85: w = pinguino(f * 1.1, .42 + .2 * r.random(), [(0, .75), (.25, 1.3), (.7, 1.38), (1, .9)], i, 1.7, 1 + .2 * r.random())
        else: w = np.concatenate([pinguino(f * k, .105, [(0, .9), (.4, 1.2), (1, 1)], i * 5 + j, 1.2, 1.2) for j, k in enumerate((1, 1.08, 1.16, 1.24))])
        g = (.55 + .45 * r.random()) * (1 if q < 1.2 else .6); a, b = pan(1.5 * r.random() - .75); w = w[:n - N_(q) - 1]; L[0, N_(q):N_(q) + len(w)] += w * g * a; L[1, N_(q):N_(q) + len(w)] += w * g * b
    for i in range(120): # the small wings that clap
        q = .05 + 2.1 * r.random() ** 1.2; m = N_(.035); w = filtro(r.normal(size=m), 'band', (900 + 700 * r.random(), 3200)) * np.exp(-np.arange(m) / SR * 130) * .17 * (1 - q / 2.6); a, b = pan(1.6 * r.random() - .8); i0 = N_(q); L[0, i0:i0 + m] += w * a; L[1, i0:i0 + m] += w * b
    x = np.array([coda(c, .9, .45, .02, .20, 9 + j)[j] for j, c in enumerate(L)]); colpo('boato_pinguini', orli(x, .004, .5), -17, .002, .3)

def oh_pinguini(): # «ooooh»
    n = N_(1.5); L = np.zeros((2, n)); r = rng(23)
    for i in range(13):
        q = .16 * r.random(); w = pinguino(255 + 130 * r.random(), .85 + .25 * r.random(), [(0, 1.12), (.16, 1.25), (.5, 1.0), (1, .62)], i + 70, .8, .72 + .12 * r.random()); a, b = pan(1.5 * r.random() - .75); w = w[:n - N_(q) - 1]; L[0, N_(q):N_(q) + len(w)] += w * a; L[1, N_(q):N_(q) + len(w)] += w * b
    L = filtro(L, 'low', 2600, 2); x = np.array([coda(c, .8, .4, .02, .18, 19 + j)[j] for j, c in enumerate(L)]); colpo('oh_pinguini', orli(x, .01, .4), -18, .002, .3)

TUTTI = [neve_tump, boato_pinguini, oh_pinguini]
if __name__ == "__main__":
    for f in TUTTI: f()
