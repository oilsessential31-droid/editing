#!/bin/bash
# usage: gdl.sh outfile id
out=$1; id=$2; ua="MeEditingVideoTool/1.0"
h=$(curl -sL -A "$ua" "https://drive.google.com/uc?export=download&id=$id" | head -c 20000)
uuid=$(echo "$h" | grep -o 'name="uuid" value="[^"]*"' | sed 's/.*value="//;s/"//')
curl -sL -A "$ua" "https://drive.usercontent.google.com/download?id=$id&export=download&confirm=t&uuid=$uuid" -o "$out"
