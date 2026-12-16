# PULLI Island Drive

Gioco di guida 3D nel browser: una decappottabile rossa da corsa (targa **PULLI**) corre su una strada costiera tropicale infinita e generata proceduralmente, con spiagge bianche, mare turchese, delfini, isole di roccia calcarea, palme, giungla e calopsite in volo.

## Come si gioca
Apri `game/index.html` da un server web locale (ad esempio `python3 -m http.server` dentro `game/`). three.js viene caricato da jsDelivr.

Nella schermata iniziale (il sole sorge e tramonta sul mare, le calopsite volano) tocca **Scegli la modalità di gioco** e scegli quanto è lontano il **nido delle calopsite**: Sprint (~1 min), Classica (~1:40), Lunga (~3 min) o Maratona (~5 min). Arriva al nido più in fretta che puoi: sotto il tempo obiettivo prendi tre stelle, e il record per ogni distanza viene salvato.

| Azione | Tastiera | Touch |
| --- | --- | --- |
| Partenza turbo (tieni premuto quando compare il **2** del conto alla rovescia) | Spazio / ↑ | tieni premuto lo schermo |
| Sterza | ← → / A D | trascina il dito a destra/sinistra, oppure ◀ ▶ |
| Derapata (in curva; scintille blu, arancioni, viola; rilascia per il turbo) | Spazio / Shift | come in Mario Kart Tour: tieni il dito sullo schermo e spostalo a destra/sinistra, l'auto derapa finché tieni giù il dito; sterzare verso l'interno e muovere il dito avanti e indietro carica più in fretta; alza il dito per il turbo. Oppure DRIFT |
| Usa oggetto | E / X | scorri in su o tocca gli oggetti in alto |
| Visuale, ora del giorno, audio | C, T, M | pulsanti a destra |

Dopo il via l'auto accelera da sola e non si ferma mai. Se premi troppo presto durante il conto alla rovescia, l'auto si ingolfa per un attimo.

Le spighe di miglio brillano e suonano come monete quando le prendi. I cubi **?** danno tre oggetti: 🥥 cocco turbo, 🧲 calamita per il miglio, 🌺 ibisco magico (niente rallentamenti fuori strada), 🌾 spiga d'oro. Se escono tre oggetti uguali parte la **Frenesia** per 15 secondi: l'auto diventa arcobaleno, sputa miglio a raffica e le calopsite si radunano felici attorno all'auto.
