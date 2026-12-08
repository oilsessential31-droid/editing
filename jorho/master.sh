# master one raw render: two-pass loudnorm -14 LUFS / TP -1.5, strip metadata, QA sheet
# usage: master.sh <id>
cd /home/user/revwhoprick1-ship-it/me-editing/out
S=/tmp/claude-0/-home-user-editing/7988f890-cf14-59a9-b649-68e489012a6c/scratchpad/c10/final
mkdir -p $S
id=$1; in=b41_$id.raw.mp4
J=$(ffmpeg -hide_banner -i $in -af loudnorm=I=${LUFS:--14}:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
g(){ echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i $in -map_metadata -1 -c:v copy -af "loudnorm=I=${LUFS:--14}:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 -c:a aac -b:a 192k $S/$id.mp4
ffmpeg -v error -y -i $S/$id.mp4 -vf "fps=1,scale=160:-1,tile=11x2" -frames:v 1 $S/qa_$id.jpg
echo "$id $(ffprobe -v error -show_entries format=duration -of csv=p=0 $S/$id.mp4)s"
