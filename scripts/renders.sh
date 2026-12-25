#!/bin/bash
# alle vaste beelden naar renders/, drie tegelijk
cd "$(dirname "$0")"; printf '%s\n' "voorgevel 215,38 -.12 1500x1200" "plein 215,38 -.12 1600x1200" "plein_rechts 235,36 -.1 1600x1200" "toren 215,38 -.12 1100x1250" "ingang 215,38 -.05 1400x1150" "fronton 215,38 -.12 1500x1050" "zijgevel 262,32 0 1500x1150" "wit_huis 215,38 -.12 1500x1100" "lucht 225,42 -.1 1500x1150" "lucht_achter 140,45 .1 1500x1150" |
xargs -P 3 -L 1 sh -c './render.sh --camera $0 --zon $1 --licht=$2 --formaat $3 --samples ${SAMPLES:-72} >/dev/null 2>&1 && echo $0'
