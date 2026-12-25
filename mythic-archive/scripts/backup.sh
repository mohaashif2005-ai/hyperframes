#!/bin/bash
# Local backup using the open-source tool rclone:
#   1) syncs this folder to Google Drive (remote "drive", see BACKUP.md)
#   2) uploads a dated zip and keeps only the newest 14 in Drive
# Run by hand, or from cron, e.g. every 6 hours:
#   0 */6 * * * /path/to/mythic-archive/scripts/backup.sh >> ~/backup.log 2>&1
set -eu
cd "$(dirname "$0")/.."
REMOTE="drive:The Mythic Archive - Agent Files"
STAMP=$(date -u +%Y-%m-%d-%H%M)

rclone sync . "$REMOTE/mythic-archive-mirror" \
  --exclude ".git/**" --exclude "backup-*.zip" --quiet

zip -rq "/tmp/backup-$STAMP.zip" . -x ".git/*"
rclone copy "/tmp/backup-$STAMP.zip" "$REMOTE/Backups" --quiet
rm -f "/tmp/backup-$STAMP.zip"

# rotation: keep newest 14 dated zips in Drive
rclone lsf "$REMOTE/Backups" --include "backup-*.zip" | sort | head -n -14 | while read -r old; do
  rclone deletefile "$REMOTE/Backups/$old" --quiet || true
done

echo "backup $STAMP done"
