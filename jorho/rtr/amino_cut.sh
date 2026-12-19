#!/bin/bash
# build one 30fps source from chunks: name a b
D=/tmp/claude-0/s/006186900770/scratchpad; cd $D
L=amino/chunks.txt; : > amino/concat.txt; i=0
while read n a b; do
  ffmpeg -nostdin -v error -y -ss $a -to $b -i amino/dl/$n/v.bin -r 30 -c:v libx264 -crf 17 -preset veryfast -c:a aac -ar 48000 -ac 2 -b:a 192k amino/c$i.mp4
  echo "file '$D/amino/c$i.mp4'" >> amino/concat.txt; i=$((i+1))
done < $L
ffmpeg -v error -y -f concat -safe 0 -i amino/concat.txt -c copy pub/amino/adam.mp4
