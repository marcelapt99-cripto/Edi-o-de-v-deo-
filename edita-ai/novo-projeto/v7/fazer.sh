set -e
for x in a b c; do
  bash ../juntar.sh trechos_$x.txt corte_$x.mp4 >/dev/null 2>&1
  j=$(ffmpeg -nostdin -i corte_$x.mp4 -vn -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
  g(){ echo "$j" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
  af="loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true"
  ffmpeg -nostdin -y -v error -i corte_$x.mp4 -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af "$af" -ar 48000 -c:a aac -b:a 192k -movflags +faststart final_$x.mp4
  ffmpeg -nostdin -y -v error -i final_$x.mp4 -c:v libx264 -crf 24 -maxrate 5M -bufsize 10M -preset medium -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart previa_$x.mp4
  echo feito $x
done
