M=/home/user/revwhoprick1-ship-it/me-editing; D=/tmp/claude-0/-home-user-editing/7988f890-cf14-59a9-b649-68e489012a6c/scratchpad/c10; cd $M
B=$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell)
rm -rf out/bundlem out/bundlesp; npx remotion bundle src/index.ts --public-dir=/tmp/claude-0/-home-user-editing/7988f890-cf14-59a9-b649-68e489012a6c/scratchpad/pubmar --out-dir=out/bundlesp >out/mp.log 2>&1 || { echo BUNDLE_FAIL; exit 1; }
for id in ${IDS:-sp-lonely sp-money sp-school sp-slow}; do
  npx remotion render out/bundlesp D1-$id out/b41_$id.raw.mp4 --browser-executable=$B --concurrency=4 --timeout=240000 >out/mp_$id.log 2>&1 && bash $D/master.sh $id | tail -1 || echo "FAIL $id"
  rm -f out/b41_$id.raw.mp4
done; echo ALLDONE
