# Un viso per ogni personaggio (eseguito dentro personaggi.py). La base e' quella dei due viaggiatori veri (ritratti.py): qui cambiano
# testa, taglio e colore degli occhi, sopracciglia, naso, bocca, trucco e carnagione, cosi' non ci sono due facce uguali.
# Regola per tutti: l'iride e' sempre coperta sopra e sotto dalle palpebre (niente occhi sbarrati) e la bocca e' chiusa o sorride appena.
# Gennaio 2027: Mirtilla, Agente Laguna, Guerriera, Comandante, Capitan Brina, Stregone e Strega delle erbe ridisegnati da zero; nuovi i quattro del mondo fatato (fate.py).
def piano(x1, y1, x2, y2): n = math.hypot(y1 - y2, x1 - x2); a, b = (y1 - y2) / n, (x2 - x1) / n; return a, b, x1 * a + y1 * b      # retta per due punti: direzione verso fuori e distanza dal centro
LEI = dict(SK='#f2b48c', zig=.034, masc=.108, lato=.026, mento=.052, naso=.112, nw=.074, nla=-.265, ponte=.064, lar=.975, alt=1.07, guance=0.0,
    EA=13.2, EB=9.4, low=.62, tilt=3.4, iris=8.6, iy=.6, ix=-.4, EL=-3.0, EO=24.5, I=('#120805', '#4a2413', '#a5693a'), lash='#0c080e', lid='#b0705a', brow='#17100f',
    B=((12.0, 8.4), (13.4, 15), (15.6, 24), (15.8, 31.5), (11.8, 41)), bt=.0055, bw=1.75, coda=(6.4, 5.6), folte=1.0, ombra=('#a5604a', .50), gote=('#ff8a3c', .50, -23, 45, 8, 10), lent=0, neo=None,
    W=12.4, YB=-30.0, sor=3.0, sto=1.0, su=3.3, giu=4.4, col='#c9455f', dentro='#6a1526', luc=(.2, .9), aperta=0.0, canino=0, spesse=1.0)
LUI = dict(SK='#ffceb4', viso=None, lar=.955, occhiaia=1, naso=.118, nw=.098, nh=.080, nla=-.282, ponte=.074, pw=.060, fossetta=0.0, barba=.28,
    EA=12.2, EB=9.0, low=.66, tilt=-.5, iris=8.0, iy=.3, ix=-.5, EL=1.2, EO=23.5, I=('#23424f', '#5b8fa3', '#b4dbe0'), lash='#7a4f2e', lid='#e0987e', palp='#f3b096', brow='#b08c64',
    B=((15.2, 9.5), (16.4, 15), (17.2, 23), (16.6, 31), (13.6, 39)), bt=.0050, bw=1.9, lent=0, neo=None,
    W=18.0, YB=-33.6, sor=4.0, sto=.8, su=2.0, giu=2.8, col='#d08278', dentro='#94493c', luc=(.36, .5), aperta=0.0, canino=0, spesse=1.0)
VOLTI = {
    # ---- il mondo fatato: viso fine e giovane, occhi grandi con la riga scura, orecchie a punta
    # Dama delle falene: elegante e un po' misteriosa, occhi verde giada all'insu', palpebre prugna, labbra di mora
    'falena': dict(bello=1, stella=1, SK='#f3cdb8', zig=.038, masc=.126, lato=.022, mento=.058, naso=.088, nw=.060, nla=-.262, ponte=.048, lar=.970, alt=1.075,
        EA=14.8, EB=10.6, low=.64, tilt=3.8, iris=10.2, iy=.5, ix=-.3, EL=-3.2, EO=24.8, I=('#123038', '#4f9c8c', '#d2f4e2'), lash='#1c0f22', lid='#9a5f86', brow='#3a2140',
        B=((15.2, 9.6), (16.8, 15.5), (18.8, 24), (18.0, 32), (13.8, 41)), bt=.0040, bw=1.55, coda=(6.0, 4.8), ombra=('#7d4a8a', .52), gote=('#e8838e', .34, -22, 44, 8, 11),
        W=11.2, YB=-30.6, sor=3.0, sto=.8, su=3.3, giu=4.3, col='#a8436a', dentro='#571b36', luc=(.2, .85)),
    # Principe dei rovi: fiero e gentile, occhi color mora, sopracciglia d'argento scuro, mezzo sorriso da un lato
    'rovi': dict(bello=1, SK='#f6d3c2', viso=(5, 10, piano(.250, -.010, .210, -.170), piano(.210, -.170, .050, -.306), piano(.262, -.120, .237, -.300), .308, .026, .024, .016), lar=.930, occhiaia=0, naso=.092, nw=.062, nh=.058, nla=-.272, ponte=.058, pw=.046, fossetta=0.0, barba=0.0,
        EA=14.2, EB=9.6, low=.62, tilt=3.4, iris=9.5, iy=.5, ix=-.3, EL=-2.2, EO=25.0, I=('#2b0a1c', '#a23560', '#f3b0c8'), lash='#2a2230', lid='#d08f86', palp='#efbfae', brow='#6d7486',
        B=((13.4, 9.2), (15.4, 15), (17.9, 24), (17.6, 32), (13.6, 41.5)), bt=.0044, bw=1.6, coda=(3.0, 2.0), W=11.2, YB=-32.2, sor=2.9, sto=1.6, su=1.8, giu=2.5, spesse=.85, col='#c9787a', dentro='#7f353c'),
    # Fata dell'alba: dolce e luminosa, viso piu' tondo, occhi azzurri come il cielo appena sveglio, lentiggini, labbra di corallo
    'alba': dict(bello=1, SK='#fbd6c0', zig=.026, guance=.022, masc=.108, lato=.026, mento=.046, naso=.082, nw=.062, nla=-.252, ponte=.036, lar=.985, alt=1.05,
        EA=14.0, EB=10.8, low=.68, tilt=2.2, iris=10.0, iy=.4, ix=-.3, EL=-3.8, EO=24.8, I=('#16395c', '#58a8d8', '#e2f8ff'), lash='#5a3226', lid='#e39a84', brow='#b4754f',
        B=((14.0, 9.2), (16.0, 15.5), (17.6, 24), (16.6, 31.5), (12.8, 39.5)), bt=.0040, bw=1.5, coda=(3.6, 3.0), ombra=('#ff9f7c', .40), gote=('#ff7f78', .50, -22, 42, 8.5, 11), lent=1,
        W=12.2, YB=-29.6, sor=4.6, sto=.3, su=2.3, giu=3.2, col='#e8736f', dentro='#8f3236', luc=(.22, .8), spesse=.90, aperta=3.2),
    # Mirtilla, una bimba vera: viso tondo, nasino all'insu', lentiggini, occhi nocciola, sorriso tranquillo
    'mirtilla': dict(SK='#f7c9ac', occhiaia=0, palp='#efb698', zig=.010, guance=.050, masc=.060, lato=.046, mento=.016, naso=.084, nw=.084, nla=-.240, ponte=.020, lar=1.025, alt=1.020,
        EA=12.4, EB=10.6, low=.72, tilt=.4, iris=9.3, iy=.5, ix=-.3, EL=-4.4, EO=25.0, I=('#2a1508', '#8a5520', '#e0ac58'), lash='#3b2316', lid='#d88f70', brow='#5d3721',
        B=((13.6, 10.5), (15.8, 16), (16.8, 24), (15.6, 31), (12.2, 38)), bt=.0046, bw=1.8, gote=('#ff7a64', .44, -24, 42, 8.5, 11), ombra=('#e2987a', .16), lent=1,
        W=12.8, YB=-32.4, sor=4.6, sto=.8, su=1.7, giu=2.3, spesse=.7, col='#d47b6e', dentro='#8d3b35', luc=(.36, .5)),
    # Agente Laguna: uomo di mare, carnagione olivastra, naso dritto, sopracciglia folte, occhi verde acqua, mezzo sorriso di chi ha capito tutto
    'laguna': dict(SK='#e4b494', viso=(6, 18, piano(.259, -.010, .233, -.186), piano(.233, -.186, .130, -.297), piano(.262, -.120, .238, -.293), .298, .020, .020, .036), lar=.950, occhiaia=0, naso=.128, nw=.096, nh=.074, nla=-.286, ponte=.086, pw=.056, fossetta=0.0, barba=0.0,
        EA=12.2, EB=8.3, low=.62, tilt=.8, iris=7.8, iy=.4, ix=-.5, EL=1.4, I=('#0c2a2c', '#2f817c', '#a6dccb'), lash='#21130c', lid='#a66c52', palp='#d7a184', brow='#402619',
        B=((16.6, 9.6), (18.6, 15), (20.2, 23), (19.2, 31.5), (15.0, 40)), bt=.0066, bw=1.8, W=12.4, YB=-33.0, sor=3.8, sto=.6, su=1.5, giu=2.2, spesse=.8, col='#b9705c', dentro='#7c3a2c'),
    # ---- lei: dolce e sognante, viso piu' tondo, occhi viola grandi e morbidi
    'maga': dict(SK='#f6c3a2', guance=.030, zig=.024, masc=.112, mento=.050, naso=.100, nw=.070, nla=-.255, ponte=.050, lar=.985, alt=1.06,
        EA=12.6, EB=9.7, low=.64, tilt=2.0, iris=9.1, iy=.5, ix=-.3, I=('#1a1033', '#57439a', '#b3a0ea'), lash='#171022', lid='#a9708a', brow='#2a1c2e',
        B=((13.6, 9.0), (15.6, 15.5), (17.2, 24), (16.4, 32), (12.6, 40)), bt=.0043, bw=1.6, coda=(3.6, 3.2), folte=.9, ombra=('#9a6bb8', .42), gote=('#ff7f96', .42, -22, 43, 8, 10),
        W=11.0, YB=-30.2, sor=3.6, sto=.3, su=3.0, giu=4.2, col='#d95c7e', luc=(.22, .8)),
    # furbetta: occhi verdi all'insu', lentiggini, sorriso storto
    'gattina': dict(SK='#f3b890', guance=.016, zig=.040, masc=.125, mento=.046, naso=.094, nw=.072, nla=-.250, ponte=.046, lar=.985, alt=1.05,
        EA=13.2, EB=8.9, low=.56, tilt=5.4, iris=8.5, iy=.5, ix=-.2, I=('#14230c', '#557a2b', '#bcd36e'), lash='#1a100c', lid='#c07a55', brow='#2c1810',
        B=((11.6, 9.0), (13.8, 15), (17.2, 24), (18.6, 32), (16.0, 41)), bt=.0046, coda=(8.2, 7.6), ombra=('#c9703c', .40), gote=('#ff8f5a', .45, -21, 42, 8, 11), lent=1,
        W=12.0, YB=-29.6, sor=4.6, sto=1.8, su=2.8, giu=3.6, col='#d0604f'),
    # spavalda: abbronzata, sopracciglia folte, naso deciso, neo vicino alla bocca
    'piratessa': dict(SK='#dd9d70', zig=.044, masc=.096, lato=.034, mento=.046, naso=.120, nw=.078, nla=-.272, ponte=.080, lar=.985, alt=1.06,
        EA=13.0, EB=8.3, low=.60, tilt=2.2, iris=8.0, iy=.5, I=('#1a1006', '#6a4a1d', '#cda055'), lash='#100b0a', lid='#9c5f40', brow='#1a110d',
        B=((10.6, 8.0), (12.0, 14.5), (15.2, 24), (16.4, 32), (13.4, 42)), bt=.0070, bw=1.8, coda=(5.0, 3.6), ombra=('#7c4430', .50), gote=('#e0704a', .36, -22, 46, 7, 11), lent=1, neo=(-33.5, 17),
        W=13.6, YB=-30.2, sor=4.0, sto=2.6, su=3.0, giu=4.2, col='#b4413c'),
    # delicata: occhi lunghi e sottili, sopracciglia dritte, bocca piccola a cuore, colore rosa sotto gli occhi
    'kimono': dict(SK='#f9d0b6', guance=.014, zig=.024, masc=.116, mento=.050, naso=.090, nw=.068, nla=-.262, ponte=.040, lar=.980, alt=1.07,
        EA=13.4, EB=7.8, low=.52, tilt=2.9, iris=7.9, iy=.5, I=('#0c0605', '#2f170e', '#7a4a2e'), lash='#0d090c', lid='#c98a78', brow='#1c1414',
        B=((13.4, 9.6), (14.6, 16), (15.4, 24), (14.8, 31), (12.6, 38.5)), bt=.0048, coda=(7.2, 4.0), folte=.85, ombra=('#e0646c', .42), gote=('#ff7d88', .46, -19, 38, 7, 12),
        W=9.6, YB=-29.8, sor=2.6, sto=.2, su=3.7, giu=4.2, col='#c71f3c', luc=(.25, .7)),
    # gentile: mento a punta, occhi verde chiaro, lentiggini, trucco appena verde
    'fata': dict(SK='#fad2b4', zig=.046, masc=.138, mento=.070, naso=.092, nw=.064, nla=-.250, ponte=.052, lar=.985, alt=1.07,
        EA=12.8, EB=9.4, low=.66, tilt=1.4, iris=8.8, iy=.4, I=('#10301c', '#3f8c58', '#b0e4ac'), lash='#2a1a18', lid='#d18f78', brow='#3a2620',
        B=((14.4, 9.6), (16.4, 16), (17.6, 24), (16.4, 31.5), (12.2, 39)), bt=.0040, bw=1.5, coda=(3.0, 2.6), folte=.85, ombra=('#7fbf8a', .34), gote=('#ff8a8a', .44, -20, 40, 8, 12), lent=1,
        W=11.6, YB=-30.4, sor=3.8, sto=-.6, su=2.8, giu=3.9, col='#e2707c', luc=(.25, .7)),
    # allegra e semplice: quasi senza trucco, occhi azzurri, sorriso largo che scopre appena i denti
    'astronauta': dict(SK='#e9ae86', guance=.018, zig=.026, masc=.092, lato=.034, mento=.048, naso=.108, nw=.080, nla=-.270, ponte=.058, lar=.990, alt=1.055,
        EA=12.4, EB=8.9, low=.64, tilt=.6, iris=8.4, iy=.4, I=('#122638', '#3c6c92', '#abd6ea'), lash='#120d12', lid='#b57a5c', brow='#1a1211',
        B=((12.8, 8.6), (14.0, 15), (15.2, 24), (14.6, 32), (11.0, 40)), bt=.0064, bw=1.8, coda=(1.8, 1.0), folte=.6, ombra=('#b5705a', .22), gote=('#f58a62', .36, -22, 43, 8, 11),
        W=14.4, YB=-28.8, sor=4.8, sto=.4, su=2.4, giu=3.3, col='#c8695f', luc=(.35, .5), aperta=3.0),
    # guerriera delle piume: pelle bruna e calda, zigomi alti, occhi d'ambra, sguardo fiero ma gentile, un velo verde acqua sulle palpebre
    'guerriera': dict(SK='#966a58', zig=.036, masc=.098, lato=.030, mento=.050, naso=.106, nw=.088, nla=-.268, ponte=.050, lar=.985, alt=1.070,
        EA=13.4, EB=9.2, low=.62, tilt=3.0, iris=8.5, iy=.5, I=('#1d0f05', '#8f5d17', '#f0c456'), lash='#0d0709', lid='#6c4030', brow='#1a0f0c',
        B=((12.8, 8.6), (14.6, 15), (16.8, 24), (16.6, 32), (12.6, 41)), bt=.0058, bw=1.8, coda=(5.6, 4.6), folte=1.0, ombra=('#2b8f88', .46), gote=('#b5523a', .40, -22, 45, 8, 11),
        W=13.2, YB=-30.4, sor=3.4, sto=.7, su=3.6, giu=4.7, col='#a04a45', dentro='#4d1a1a', luc=(.28, .7), spesse=1.05),
    # strega delle erbe: pelle chiara e rosata con le lentiggini, occhi verde foglia, guance fresche, sorriso dolce
    'monaca': dict(SK='#f6cbb2', zig=.022, masc=.092, lato=.034, mento=.036, naso=.094, nw=.070, nla=-.256, ponte=.046, lar=.990, alt=1.055, guance=.018,
        EA=13.0, EB=9.8, low=.64, tilt=2.0, iris=8.9, iy=.5, I=('#14260f', '#5a8f3c', '#cbe596'), lash='#3a1c12', lid='#d38a6c', brow='#9a5436',
        B=((13.0, 9.0), (14.8, 15), (16.6, 24), (16.0, 32), (12.4, 40)), bt=.0046, bw=1.6, coda=(4.2, 3.0), folte=.8, ombra=('#c98a5e', .28), gote=('#ff7b62', .46, -23, 44, 8.5, 11), lent=1,
        W=12.0, YB=-30.4, sor=3.8, sto=-.6, su=2.6, giu=3.5, col='#cf5d57', dentro='#7c2529', luc=(.3, .6), spesse=.9),
    # sorniona: zigomi alti, occhi d'oro molto all'insu', riga di trucco lunga, sorriso da un lato
    'felina': dict(SK='#e5ab84', zig=.052, masc=.128, mento=.054, naso=.102, nw=.066, nla=-.262, ponte=.070, lar=.975, alt=1.07,
        EA=14.0, EB=8.2, low=.50, tilt=6.4, iris=8.1, iy=.6, I=('#251504', '#94651a', '#efc25a'), lash='#09070b', lid='#92604e', brow='#120d12',
        B=((10.4, 8.2), (13.2, 15), (17.8, 24.5), (19.6, 33), (17.2, 43)), bt=.0052, coda=(10.5, 9.0), ombra=('#5c3a66', .58), gote=('#d9785c', .34, -20, 47, 7, 10),
        W=12.6, YB=-29.8, sor=3.6, sto=3.0, su=3.4, giu=4.6, col='#8e2c52', luc=(.18, .9)),
    # dispettosa: sopracciglia ad angolo, rossetto lucido, un canino che spunta
    'diavoletta': dict(SK='#f6c5a8', zig=.046, masc=.134, mento=.066, naso=.096, nw=.068, nla=-.255, ponte=.060, lar=.978, alt=1.06,
        EA=13.4, EB=8.8, low=.58, tilt=4.6, iris=8.5, iy=.6, I=('#220808', '#7d2620', '#d9735c'), lash='#0a070a', lid='#b26a5e', brow='#150e12',
        B=((9.4, 8.0), (12.6, 15), (18.2, 24), (19.0, 31), (13.6, 40.5)), bt=.0058, coda=(7.6, 6.6), ombra=('#a8322c', .42), gote=('#ff7a6a', .34, -21, 44, 8, 10),
        W=12.8, YB=-29.6, sor=4.4, sto=2.2, su=3.6, giu=4.8, col='#cf1531', luc=(.14, 1.0), canino=1),
    # aristocratica: pallida, viso affilato, sopracciglia sottili e alte, rossetto vino
    'dama': dict(SK='#fbdfce', zig=.042, masc=.120, mento=.058, naso=.110, nw=.062, nla=-.280, ponte=.078, lar=.955, alt=1.095,
        EA=13.4, EB=8.2, low=.56, tilt=3.4, iris=8.0, iy=.5, I=('#07060a', '#2a2631', '#77707f'), lash='#08060a', lid='#b98a88', brow='#0f0c12',
        B=((12.8, 8.6), (15.6, 15), (19.0, 23.5), (18.4, 31), (12.4, 41)), bt=.0040, bw=1.5, coda=(8.4, 6.0), ombra=('#5a3048', .52), gote=('#e58a94', .20, -22, 44, 8, 11), neo=(-27.5, 15.5),
        W=10.6, YB=-30.0, sor=1.9, sto=.6, su=3.8, giu=4.8, col='#7c1230', luc=(.22, .8)),
    # Rosa di Mezzanotte: la piu' vicina alla ragazza calopsita, in versione sera
    'abito_nero': dict(SK='#f4bc98', zig=.038, mento=.054, naso=.108, nw=.070, lar=.970, alt=1.08,
        EA=13.6, EB=9.0, low=.60, tilt=4.0, iris=8.5, iy=.6, I=('#140a10', '#522a34', '#b07a6c'), lash='#0a070c', lid='#a8687a', brow='#150f14',
        B=((12.2, 8.2), (14.0, 15), (16.8, 24), (16.8, 31.5), (12.2, 41.5)), bt=.0050, coda=(7.6, 6.0), ombra=('#8a3f62', .52), gote=('#f0786e', .38, -23, 45, 8, 10), neo=(-12.5, 36),
        W=12.0, YB=-30.0, sor=3.0, sto=1.2, su=3.6, giu=4.7, col='#b62a4c', luc=(.16, 1.0)),
    # comandante delle mongolfiere: gioviale, guance rosse di vento, occhi nocciola che sorridono, naso tondo, baffoni castani
    'comandante': dict(SK='#f2b898', viso=(5, 15, piano(.262, -.010, .240, -.190), piano(.240, -.190, .136, -.300), piano(.263, -.120, .242, -.293), .300, .014, .022, .016), occhiaia=1, naso=.138, nw=.122, nh=.084, nla=-.276, ponte=.070, pw=.064, fossetta=0.0, barba=0.0,
        EA=12.4, EB=9.0, low=.60, tilt=-.6, iris=8.0, iy=.4, ix=-.5, EL=1.2, I=('#1f0f06', '#7d4a1c', '#d9a052'), lash='#4a2815', lid='#cf8468', palp='#e5a484', brow='#63402f',
        B=((16.6, 9.0), (19.0, 15), (20.8, 23), (20.0, 31.5), (15.6, 40)), bt=.0074, bw=1.9, W=13.0, YB=-34.6, sor=4.0, sto=.5, su=1.5, giu=2.4, spesse=.8, col='#c5705c', dentro='#84392d'),
    # Capitan Brina: pelle chiara arrossata dal freddo, occhi azzurri come il ghiaccio, rughe buone, sopracciglia bianche folte
    'impiegato': dict(SK='#f2bea6', viso=(6, 17, piano(.260, -.010, .236, -.190), piano(.236, -.190, .134, -.298), piano(.262, -.120, .240, -.292), .298, .016, .020, .022), occhiaia=1, naso=.134, nw=.112, nh=.082, nla=-.280, ponte=.076, pw=.062, fossetta=0.0, barba=0.0,
        EA=12.0, EB=8.4, low=.62, tilt=-1.0, iris=7.8, iy=.3, ix=-.5, EL=1.0, I=('#173a58', '#5fa3cf', '#d8f4ff'), lash='#8d8578', lid='#d98a74', palp='#e9a890', brow='#e9eef3',
        B=((17.6, 8.8), (19.0, 14), (20.2, 22), (18.6, 31), (13.4, 41)), bt=.0095, bw=1.9, W=12.6, YB=-33.6, sor=4.0, sto=.4, su=1.5, giu=2.3, spesse=.8, col='#cc7866', dentro='#8a4034'),
    # astronomo delle comete: giovane e gentile, viso fine, occhi viola grandi con una stellina accesa dentro, sopracciglia morbide, mezzo sorriso
    'stregone': dict(bello=1, stella=1, SK='#f4c8ac', viso=(5, 9, piano(.248, -.010, .203, -.165), piano(.203, -.165, .036, -.307), piano(.262, -.120, .236, -.300), .309, .027, .022, .012), lar=.935, occhiaia=0, naso=.084, nw=.062, nh=.056, nla=-.266, ponte=.046, pw=.046, fossetta=0.0, barba=0.0,
        EA=14.4, EB=10.6, low=.68, tilt=2.2, iris=9.9, iy=.4, ix=-.3, EL=-2.6, EO=25.0, I=('#1c1140', '#6a4fb8', '#cbb8f6'), lash='#141226', lid='#cf8f7c', palp='#eeb79d', brow='#222a4c',
        B=((12.6, 9.4), (15.0, 15.5), (17.6, 24), (17.6, 32), (13.6, 41)), bt=.0056, bw=1.7, coda=(3.4, 2.4), W=10.8, YB=-32.0, sor=3.4, sto=.8, su=1.8, giu=2.5, spesse=.85, col='#cf8076', dentro='#8a4038'),
    # l'Arciere d'autunno (elfo): pelle bruna, occhi d'ambra, sopracciglia scure, sorriso calmo e sicuro
    'elfo': dict(bello=1, SK='#a4735c', viso=(5, 11, piano(.252, -.010, .214, -.176), piano(.214, -.176, .060, -.305), piano(.262, -.120, .238, -.299), .306, .026, .024, .016), lar=.935, occhiaia=0, naso=.096, nw=.070, nh=.060, nla=-.272, ponte=.056, pw=.048, fossetta=0.0, barba=0.0,
        EA=14.0, EB=9.6, low=.64, tilt=2.8, iris=9.4, iy=.5, ix=-.3, EL=-2.4, EO=25.0, I=('#27150a', '#b87a22', '#ffe08c'), lash='#160b09', lid='#7a4a38', palp='#94604a', brow='#2e1712',
        B=((13.6, 9.4), (15.6, 15.5), (17.7, 24), (17.2, 32), (13.4, 41)), bt=.0050, bw=1.65, coda=(3.0, 2.0), W=11.8, YB=-32.4, sor=3.6, sto=.8, su=2.0, giu=2.8, spesse=.95, col='#a85e50', dentro='#5a2622'),
}
