#!/bin/bash
# Short do FIRE & GRACE a partir do vídeo do usuário (CapCut, 2160x3840, 60 fps, 60 s) — pedido de 01/12/2026:
# usar até exatamente 30 s (legendas dele mantidas), sticker do canal no começo e perto do fim, encerramento oficial no fim
# com a música seguindo por baixo; -14 LUFS.
set -e
SRC=${1:-/home/user/recebidos/d0112/video.mp4}; OUT=${2:-/home/user/recebidos/d0112/short-deserto-final.mp4}
REPO=/home/user/fluxo-de-edicao; ST=/home/user/clipe-deserto/sticker_fg     # sticker com o nome FIRE & GRACE inteiro
ENC=$REPO/manifestos/assets/encerramento-pt-9x16.mp4                        # 5,97 s, sem som
CUT=30; EN=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$ENC"); D=$(python3 -c "print(round($CUT+$EN,3))")
S1=0.5; S2=20.5; SX=80; SY=200                                               # sticker: 0,5 s e 20,5 s (8,2 s cada), topo esquerdo
FC="[0:v]trim=0:$CUT,setpts=PTS-STARTPTS,fps=60,fade=t=out:st=$(python3 -c "print($CUT-0.7)"):d=0.7,setsar=1[base];"
FC+="[1:v]fps=60,scale=2160:3840:flags=lanczos,setsar=1,setpts=PTS-STARTPTS[enc];"
FC+="[base][enc]concat=n=2:v=1:a=0[b0];"
FC+="[2:v]setpts=PTS+$S1/TB[st1];[3:v]setpts=PTS+$S2/TB[st2];"
FC+="[b0][st1]overlay=$SX:$SY:eof_action=pass[b1];[b1][st2]overlay=$SX:$SY:eof_action=pass,format=yuv420p[v]"
M=$(ffmpeg -hide_banner -t $D -i "$SRC" -vn -af "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | python3 -c "import sys,json;t=sys.stdin.read();print(json.dumps(json.loads(t[t.rfind('{'):t.rfind('}')+1])))")
AF=$(python3 -c "
import json;m=json.loads('$M');D=$D
print(f\"afade=t=out:st={D-1.5:.2f}:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000\")")
ffmpeg -v error -y -i "$SRC" -i "$ENC" -framerate 30 -i "$ST/s%03d.png" -framerate 30 -i "$ST/s%03d.png" \
  -filter_complex "$FC" -map "[v]" -map 0:a -af "$AF" -t $D \
  -c:v libx264 -preset medium -crf 18 -r 60 -c:a aac -b:a 256k -movflags +faststart "$OUT"
echo "ok $OUT $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT") s"
