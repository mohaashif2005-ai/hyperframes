# Backup system — read this first

On 23–24 Dec 2026 the whole film workspace was lost because it existed in
only one place (one sandbox) and was never pushed anywhere. The script and
225 finished pictures survived in Google Drive; everything else had to be
rebuilt. This system makes sure that cannot happen again. The owner does
**not** need to stay online — every layer runs by itself.

## The three layers

1. **GitHub repo (primary copy)**
   Target: `mohaashif2005-ai/mythic-archive` (private). The entire project —
   script, shot list, tools, references and (once downloaded/packed) the
   finished pictures — lives here. GitHub keeps every version, forever.
   NOTE (24 Dec 2026): the agent's GitHub token cannot create repos
   ("Resource not accessible by integration"), so until the owner creates
   the empty private repo once (github.com/new → name `mythic-archive` →
   Private), `scripts/push-backup.sh` pushes the text/tools layer to the
   hyperframes repo's current branch, and a full zip (including reference
   pictures) sits in Drive folder "Workspace backup 2026-12-24". Image
   binaries are git-ignored in hyperframes on purpose. Once the private
   repo exists: clone it over this folder, add origin, and push — from
   then on everything, binaries included, goes there.
2. **Agent pushes after every batch**
   `scripts/push-backup.sh` commits and pushes everything. Standing rule
   in NEXT-BATCH.md: no batch is finished until the push has happened.
   Because the agent has GitHub access, the owner never has to do anything.
3. **Automatic mirror to Google Drive (free, open source: rclone)**
   - `.github/workflows/drive-backup.yml` runs on GitHub's servers every
     6 hours (and on every push): it zips the repo and uploads a dated
     copy to Drive folder "The Mythic Archive - Agent Files/Backups",
     and syncs a plain mirror folder too. No computer of the owner's
     needs to be on.
   - `scripts/backup.sh` does the same from the owner's own machine
     (rclone sync + dated zips with rotation), for use with cron or a
     systemd timer. Optional — layer 3a already covers it.

## One-time setup the owner must do (2 minutes, once)

The GitHub Actions job needs Google Drive access. It reads one secret:

1. Install rclone locally once (`https://rclone.org/install.sh` or
   `sudo apt install rclone`) and run `rclone config`, create a remote
   named **`drive`** pointing at Google Drive, folder access to
   "The Mythic Archive - Agent Files".
2. `base64 -w0 ~/.config/rclone/rclone.conf` → copy the output.
3. On GitHub: repo **mythic-archive → Settings → Secrets and variables →
   Actions → New repository secret**, name `RCLONE_CONFIG_B64`, paste it.
4. Done. The workflow runs every 6 hours by itself. Test it any time with
   the "Run workflow" button on the Actions tab.

Until the secret is added, the job simply skips Drive upload with a
warning — the private GitHub repo (layers 1–2) still protects everything.

## Restoring after a disaster

- Any machine: `git clone https://github.com/mohaashif2005-ai/mythic-archive.git`
- Finished pictures also live in Drive "Images"
  (folder id 1OyZ7Vh8qE1jHSge2xpQLGT3415YO79g4); REGISTER.csv maps every
  shot to its Drive file.
- Dated zip backups are in Drive "The Mythic Archive - Agent Files/Backups".

## Rules for agents

- After every batch: run `bash scripts/push-backup.sh` before replying.
- Never keep the only copy of anything inside a sandbox.
- New pictures: pack → upload to Drive "Images" → push-backup.sh.
