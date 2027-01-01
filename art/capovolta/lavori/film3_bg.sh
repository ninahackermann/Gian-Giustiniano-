#!/bin/bash
cd /tmp/claude-0/s/147152636510/scratchpad; export NODE_PATH=$(npm root -g); J="$(cat guida_c.txt)"; CARTELLA=capo_film
giro() { W=390 H=844 DPR=1.5 DA=$5 timeout 900 ./con3.sh $1 $CARTELLA 850 "PORT=$1 W=390 H=844 DPR=1.5 DA=$5 node film.js capovolta:104 film/$2 $3 $4 2 \"$6\"" 2>&1 | grep -v "GPU stall" | cut -c1-300; }
rm -rf film/b_salto film/c2_gemella
giro 8801 b_salto 1500 190 2.4 "$J" &
giro 8802 c2_gemella 2130 150 2.4 'g.st.u+=((g.st.s<2290?3.6:g.st.s<2350?-3.4:3)-g.st.u)*.035;if(g.st.v<36)g.st.v=36' &
wait; echo FILM3 FATTO
