#!/bin/bash
# foto_capo.sh <number> <s0|via> <n> <dt> <cols> [js] : pictures of the course 104 from capo_g, shrunk
cd /tmp/claude-0/s/147152636510/scratchpad; export NODE_PATH=$(npm root -g); P=${PP:-8795}; rm -f img/l$1.png
W=390 H=844 ./con3.sh $P ${CART:-capo_g} 118 "PORT=$P W=390 H=844 DA=${DA:-0} node fotoc.js capovolta:104 img/l$1.png $2 $3 $4 844 $5 \"${6:-$(cat guida_c.txt)}\"" 2>&1 | grep -v "GPU stall" | cut -c1-900 | head -n 8
bl/bin/python -I - $1 <<'P'
import sys; from PIL import Image
i=Image.open('/tmp/claude-0/s/147152636510/scratchpad/img/l%s.png'%sys.argv[1]).convert('RGB'); i.thumbnail((1900,1900)); i.save('/tmp/claude-0/s/147152636510/scratchpad/img/l%s.jpg'%sys.argv[1],quality=88)
P
