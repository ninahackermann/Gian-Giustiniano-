#!/bin/bash
# all the moments of the course 104 again, with the new road
cd /tmp/claude-0/s/147152636510/scratchpad; export NODE_PATH=$(npm root -g); J="$(cat guida_c.txt)"; CARTELLA=capo_film
giro() { rm -rf film/$2; W=390 H=844 DPR=1.5 DA=$5 timeout 900 ./con3.sh $1 $CARTELLA 850 "PORT=$1 W=390 H=844 DPR=1.5 DA=$5 node film.js capovolta:104 film/$2 $3 $4 2 \"${6:-$J}\"" 2>&1 | grep -v "GPU stall" | cut -c1-300; }
( giro 8801 a_piega via 200 0.01; giro 8801 c_specchio 1830 95 2.4; giro 8801 d_canne 2580 120 2.4 ) &
( giro 8802 b_salto 1500 190 2.4; giro 8802 c2_gemella 2130 150 2.4 'g.st.u+=((g.st.s<2290?3.6:g.st.s<2350?-3.4:3)-g.st.u)*.035;if(g.st.v<36)g.st.v=36'; giro 8802 g_nido 4210 170 2.4 ) &
( giro 8803 f_pezzi 3760 290 2.4; giro 8803 e_vite 2990 165 2.4 ) &
wait; echo FILM4 FATTO
