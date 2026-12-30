#!/bin/bash
cd /home/user/hyperframes/chola-machine/build
export HYPERFRAMES_FFMPEG_PATH=/tmp/asfiled-tools/node_modules/@ffmpeg-installer/linux-x64/ffmpeg
export HYPERFRAMES_FFPROBE_PATH=/tmp/asfiled-tools/node_modules/@ffprobe-installer/linux-x64/ffprobe
export HYPERFRAMES_BROWSER_PATH=/tmp/chromium
export LD_LIBRARY_PATH=/tmp/al2023/lib
CLI="node ../../skills/hyperframes/scripts/plugin-cli.mjs --cli-version 0.10.81"
for seg in seg0_coldopen seg1_ch1 seg2_ch2 seg3_ch3 seg4_ch4; do
  echo "=== RENDER $seg $(date +%H:%M:%S) ==="
  $CLI render -c $seg.html -o renders/$seg.mp4 --quality delivery --workers 2 --low-memory-mode 2>&1 | grep -E "Render complete|error|Error" | tail -3
  ls -la renders/$seg.mp4 2>/dev/null
done
echo "=== ALL DONE $(date +%H:%M:%S) ==="
