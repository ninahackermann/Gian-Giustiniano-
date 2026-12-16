# PULLI Island Drive

Gioco di guida 3D nel browser: una decappottabile rossa da corsa (targa **PULLI**) corre su una strada costiera tropicale infinita e generata proceduralmente, con spiagge bianche, mare turchese, delfini, isole di roccia calcarea, palme, giungla e calopsite in volo.

## Come si gioca
Apri `game/index.html` da un server web locale (ad esempio `python3 -m http.server` dentro `game/`). three.js viene caricato da jsDelivr.

Nella schermata iniziale (il sole sorge e tramonta sul mare, le calopsite volano) tocca **Scegli la modalità di gioco** e scegli quanto è lontano il **nido delle calopsite**: Sprint (~1 min), Classica (~1:40), Lunga (~3 min) o Maratona (~5 min). Raccogli più miglio che puoi: al nido ti aspetta una calopsita gigante che cova, e il miglio consegnato vale da 1 a 5 stelle (il record di stelle e di tempo per ogni distanza viene salvato).

| Azione | Tastiera | Touch |
| --- | --- | --- |
| Partenza a razzo (regole di Mario Kart Tour, vedi sotto) | Spazio / ↑ | tocca e tieni premuto lo schermo |
| Sposta l'auto tra le corsie | ← → / A D | scorri il dito a destra/sinistra (niente pulsanti) |
| Derapata (in curva; scintille blu, arancioni, viola; rilascia per il turbo) | Spazio / Shift | come in Mario Kart Tour: con il dito giù spostalo di lato e l'auto entra morbida in derapata; il verso scelto resta fisso finché non alzi il dito, e muovendo il dito l'auto si sposta solo di lato. Le scintille blu arrivano dopo 5 s di derapata (arancioni a 7 s, viola a 9 s); alza il dito per il mini-turbo |
| Usa oggetto | E / X | scorri in su o tocca gli oggetti in alto |
| Acrobazia in volo sui trampolini | Spazio / ↑ | tocca o scorri lo schermo mentre l'auto è in aria |
| Visuale, ora del giorno, audio e musica | C, T, M | pulsanti a destra (audio anche nella schermata iniziale) |

**Partenza a razzo** (come in Mario Kart Tour): tocca e tieni premuto quando compare il **2**. Se tocchi già sul **3** il motore si ingolfa e l'auto gira su se stessa. Poi:
- tieni premuto oltre il VIA → *Partenza a razzo*;
- lascia sull'**1** → *Super partenza* (turbo più lungo);
- lascia esattamente al **VIA!** → *Partenza perfetta* (il turbo più lungo);
- se lasci ancora sul 2, o premi solo sull'1, nessun turbo.

Dopo il via l'auto accelera da sola e non si ferma mai. La guida è semi-automatica (smart steering): l'auto segue la strada da sola, anche nei tratti sul mare, e rallenta lo spostamento prima del bordo, così non ci sbatte mai.

### Al nido
Tutte le calopsite del percorso volano dalla mamma; i due ragazzi consegnano il miglio, che vola spiga per spiga nel nido.
- ⭐⭐⭐⭐⭐: dalle uova nascono i pulli e tutti fischiettano felicissimi con la mamma.
- ⭐⭐⭐–⭐⭐⭐⭐: la mamma fischietta felice e muove il collo su e giù a tempo.
- ⭐–⭐⭐: la mamma prende il nido e vola via sul mare; i due ragazzi si abbracciano e piangono. Se premi troppo presto durante il conto alla rovescia, l'auto si ingolfa per un attimo.

Le spighe di miglio brillano e suonano come monete quando le prendi. I cubi **?** danno tre oggetti: 🥥 cocco turbo, 🧲 calamita per il miglio, 🌺 ibisco magico (velocità extra), 🌾 spiga d'oro. Se escono tre oggetti uguali parte la **Frenesia** per 15 secondi: l'auto diventa arcobaleno, sputa miglio a raffica e le calopsite si radunano felici attorno all'auto.

### Trampolini, musica e colori
- Ogni ~500 m c'è un **trampolino turbo** che attraversa tutta la strada, con una fila di miglio in aria. Atterrando prendi un turbo; se fai l'acrobazia in volo (tocco o scorrimento) il turbo è più forte.
- La **musica** è pop estivo strumentale (tropical house, reggaeton, steel pan e marimba) composta in tempo reale dal gioco con Web Audio, senza voci: un brano per il menu, tre brani di corsa scelti a caso, uno festoso e uno triste per il finale. Con la Frenesia accelera e si arricchisce.
- Su iPhone l'audio si sblocca al primo tocco anche con il tasto silenzioso attivo.
- Colori saturi e caldi con una correzione colore dedicata.
- A fine partita: **Gioca ancora** o **Schermata principale**.
