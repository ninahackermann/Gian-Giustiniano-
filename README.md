# PULLI Island Drive

Gioco di guida 3D nel browser: una decappottabile rossa da corsa (targa **PULLI**) corre su una strada costiera tropicale infinita e generata proceduralmente, con spiagge bianche, mare turchese, delfini, isole di roccia calcarea, palme, giungla e calopsite in volo.

## Come si gioca
Apri `game/index.html` da un server web locale (ad esempio `python3 -m http.server` dentro `game/`). three.js viene caricato da jsDelivr.

Nella schermata iniziale (il sole sorge e tramonta sul mare, le calopsite volano) tocca **Scegli la modalità di gioco** e scegli quanto è lontano il **nido delle calopsite**: Sprint (~1 min), Classica (~1:40), Lunga (~3 min) o Maratona (~5 min). Raccogli più miglio che puoi: al nido ti aspetta una calopsita gigante che cova, e il miglio consegnato vale da 1 a 5 stelle (il record di stelle e di tempo per ogni distanza viene salvato).

| Azione | Tastiera | Touch |
| --- | --- | --- |
| Partenza turbo (tieni premuto quando compare il **2** del conto alla rovescia) | Spazio / ↑ | tieni premuto lo schermo |
| Sposta l'auto tra le corsie | ← → / A D | scorri il dito a destra/sinistra (niente pulsanti) |
| Derapata (in curva; scintille blu, arancioni, viola; rilascia per il turbo) | Spazio / Shift | come in Mario Kart Tour: tieni la sterzata per circa mezzo secondo e l'auto salta in derapata da sola; resta in derapata finché tieni giù il dito; sterzare verso l'interno e muovere il dito avanti e indietro carica più in fretta; alza il dito per il turbo |
| Usa oggetto | E / X | scorri in su o tocca gli oggetti in alto |
| Visuale, ora del giorno, audio | C, T, M | pulsanti a destra |

Dopo il via l'auto accelera da sola e non si ferma mai. La guida è semi-automatica (smart steering): l'auto segue la strada da sola, anche nei tratti sul mare, e rallenta lo spostamento prima del bordo, così non ci sbatte mai.

### Al nido
Tutte le calopsite del percorso volano dalla mamma; i due ragazzi consegnano il miglio, che vola spiga per spiga nel nido.
- ⭐⭐⭐⭐⭐: dalle uova nascono i pulli e tutti fischiettano felicissimi con la mamma.
- ⭐⭐⭐–⭐⭐⭐⭐: la mamma fischietta felice e muove il collo su e giù a tempo.
- ⭐–⭐⭐: la mamma prende il nido e vola via sul mare; i due ragazzi si abbracciano e piangono. Se premi troppo presto durante il conto alla rovescia, l'auto si ingolfa per un attimo.

Le spighe di miglio brillano e suonano come monete quando le prendi. I cubi **?** danno tre oggetti: 🥥 cocco turbo, 🧲 calamita per il miglio, 🌺 ibisco magico (velocità extra), 🌾 spiga d'oro. Se escono tre oggetti uguali parte la **Frenesia** per 15 secondi: l'auto diventa arcobaleno, sputa miglio a raffica e le calopsite si radunano felici attorno all'auto.
