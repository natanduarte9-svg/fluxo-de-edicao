#!/bin/bash
# Short do FIRE & GRACE a partir do vídeo do usuário (CapCut, 2160x3840, 60 fps, 60 s) — pedido de 01/12/2026:
# usar até exatamente 30 s (legendas dele mantidas), sticker do canal no começo e perto do fim, encerramento oficial no fim
# com a música seguindo por baixo, um pouco mais baixa (-4,4 dB, descida de 0,6 s) na tela de encerramento; -14 LUFS.
set -e
SRC=${1:-/home/user/recebidos/d0112/video.mp4}; OUT=${2:-/home/user/recebidos/d0112/short-deserto-final.mp4}
REPO=/home/user/fluxo-de-edicao; ST=/home/user/clipe-deserto/sticker_fg     # sticker com o nome FIRE & GRACE inteiro
ENC=$REPO/manifestos/assets/encerramento-pt-9x16.mp4                        # 5,97 s, sem som
MUSICA=${MUSICA:-}                                                           # música original (opcional): continua no encerramento
CUT=${CUT:-30}; EN=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$ENC"); D=$(python3 -c "print(round($CUT+$EN,3))")
S1=5.3; S2=20.5; SX=${SX:-80}; SY=${SY:-200}                                               # sticker: 5,3 s (logo depois do título) e 20,5 s (8,2 s cada), topo esquerdo
TIT=${TIT:-/home/user/recebidos/d0112/tit}                                     # abertura: titulo_frames.py (0-6 s)
FC="[0:v]trim=0:$CUT,setpts=PTS-STARTPTS,fps=60,format=gbrp[v0];"
FC+="[5:v]fps=60,format=gbrp,tpad=stop_mode=add:stop_duration=$CUT:color=black[luz];"
FC+="[v0][luz]blend=all_mode=addition:shortest=1[v1];"
FC+="[4:v]setpts=PTS-STARTPTS[tt];[v1][tt]overlay=0:0:eof_action=${TIT_FIM:-pass},fade=t=out:st=$(python3 -c "print($CUT-0.7)"):d=0.7,setsar=1[base];"
FC+="[1:v]fps=60,scale=2160:3840:flags=lanczos,setsar=1,setpts=PTS-STARTPTS[enc];"
FC+="[base][enc]concat=n=2:v=1:a=0[b0];"
FC+="[2:v]setpts=PTS+$S1/TB[st1];[3:v]setpts=PTS+$S2/TB[st2];"
FC+="[b0][st1]overlay=$SX:$SY:eof_action=pass[b1];[b1][st2]overlay=$SX:$SY:eof_action=pass,format=yuv420p[v]"
AIN=(-i "$SRC"); AMAP="0:a"
if [ -n "$MUSICA" ]; then
  OFF=$(/root/lemo-opuscar/.venv/bin/python "$(dirname "$0")/alinhar.py" "$SRC" "$MUSICA"); echo "música alinhada em $OFF s"
  AIN=(-ss "$OFF" -t "$D" -i "$MUSICA"); AMAP="6:a"
fi
M=$(ffmpeg -hide_banner "${AIN[@]}" -t $D -vn -af "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | python3 -c "import sys,json;t=sys.stdin.read();print(json.dumps(json.loads(t[t.rfind('{'):t.rfind('}')+1])))")
AF=$(python3 -c "
import json;m=json.loads('$M');D=$D
print(f\"volume='if(lt(t,{$CUT}),1,if(lt(t,{$CUT}+0.6),1-0.4*(t-{$CUT})/0.6,0.6))':eval=frame,afade=t=out:st={D-1.5:.2f}:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000\")")
ffmpeg -v error -y -i "$SRC" -i "$ENC" -framerate 30 -i "$ST/s%03d.png" -framerate 30 -i "$ST/s%03d.png" \
  -framerate 30 -i "$TIT/t%03d.png" -i "$TIT/luz.mp4" "${AIN[@]}" \
  -filter_complex "$FC" -map "[v]" -map "$AMAP" -af "$AF" -t $D \
  -c:v libx264 -preset medium -crf 18 -r 60 -c:a aac -b:a 256k -movflags +faststart "$OUT"
echo "ok $OUT $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT") s"
