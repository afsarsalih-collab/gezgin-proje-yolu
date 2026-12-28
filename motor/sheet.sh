# sheet.sh name t1,t2,.. cols
cd "$(dirname "$0")/rem" || exit 1; rm -rf st_$1; mkdir -p st_$1; timeout 110 node r.mjs still "$2" st_$1 .25 2>&1 | grep -v -i memory | tail -4
ffmpeg -v error -y -framerate 1 -i st_$1/%03d.jpg -vf "tile=${3:-4}x$(( ( $(ls st_$1 | wc -l) + ${3:-4} - 1 ) / ${3:-4} )):padding=3" -frames:v 1 -update 1 ../sheet_$1.jpg
