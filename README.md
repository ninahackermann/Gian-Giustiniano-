# PULLI Grand Tour — Little birds. Big adventures.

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

Le spighe di miglio brillano e suonano come monete quando le prendi. I cubi **?** di vetro fanno girare i rulli degli oggetti: vedi *Oggetti e rulli*, in fondo.

### Trampolini, musica e colori
- Ogni ~500 m c'è un **trampolino turbo** che attraversa tutta la strada, con una fila di miglio in aria. Atterrando prendi un turbo; se fai l'acrobazia in volo (tocco o scorrimento) il turbo è più forte.
- La **musica** è pop estivo strumentale (tropical house, reggaeton, steel pan e marimba) composta in tempo reale dal gioco con Web Audio, senza voci: un brano per il menu, tre brani di corsa scelti a caso, uno festoso e uno triste per il finale. Con la Frenesia accelera e si arricchisce.
- Su iPhone l'audio si sblocca al primo tocco anche con il tasto silenzioso attivo.
- Colori saturi e caldi con una correzione colore dedicata.
- A fine partita: **Gioca ancora** o **Schermata principale**.

### Pista e rivale
- Il miglio è disposto in figure, come le monete delle piste kart: file dritte, curve che cambiano corsia e anelli che girano su se stessi (circa un gruppo ogni 160 m).
- Oltre ai trampolini grandi ci sono **rampe laterali** su una sola corsia, con qualche spiga in aria.
- **La Calopsita Ancestrale**: una calopsita antica dalle piume color terra, spine da dinosauro sulla schiena e collana d'ossa, su un kart di tronco con ruote di pietra. Corre con te ma non ti tocca; quando la superi si infuria (cresta rossa, ali spalancate, strilli), quando ti risupera fa la spavalda. In alto a sinistra vedi se sei 1° o 2°.
- Mini-turbo più fluidi: la spinta cresce gradualmente invece di uno scatto, con linee di velocità sullo schermo.

### Strada larga e planata
- La carreggiata è larga circa una volta e mezza rispetto a prima (14 m), come una pista kart: terreno, vegetazione, oggetti, rivale e arco del traguardo seguono la nuova larghezza.
- **Rampe di planata** (azzurre con ali bianche, circa ogni 1 km): l'auto vola in alto, si apre un deltaplano con ali di piume di calopsita e plana lentamente per circa 4 secondi. Spostando il dito si guida in volo e si raccoglie una scia di miglio a zig-zag; all'atterraggio c'è un piccolo turbo.

### Novità: burroni, mare e uova
- **Derapata più facile e fluida**: basta tenere il dito e spostarlo di poco di lato; l'auto entra subito in derapata e curva da sola verso l'interno, il dito allarga o stringe la traiettoria. Le scintille arrivano sempre dopo 5 secondi.
- **Auto da corsa platinata**: vernice metallizzata platino, strisce rosse da gara con filetti neri, numero 1 sulle fiancate, alettone posteriore in carbonio, splitter, minigonne, diffusore, cerchi scuri e pinze dei freni rosse.
- **Costume da cosplay più elaborato** per la ragazza (sempre con i capelli lisci e neri): abito da palco a tema calopsita con stelline, spilla a stella, maniche a sbuffo con polsini dorati, cintura dorata, gonna di tulle a strati e mantellina gialla.
- **Carreggiata ancora più larga** (18 m).
- **Uova di calopsita** 🥚 nei cubi "?": scorri in su per lanciarle avanti, in giù per lasciarle dietro. Rimbalzano e puntano la Calopsita Ancestrale: se la colpisci gira su se stessa e rallenta.
- **La rivale resta vicina**: se resta indietro accelera molto, se è troppo avanti rallenta.
- **Burroni** (circa ogni 800 m): la strada sale su una scogliera, poi c'è un salto sul mare con trampolino e una scia di miglio in aria. Non si cade mai.
- **Planata con su e giù**: dito giù = l'auto sale, dito su = scende e accelera (da tastiera ↓ e ↑).
- **Tratti sott'acqua** (circa ogni 2,4 km): la strada scende sotto il mare, una cupola di vetro protegge i ragazzi, ci sono bolle, coralli, banchi di pesci colorati e delfini che nuotano accanto all'auto; la musica si fa ovattata.

### Correzioni: derapata e nascita dei pulli
- **Derapata ripristinata**: uno scorrimento in diagonale del pollice veniva scambiato per "usa oggetto" e spegneva la derapata. Ora l'oggetto si usa solo con un colpetto rapido e nettamente verticale, mai durante la derapata. Il dito non viene più ricentrato: l'auto resta piegata nella curva (circa 30°) e scivola verso l'interno finché tieni premuto.
- **Nascita dei pulli più realistica**: la mamma si alza e arretra in fondo al nido scoprendo le uova. Ogni uovo dondola, si crepa, perde la calotta e il pulcino esce dal guscio, poi saltella fino al bordo del nido; lì i pulcini stanno in fila, sbattono le alette e guardano la mamma che si china verso di loro. Pulcini nuovi: piumino giallo, pancia rosa, occhi grandi, ciuffetto e zampette. La telecamera si avvicina al nido.

### Mamma calopsita nuova e canzoni famose
- **Mamma calopsita nuova**: più tonda e cicciottina, seduta sul nido, con piumaggio disegnato piuma per piuma, petto vaporoso, faccia gialla, guance arancioni, occhi lucidi, becco con narici, una cresta lunga ed elegante, ali con penne lunghe che si aprono quando è felice e una coda lunga.
- **Canzoni famose fischiettate**: come le calopsite dei video virali, la mamma fischietta canzoni conosciute (tutte di pubblico dominio): *Tanti auguri a te* quando nascono i pulli (è il loro compleanno!), *La Cucaracha*, *Pop Goes the Weasel* e *Shave and a Haircut* seguito dal classico fischio "da apprezzamento". Mentre canta muove la testa e la musica si abbassa per farla sentire.
- **Più fluido sui telefoni**: la risoluzione si adatta da sola alla velocità del telefono.

### Modalità di guida, avversarie e colline
- **Colline morbide**: la strada sale e scende con onde lunghe che il paesaggio segue; prima dei burroni c'è una salita lunga e dolce fino alla scogliera, e dopo una discesa altrettanto dolce.
- **Sott'acqua la strada diventa sabbia** (senza strisce), il fondale è sabbioso, con conchiglie e stelle marine ai bordi oltre ai coralli.
- **Carreggiata ancora più larga** (21 m) con **barriere** di bambù e cordoli rossi e bianchi a bordo pista.
- **Due tipi di guida**, da scegliere dopo "Gioca" e prima del percorso:
  - *Automatica*: l'auto resta sempre in strada e non rallenta ai bordi.
  - *Manuale*: nelle curve l'auto tende ad allargare (derapando verso l'interno lo eviti); fuori dall'asfalto rallenti, sull'erba poco e più in là molto; se sbatti contro le barriere ti fermi e compare "Tieni premuto per ripartire!": tieni il dito giù e riparti con una partenza a razzo.
- **Quattro avversarie**: Calopsita Ancestrale, Lutina (lutino, kart giallo), Perla (perlata, kart blu) e Faccia Bianca (faccia bianca, kart verde). Corrono vicino a te e si superano a vicenda per tutta la gara; in alto vedi la tua posizione su 5 e chi ti sta davanti; a fine gara vedi la posizione d'arrivo.
- **Uova come i gusci dei kart**: 🥚 bianco va dritto dove miri e rimbalza sulle barriere; 🥚 rosso insegue l'avversaria subito davanti (lanciato all'indietro va dritto). Le avversarie colpite girano su se stesse e rallentano. Le uova rosse escono più spesso quando sei indietro.
- **Lancio col secondo dito**: mentre un dito guida o derapa, tocca con un altro dito: un tocco lancia dritto, scorrendo a destra o a sinistra miri, scorrendo in giù lanci all'indietro. Da tastiera: E avanti, Q indietro.

## Aggiornamento: fluidità, colline e oggetti utili
- **Più fluido:** i pezzi di strada nuovi vengono costruiti poco alla volta (un pezzetto per fotogramma) invece che tutti insieme, così non ci sono più gli scatti. Risoluzione più nitida sui telefoni moderni, che si abbassa da sola solo se serve.
- **Niente più "falsi dossi":** tolto il rialzo prima dei crepacci; la strada ora sale e scende con colline dolci che seguono il paesaggio, e i salti si fanno solo sui trampolini turbo.
- **🥥 Tempesta di cocchi:** colpisce in testa le avversarie vicine, che si fermano stordite per ~2 secondi (stelline e barcollamento).
- **🌺 Scudo di petali:** una bolla rosa intorno all'auto che blocca le uova lanciate dalle avversarie.
- **Avversarie che attaccano:** se sono dietro di te ogni tanto ti lanciano un uovo rosso; se ti prende l'auto gira su sé stessa e rallenta.

## Aggiornamento: planata, colline, tramonto e avversarie più giuste
- **Planata in ogni percorso:** anche nello Sprint c'è sempre una rampa azzurra con un grande arco "PLANATA".
- **Colline vere:** la strada sale su una grande collina e poi scende dall'altra parte (mai vicino ai salti). Sullo sfondo ci sono tre file di montagne che sfumano nella foschia, così il paesaggio sembra più profondo.
- **Il giorno passa da solo:** si parte di mattina, a metà gara è pieno giorno e al nido arrivi al tramonto sul mare (il pulsante 🌅 è stato tolto).
- **Difficoltà media:** le avversarie lanciano meno uova, una alla volta, e quasi metà dei lanci va storta; gli inseguimenti si possono seminare col turbo. Rincorrono meno forte, così si può vincere.
- **Le tue uova colpiscono davvero:** le avversarie non schivano più la tua corsia, e quando vengono colpite si fermano ~2 secondi.
- **Frenesia:** sei invincibile alle uova e se tocchi un'avversaria la travolgi (si ferma come colpita da un guscio). Fuori dalla Frenesia ci si urta e si rimbalza, non si passa più attraverso.
- **Scudo di petali:** dura 9 secondi.

## Aggiornamento: oggetti più chiari, cubi giusti, colline in più
- **Usare gli oggetti come nei kart:** basta un tocco veloce in qualsiasi punto dello schermo (o un secondo dito mentre derapi). Sotto i riquadri compare la scritta che spiega cosa fare.
- **Uova che colpiscono davvero:** quando colpisci un'avversaria compare un grande fumetto "COLPITA!", schizzi di tuorlo, lei gira e si ferma ~2 secondi e tu guadagni +3 spighe. Anche il cocco e la Frenesia mostrano il fumetto.
- **Nuovo oggetto 🌾10:** aggiunge subito 10 spighe di miglio.
- **Cubi "?":** 3 file per ogni minuto di gara, ognuna con 6 cubi su tutta la larghezza della strada (impossibile non prenderne uno), e mai vicino a salti turbo o planate.
- **Le avversarie prendono un po' di miglio**, ma sono maldestre: solo quello sulla loro corsia, e lo mancano spesso.
- **Più colline:** oltre alla grande collina ce n'è una appena dopo il via e un'altra dopo il tratto sott'acqua.

## Aggiornamento: nido sempre in superficie, caschi e saluti
- **Il nido non finisce più sott'acqua:** se la distanza scelta farebbe arrivare il traguardo in mare (o su un crepaccio), viene spostato al primo tratto di strada asciutta subito dopo.
- **Via la bolla d'aria:** sott'acqua Gabri e il sergente McNugget indossano due caschi da palombaro di vetro con il collare dorato.
- **Saluti al via:** durante il conto alla rovescia il ragazzo biondo si gira, saluta e dice "Ciao, sono Gabri!"; poi la ragazza si gira e dice "Ciao, sono il sergente McNugget!" (fumetto sopra la testa e, se il telefono ha una voce italiana e l'audio è acceso, anche a voce).

## Aggiornamento: intro cinematografica
- Prima del conto alla rovescia c'è un'intro di circa 8 secondi con una musichetta tranquilla: la telecamera scende dall'alto sulla macchina, poi inquadra da vicino Gabri che si gira, saluta e dice "Ciao, sono Gabri!", poi il sergente McNugget che fa lo stesso. Alla fine la visuale torna dolcemente dietro la macchina e parte il 3-2-1 con la partenza a razzo come prima.

## Aggiornamento: Visita Roma, più dislivello, voci nuove
- **Nuovo percorso 🏛️ Visita Roma (2 minuti):** strade di sampietrini tra i palazzi, con Arco di Costantino (ci passi sotto), Colosseo, Fori, Vittoriano, Trinità dei Monti, Pincio e Villa Borghese, piazza del Popolo, Pantheon, Fontana di Trevi, Castel Sant'Angelo, Gianicolo e San Pietro. Quando passi accanto a un monumento la telecamera si gira verso di lui e compare una cartolina con una curiosità.
- **Dislivello come nelle piste di città dei kart** (studiando Rome Avanti di Mario Kart Tour): la strada sale e scende davvero. Si sale la Cordonata del Campidoglio, si salgono gli scalini di Trinità dei Monti e poi si fa una planata sui pini di Villa Borghese. Si scendono gli scalini del Pincio verso piazza del Popolo, si plana sopra la Fontana di Trevi, e il Gianicolo si sale e si scende a gradini.
- **Costa più mossa:** colline più alte (la strada sale fino a ~40 m) e scogliere rocciose sul lato del mare.
- **Voci dell'intro:** Gabri usa una voce maschile e il sergente McNugget una femminile, scelte tra le voci italiane più naturali del telefono; "McNugget" si pronuncia all'inglese.

## Aggiornamento: Roma romantica e Carbonara Gigante
- **Si parte al tramonto e si arriva di sera:** durante la gara cala la sera, si accendono le finestre dei palazzi, i lampioni verdi e le luci sui monumenti, e in cielo compaiono le stelle.
- **Strade più "da kart":** cordoli arancioni e bianchi, lampioni con il braccio sopra la strada, bancarelle con le tende a righe e la frutta.
- **Nuovi luoghi:** piazza Navona con la Fontana dei Quattro Fiumi e Sant'Agnese, la Bocca della Verità con il campanile di Santa Maria in Cosmedin, e un vicolo di Trastevere con i panni stesi sopra la strada.
- **🍝 Carbonara Gigante:** un monumento con un piatto enorme di spaghetti, guanciale, pecorino, pepe, il tuorlo e la forchetta che li arrotola, con tanto di cartolina.

## Aggiornamento: Roma come una pista di città dei kart, dossi e dune sull'isola
- **Visita Roma ridisegnata:** ogni rettilineo punta dritto su un monumento (Colosseo dietro l'Arco di Costantino, Vittoriano in cima al colle, Carbonara Gigante, Trinità dei Monti in cima alla scalinata, piazza del Popolo, Pantheon, Fontana di Trevi, Castel Sant'Angelo, San Pietro in fondo), poi una curva a 90° ci gira intorno. La telecamera resta sempre dietro l'auto.
- **Etichette piccole** che restano sopra il monumento e durano circa un secondo e mezzo.
- **Nuovo ponte Sant'Angelo** sopra il Tevere, con gli angeli sui parapetti e i muraglioni; dossi in via del Corso; palazzi con negozi, tende a righe, balconi fioriti; ringhiere di ferro su paletti di travertino.
- **Isola tropicale:** un promontorio ripido (~17°) fino a ~45 m con una cresta da cui l'auto stacca, una lunga discesa verso il mare con due dossi, e dopo il tratto sott'acqua una fila di **dune di sabbia** da saltare.
- **Salti sui dossi come nei kart:** se la strada scende più in fretta di quanto l'auto possa seguirla, l'auto stacca da terra; tocca lo schermo in volo per l'acrobazia e prendi il turbo all'atterraggio.

## Aggiornamento: grafica più ricca
- **Isola:** cordoli bianchi e rossi da pista ai bordi della strada; la costa scende con una scogliera fino a una spiaggia piatta, con ombrelloni colorati, lettini e asciugamani, chioschi tiki con sgabelli, torrette del bagnino e tavole da surf; erba da spiaggia sulle dune.
- **Roma:** Vespe parcheggiate, tavolini dei caffè con ombrellone, vasi di terracotta con fiori e alberi di limoni; meno foschia, così i monumenti lontani si vedono meglio.

## Aggiornamento: gallerie, passanti e rilievi realistici
- **Galleria nella roccia sull'isola:** a metà della salita del promontorio si entra in un tunnel di roccia illuminato da lampade calde; si esce in cima, dritti verso la cresta del salto, con il mare sotto.
- **Galleria sotto il Campidoglio a Roma:** una volta di travertino illuminata; all'uscita appare la Carbonara Gigante.
- **Passanti che salutano:** romani e turisti sui marciapiedi, bagnanti in spiaggia e tifosi dietro la ringhiera alzano il braccio e salutano quando arrivi.
- **Rilievo vero (normal map):** sampietrini, asfalto, roccia, pietra e facciate ora hanno rilievo e prendono la luce; ombre più definite anche sul telefono.

## Aggiornamento: sterzo più deciso, più curve, partenza a razzo e Roma più morbida
- L'auto non scende più sotto l'asfalto: resta sempre sopra la superficie, e prima di una galleria la planata scende da sola.
- Litorale con curve più frequenti e varie; il terreno all'interno delle curve non si piega più.
- Sterzo meno sensibile: zona morta, risposta progressiva e serve una spinta decisa per spostarsi.
- Partenza a razzo: premere sul 2 e lasciare entro l'1 = razzo pieno; premere già sul 3 = partenza più debole; tenere oltre l'1 = motore ingolfato (fumo e testacoda).
- Roma più rotonda: archi a tutto sesto sul Colosseo, palazzi con spigoli smussati, finestre ad arco con persiane e gerani, portoni ad arco.

## Aggiornamento: motivi per rigiocare
- **Punti e combo** in ogni gara: ogni azione (spighe, derapate, salti, uova a segno, sorpassi, monumenti) dà punti; concatenandole sale il moltiplicatore.
- **3 sfide per percorso**: restano finché non le completi, poi ne arriva una nuova più difficile. Ricompensa in piume 🪶.
- **Livello pilota** (l'esperienza = i punti della gara) e **Officina**: vernici, scie e cappelli per Gabri e McNugget, con anteprima dell'auto che gira.
- **Fantasma del record**: un'auto trasparente rifà la tua gara migliore e vedi il distacco in secondi.
- **Piume d'oro**: 3 nascoste sul bordo di ogni percorso.
- **Traguardi** (21), **pausa** (anche automatica quando si esce dall'app), avviso sul rettilineo finale.
- Percorsi al massimo di 2 minuti: Sprint 1:00, Classica 1:40, Visita Roma 1:30 (un giro di circuito chiuso).

## Aggiornamento: Sfida in volo e obiettivi prima del via
- Nuovo percorso **🪂 Sfida in volo · 30 s**: al via l'auto decolla col deltaplano sopra il mare. Bisogna planare per 1 km senza toccare terra o acqua. I **vortici d'aria** spingono in su (fino a circa 24 m); tra un vortice e l'altro ci sono file di spighe ad arco da prendere picchiando. Dito giù = cabra (scendi più piano, perdi velocità), dito su = picchia.
- Le sfide non compaiono più scritte durante la gara: si vedono **prima del via**, in una scheda durante la presentazione, e nella schermata del percorso.
- Finale corretto: il traguardo non cade più su un promontorio, con il nido ai piedi di una scogliera di 30 m dove non si vedeva. Viene spostato nel tratto di costa bassa più vicino. La telecamera finale inquadra il nido di tre quarti dal lato della strada, senza finire sopra l'auto.
- **Sfida in volo rifatta come burrone**: la strada sale su un altopiano e al via si salta in un canyon profondo tra pareti di roccia, con un abisso di nebbia scura sotto. Se scendi sotto il bordo delle pareti precipiti nel vuoto. All'arrivo c'è di nuovo terra.
- Comando della planata più dosato: c'è una zona morta, poi l'inclinazione cresce piano piano man mano che sposti il dito (corsa più lunga e risposta più morbida).

## Aggiornamento: Sfida in volo con atterraggio nel nido
- **Obiettivo**: attraversare il burrone sani e salvi e planare il più lontano possibile. Non ci sono più spighe in cielo.
- **Stelle**: se cadi nel vuoto le stelle dipendono dai metri fatti (1★ sotto il 40% del percorso, 2★ fino al 75%, 3★ oltre). Atterrare sull'altro lato vale 4★. Fermarsi **dentro il nido** vale 5★.
- **Traguardo**: un cerchio rosso e bianco con al centro un nido gigante di rametti, uova tutt'intorno, la mamma calopsita e una colonna di luce dorata visibile da lontano. Dopo l'atterraggio l'auto frena e si può ancora sterzare per entrare nel nido. Se si ferma dentro, le uova si schiudono una a una e i pulli saltellano verso l'auto pigolando.
- **Vortici**: ora sono 6, più larghi e con una spinta forte. Tra un vortice e l'altro si scende davvero. Dopo l'ultimo vortice l'aria si fa più pesante e si plana verso il nido.
- **Comando più morbido**: dito su = sali, dito giù = scendi (come le frecce). Zona morta piccola e risposta graduale.
- **Planata extra vicino al suolo**: in qualsiasi planata, a pochi metri da terra tenere il dito su fa galleggiare circa un secondo in più, perdendo velocità.
- Corretta la partenza: i personaggi non sono più immersi nell'erba, perché il terreno vicino alla strada resta sotto l'asfalto.
- **Rivali più vive**: girano la testa a scatti, ti guardano quando sei vicino, inclinano la testa incuriosite, sbattono le palpebre, alzano la cresta quando sono contente e la abbassano quando sono arrabbiate o colpite, si piegano in curva e ogni tanto sbattono le ali.

## Aggiornamento: ventole, monete, uovo magico, atterraggio guidato
- **Ventole**: ogni vortice d'aria esce dal basso da una grande ventola che gira, montata su una colonna di roccia che sale dall'abisso; il vento sale come una scia.
- **Monete rotanti**: 8 monete in piccoli archi tra una ventola e l'altra (bisogna picchiare un po' per prenderle).
- **Uovo magico**: uno per volo, ogni volta in un posto nascosto diverso (in cima a un vortice, vicino alle pareti, prima del nido). Se lo prendi nasce una **calopsita rara** che vola accanto all'auto; la collezione è di 6 (Lutino, Perla, Faccia Bianca, Cannella, Arlecchino, Faccia Pastello) e si vede nella schermata del percorso. Nuove sfide: prendi le monete, trova l'uovo magico.
- **Mirino di atterraggio**: vicino al nido un anello a terra mostra dove atterrerai (dorato = dentro il nido). Se atterri sul bersaglio o poco prima, l'auto rotola dentro il nido e si ferma al centro.
- Nuvole nel canyon e uno stormo di calopsite che vola con te.
- **Animazioni fluide**: le espressioni di Gabri e McNugget sfumano una nell'altra; le rivali chiudono gli occhi e aprono le ali in modo graduale; la scheda finale entra con un piccolo rimbalzo.

## Aggiornamento: calopsite in stile kart, planata come in MKT, Roma e colline
- **Calopsite nuove**: mamma, rivali e calopsite rare sono una forma unica, liscia e compatta (corpo e testa fusi insieme, senza palline attaccate), con colori sfumati: maschera gialla, guance arancio, petto più chiaro, ali arrotondate con la macchia bianca e punte scure, coda lunga, ciuffo pulito. Anche i pulli sono una forma unica e morbida con piumino giallo e pancino rosato.
- **Planata come una vela**: dito giù = cabri e sali davvero per un momento (consumi velocità), dito su = picchi e riprendi velocità. Così si può seguire l'aria e arrivare in fondo.
- **Roma, auto mai sotto il suolo**: a Ponte Sant'Angelo la strada faceva una gobba mentre il ponte era piatto, e l'auto finiva sepolta all'inizio e alla fine del ponte; ora la strada è piatta sul ponte. Se si atterra su una rampa da un salto, ora ci si appoggia sopra invece di entrarci; la rampa vale anche per chi la prende di lato.
- **Colline sulle isole**: niente più galleria dentro il promontorio: la strada sale sopra con curve a S, e anche la prima collina è più alta e con curve.

## Aggiornamento: finale della Sfida in volo
- Il finale dura molto di più (circa 10 secondi dopo l'arrivo al nido) e il protagonista è il nido: la mamma calopsita grande sta dentro il nido, sul lato opposto, e sbatte le ali mentre le uova si schiudono una a una.
- Se non atterri proprio nel nido, l'auto si ferma vicino al bersaglio; Gabri e McNugget si alzano, saltano giù, camminano (con le gambe che si muovono davvero) fino al nido, scavalcano il bordo e si fermano dentro a salutare, mentre intorno a loro nascono i pulli.
- La telecamera inquadra il nido, la mamma e i personaggi; la colonna di luce sparisce durante il finale.

## Aggiornamento: più leggero, minimappa, cosplay

- **Più leggero per il telefono**: i personaggi, i kart e i costumi vengono "cotti" in pochi pezzi (molte meno chiamate di disegno), ombre più leggere su mobile, risoluzione adattiva più ampia, HUD aggiornato solo quando cambia.
- **Particelle**: circa la metà, distribuite in modo uniforme (scie, frenesia, petali, semi) e con un tetto massimo: meno caos, stessi effetti.
- **Slot oggetti**: spariscono quando non hai oggetti.
- **Minimappa** a metà schermo a destra, come in Mario Kart Tour: tracciato, traguardo a scacchi, tu (rosso) e le avversarie.
- **Sterzata touch** più reattiva e proporzionale allo spostamento del dito; recupero più rapido nei cambi di direzione.
- **Roma**: luce più dorata e cielo più blu, meno foschia, chiome morbide; i cartelli dei monumenti mostrano solo il nome.
- **Officina → 👗 Lei / 🧥 Lui (cosplay)**: per lei Maghetta delle stelle, Gattina arancione, Piratessa, Kimono dei fiori, Fata del bosco, Astronauta, Guerriera con sciarpa rossa, Monaca stregona, Ladra felina; per lui Comandante col mantello, Completo e occhiali, Stregone bendato. Sono costumi originali ispirati a stili noti (senza nomi o simboli ufficiali), sempre coprenti.

## Protagonisti in 3D (Blender)

- `art/characters.py` modella in **Blender** (eseguito senza interfaccia, `pip install bpy`) le parti dei due protagonisti: capelli scolpiti (ciuffo biondo di Gabri, capelli lunghi con riga centrale di lei), mani con le dita, maniche con orlo, pantaloncini con pieghe, sneakers. Esporta `game/characters.js`.
- Il gioco carica il file e sostituisce le forme semplici; pose, espressioni del viso e costumi continuano a funzionare. Se il file non si carica, restano le forme di prima.
- Per rigenerare: `python art/characters.py` (con il modulo `bpy`).
- **Modelli completi**: i due protagonisti e tutti i costumi ora sono modelli interi fatti in Blender, in `game/personaggi/<id>.js`, animati da `game/personaggi.js` (braccia, gambe, gonne, capelli, occhi che si chiudono, bocca). `game/characters.js` resta come riserva se un file non si carica.
- **Officina: Capelli lei / Capelli lui**: 15 colori gratuiti, quello originale e un colore a scelta; valgono con ogni costume e vengono salvati.

### Personaggi stile kart e carrozzeria lucida
- Proporzioni chibi da kart racer: testa grande (×1,22), busto corto e tondo modellato in Blender con UV per la stampa della maglia, braccia e gambe tozze, mani grosse, scarpe tonde, occhi grandi.
- Capelli rifatti a ciocche grosse e lisce; bordo di luce cartoon sui personaggi.
- Carrozzeria come scocca liscia con fianchi bombati; vernice metallizzata con trasparente lucido che riflette cielo, orizzonte, nuvole e sole; strisce che seguono la curva del cofano.

### Kart sceglibili (Blender) e testa scolpita
- Officina → 🏎️ Kart: PULLI Spider (di serie), Freccia Laguna (monoposto allargata a due posti, alettoni, pinna a cresta di calopsita), Cocco Buggy (scafo a guscio di cocco, bambù, ibisco, bandiera a piuma), Gelato Retrò (roadster anni '50 con cromature e cono gelato). Design originali; la carrozzeria prende la vernice scelta.
- I kart partono da `art/karts.py` e vengono rifiniti da `art/blender/kart.py` → `game/modelli/kart_<id>.js`, caricati solo quando ne scegli uno.
- Testa modellata in Blender (guance piene, mento piccolo, nuca più piena) con le UV della sfera, così il viso dipinto resta al suo posto.

## Circuiti più curvi e nuova home

- **Visita Roma diventa un circuito chiuso:** si fa un giro di 3,36 km (circa 1:30), con partenza e arrivo nello stesso punto, sotto l'arco del traguardo. Ci sono 7 curve da 70° a 130°, calcolate perché l'anello si chiuda esattamente, più qualche esse sui rettilinei lunghi. Il nido è subito dopo il traguardo, a sinistra, in una zona senza palazzi, alberi o lampioni, così resta sempre visibile.
- **La costa resta aperta ma ha più curve:** c'è una nuova famiglia di curve medie, che si attenua vicino ai salti sui burroni e nel canyon della Sfida in volo.
- **Nuova schermata iniziale:** niente emoji sui pulsanti. Sono targhe inclinate in stile corsa, con bordo spesso, bordo 3D e colori diversi, e ondeggiano piano su e giù. Anche gli altri menu sono senza emoji.

## Aggiornamento: grafica nuova da kart racer (tutto modellato in Blender)

- **Personaggi**: visi ovali con guance piene, nasino, occhi a mandorla, sopracciglia espressive e capelli a ciocche morbide, per lei, Gabri e tutti i costumi (`game/personaggi/`).
- **Kart**: otto modelli completi con carrozzeria lucida, ruote e cerchi, fari, scarichi e adesivi originali. Nuovi: **Torta di Compleanno**, **Luna e Pianeti** (i pianeti con gli anelli girano) e **Glitterato** (i brillantini si muovono mentre guidi). La vernice "Colori del kart" (gratuita) lascia a ogni kart i suoi colori.
- **Calopsite**: in volo, mamma, pulli, rivali e nido rifatti con piume scolpite, ciuffo morbido, guance arancioni e occhi lucidi.
- **Visita Roma**: tredici monumenti e luoghi morbidi e riconoscibili, palazzi ocra, terracotta e giallo romano con tetti di tegole, pini marittimi, cipressi, fontanelle, limoni, vespe, tavolini, bancarelle, sampietrini. Il pomeriggio è luminoso e finisce in una sera rosata con i lampioni accesi. L'angolo del nido resta sempre libero. I modelli si scaricano solo quando scegli Roma; da lontano si usano versioni leggere.
- **Deltaplani**: cinque da scegliere in Officina (Vela Laguna, Piume di Calopsita, Petali in Fiore, Vela di Stelle, Foglia Tropicale).
- **Costumi nuovi**: **Rosa di Mezzanotte** per lei (abito prugna a grandi petali orlati d'argento, mantellina con la luna) e **Agente Laguna** per lui (completo verde petrolio, cravatta di piume, occhiali a goccia). Sostituiscono "Abito nero elegante" e "Agente in incognito".
- **Gabri e il sergente McNugget rifatti in Blender** (`art/blender/ritratti.py`, `capelli.py`, `personaggi.py`): lui viso fresco con la mascella squadrata, capelli biondo chiaro corti e sfumati dietro, maglietta con il muso del bovaro del bernese e la calopsita ancestrale intera (`stampa_maglia.py`); lei sempre in cosplay da calopsita, capelli neri lisci con taglio pari e ciuffi davanti corti. I capelli lunghi di tutti i costumi si piegano in tre tratti, passano sopra il sedile e ondeggiano con la velocità; occhi e bocca restano nitidi anche nel modello alleggerito della gara.
- **Mirtilla e Biscotto**: in Officina → Pilota guida Mirtilla da sola, con il kart **Nocciolina Turbo** e il cagnolone Biscotto nel vagoncino. Se guidano Gabri e Lei, in Officina → Vagoncino si sceglie se portare Mirtilla e Biscotto, solo Biscotto o nessuno. Ogni kart ha il suo vagoncino, che prende la stessa vernice; è solo decorativo: guida e urti non cambiano.
- **Isola in Blender**: case, palme, alberi, ombrelloni, barche, faro, chiosco e mongolfiere sulla costa (`game/isola.js`, `game/modelli/isola_*.js`, preparati da `art/blender/isola_gioco.py`).
- **Kart abbinati al personaggio**: scegliendo Agente Laguna arriva **Ombra Laguna** (una manta con periscopio e valigetta a uovo), scegliendo Capitan Brina arriva **Ufficio Volante** (una scrivania con lampade per fari, tastiera per paraurti, orologi per ruote e righello per alettone). Cambiando personaggio torna il kart di prima; un kart scelto a mano resta. Ognuno ha il suo vagoncino.
- **Targhe**: in Officina, nelle schede Lei e Lui, una targa con icona, scacchi e tre stelle mostra il nome del personaggio.
- **File**: `art/blender/` contiene gli script per Blender 5, `art/models/` i `.glb`. `modelli.py` crea `game/modelli/*.js`, letti da `game/modelli.js`. I file più pesanti sono la valle della Sfida in volo (2,2 MB), le calopsite vere (1,9 MB) e i sampietrini (1,8 MB), caricati solo quando servono (`game/karts.js`, più pesante, è stato sostituito).

### Novità: valle in volo, DeLorean e slitta
- **Sfida in volo** in una valle di montagna modellata in Blender (`art/blender/planata`, `game/planata.js`): versanti scolpiti dall'erosione, fiume, cascate, boschi, partenza e arrivo sterrati, correnti d'aria sopra guglie di roccia.
- **DeLorean** (vola: porte ad ali di gabbiano e ruote che si piegano) e **Slitta di Babbo Natale** con le renne al galoppo (`art/blender/kart_speciali.py`).
- **Calopsite** con proporzioni reali; pendii degli altri percorsi senza trama stirata; schermata iniziale con pulsanti piccoli.
- **Calopsite rimodellate penna per penna** (`art/blender/penne.py`, `calopsite_vere.py`): rivali, stormi, mamma e pulli con piume vere; restano tutte le varietà di colore.
- **Sfida in volo**: cascate a rivoli con roccia bagnata e spruzzi; la valle arriva fino al suo bordo, le montagne nascono da lì e ogni albero poggia sul terreno.
- **Roma**: sampietrini modellati pietra per pietra (`art/blender/sampietrini.py`) e veri palazzi anche sullo sfondo.
- **Velocità della gara: 100, 150 o 200**, scelta sotto i percorsi. 150 è il gioco di sempre; 100 lascia più tempo per sterzare e raccogliere il miglio; 200 è per esperti e vale più punti. Record e fantasma sono separati.
- **Salite che si sentono**: in salita il kart (e le avversarie) perde fino a un quarto della velocità, in discesa ne riprende un po'. Le salite hanno forme diverse: a gradini, con il muro all'inizio o alla fine.

## Aggiornamento: oggetti e rulli
- **Cubi di vetro**: piccoli, trasparenti e lucidi, con leggere sfumature arcobaleno e il **?** inciso dentro. Sono resi in Blender (Cycles, 40 angolazioni) e girano su sé stessi. Da 5 a 7 file per gara, mai su salti, voli e guadi.
- **Rulli come una slot machine**: prendi un cubo e i tre riquadri girano per 3-4 secondi; si ferma il primo, poi il secondo, poi il terzo. Se i primi due sono uguali l'ultimo rallenta e tamburella: tre uguali = **Frenesia**, quell'oggetto senza limiti.
- **Si usa con un tocco**, anche con il secondo dito mentre il primo tiene la derapata. Scorri in su per lanciare avanti, in giù per lanciare dietro.
- 🥚 **Uovo bianco**: parte dove punta il muso del kart. Le frecce sulla strada mostrano la traiettoria e diventano rosse se c'è un rivale in mezzo. Non è mai un colpo sicuro.
- 🔴 **Uovo rosso**: colpo sicuro, ma solo in avanti: insegue il rivale davanti a te. Lanciato indietro va dritto.
- 🪽 **Speedfly**: per 4 secondi il kart apre le ali di calopsita piegate come in picchiata, lascia una scia di luce e va 30 km/h più forte. Nessun colpo ti prende e le uova che ti inseguono perdono le tue tracce.
- 🌻 **Semi di girasole**: tre semi sulla strada, chi ci passa scivola; fermano anche le uova in arrivo.
- 🥥 **Cocco turbo**, 🧲 **calamita** (vicino a un rivale gli ruba le spighe), 🌺 **ibisco**, 🌾 **dieci spighe**.
- 🪶 **Piuma d'oro**: per qualche secondo niente ti ferma. 🐦 **Stormo**: le calopsite volano a stendere chi ti sta davanti. Escono più spesso a chi è indietro.
- Anche i rivali usano uova e semi.
- **Segni delle ruote**: solchi su sabbia, neve e terra, scia e schizzi in acqua; sull'asfalto solo un riflesso leggero e un'ombra di gomma quando si derapa.
- **File**: `game/oggetti.js`; modelli e icone in `art/blender/oggetti.py` e `art/blender/cubo_calopsita.py` (il cubo di cristallo con la calopsita; `cubo_vetro.py` è il disegno di prima).

## Aggiornamento: due percorsi nuovi
### 🎷 Jazz (codice 91)
- Quattro quartieri, uno per ogni epoca del jazz, dal tramonto alla notte: palazzi modellati in Blender, insegne al neon, cartelloni giganti, strumenti giganti e locali dai nomi inventati tra musica e pappagalli. Il locale più famoso è il **Calopsax**. Locandine, personaggi e locali sono tutti originali.
- **La parata bloccata nel traffico**: slalom tra auto ferme e gente che canta e balla. Chi viene urtato cade a domino, anche per colpa dei rivali.
- **Terrazza sul burrone**: Sincopina e Beccobasso ballano di notte su un disco gigante e fanno scat.
### 🧬 Evoluzione, prima «Origini» e «Da Zero a Noi» (codice 99)
- Quattro miliardi e mezzo di anni in una gara, con un orologio che scorre fino a oggi: Terra di lava e meteoriti, mondo dei microbi (i batteri urtati si dividono in due), interno della cellula col DNA, mare del Cambriano, dinosauri, primati, marcia dell'uomo. Cartelli da museo lungo la strada.
- **Mare in piedi**: le pareti d'acqua restano sollevate ai lati e sopra la strada, con vortici e granchi blu.
- **Laboratorio del Tempo**: una galleria arrivata dall'anno 2626. Per circa dieci secondi la strada sparisce, poi l'Uovo Temporale parte davanti al kart e si torna nel passato.
- **Accampamento**: capanna di ossa e pelli, fuoco, Neanderthal che escono a salutare, sapiens che ballano, arco di roccia con pitture rupestri.
- **Fango, non asfalto**: il fondo cambia con le ere (basalto con crepe incandescenti, sabbia, fango, terra battuta), con pozzanghere, solchi e impronte di dinosauri e poi di piedi umani. Un fosso separa la pista dal resto, che sta rialzato.
- **Dinosauri in movimento**: un gigante attraversa e si passa sotto la pancia, un T-rex corre sul bordo e ruggisce, triceratopi in mezzo alla pista da schivare, piccoli dinosauri che scappano. Qualcuno, fuori epoca, compare anche tra gli uomini preistorici.
- **Il burrone**: si attraversa guidando sulla schiena di un titanosauro che fa da ponte.
- **File**: `game/jazz.js`, `game/palazzi.js`, `game/parata.js`, `game/ballo.js`, `game/vita.js`, `game/tempo.js`, `game/fango.js`, `game/dino.js`; modelli da `parigi_jazz.py` (le facciate dei palazzi), `palazzi_jazz.py` (tetti, balconi, cupole), `panorama_jazz.py` (la città sullo sfondo), `insegne_jazz.py`, `locandine_jazz.py`, `scena_jazz.py`, `terrazza_jazz.py`, `origini.py`, `laboratorio.py`, `fango.py`, `dinosauri.py` in `art/blender/`.
## Aggiornamento: spettacolo, tenuta e leggerezza
### Guida
- **Guida col dito** (`game/derapata.js`): il kart va dove va il dito, sempre nella stessa misura (circa 3 metri di strada per ogni centimetro) e si ferma dove si ferma il dito, così si può mirare a una spiga, a una piuma, a un cubo. Sotto ci sono gomme che tengono: un dito fermo che trema non sposta nulla, e un dito che strofina a destra e a sinistra carica le scintille mentre il kart resta sulla sua linea. Chi ti tocca si scosta: gli avversari non spostano più il tuo kart. Codice nostro, provato con giocatori simulati che vedono tardi, tremano e correggono a scatti.
- **Rampe** (`game/salto.js`): fatte della stessa materia e dello stesso colore della strada di ogni percorso.
- Tolti gli striscioni a triangolini da tutti i percorsi, comprese le bandierine sul Colosseo.
### 🎷 Jazz
- Coda di macchine con la gente che balla sui tetti e cade a domino quando passa un kart (`game/parata.js`, `game/attori.js`).
- **Strada pianoforte**: i tasti si abbassano, si accendono e suonano sotto le ruote. **Trombe giganti** che lanciano anelli dorati e danno la spinta. **Insegne volanti** che accompagnano il kart (`game/banda.js`, insegne da `insegne_volanti.py`).
- **Terrazza del tip tap** che si alza in volo e **notte stellata** con tre coppie che ballano tra le costellazioni (`game/sogno.js`).
- Musica jazz originale con pianoforte e sax; i ballerini seguono il tempo.
### 🧬 Origini
- **Big Bang** prima della partenza (`game/bigbang.js`): scena a parte di otto secondi, dal buio alle galassie alla Terra fusa; si salta con un tocco. Galassie, nebulosa e crosta della Terra calcolate da `cielo_origini.py`.
- **Vulcani** (`game/vulcani.js`, da `vulcani_origini.py`): uno gigante davanti alla partenza e quattro lungo il rettilineo, con fontane di lava, fumo e lapilli che cadono in pista (un anello mostra dove).
- **Laboratorio** (`game/rianima.js`, da `laboratorio_due.py`): la dottoressa calopsita in camice rianima Frankencip su una piattaforma che vola davanti al kart; chi le passa sotto prende la scossa turbo.
### 🏜️ Deserto
- **Mongolfiere** (`game/mongolfiere.js`): una quarantina, quattro modelli, uno a forma di calopsita. Si alzano dalla sabbia, accompagnano i due voli e attraversano la strada nel rettilineo finale; qualcuna lascia cadere un regalo.
### Leggerezza
- Meno particelle ovunque, forme più semplici per ciò che è lontano o piccolo (`game/leggero.js`), oggetti ripetuti disegnati in un colpo solo. La nitidezza dell'immagine non è stata abbassata.
