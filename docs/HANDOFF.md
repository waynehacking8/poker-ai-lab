# HANDOFF: poker-ai-lab, the long-term strongest Chipzen HUNL bot

Updated 2026-11-30 13:25 UTC. This file is the working memory across sessions and compactions. Read "Now" first, then
the roadmap's "Where we are" (branch `research`, `docs/research/roadmap.md`). History: `docs/handoff-log-2026-11-30.md`
(G0 to GP1, Season 16), `docs/handoff-log-2026-11-24.md` (X1 to D2a). Key points only (Wayne 2026-11-30).

## Now (2026-11-30 13:25 UTC)

* **Nothing runs** on gb10-c or gb10-d. No agent, driver or wait loop is live.
* **GP1 done** (14.60 to 14.62, every stage reviewed and CONFIRMED). Outcome row: per-name fitted nets leave the
  candidate path (closed at 1,000 matches); next is the safety blend on the cold-start arm x3.
* **GP2 spec written, not started** (roadmap "### GP2.", research 96be7ca). Wayne 2026-11-30: start it in a new
  session. Scope:
  * Stage R: the hosted limits and x3 timed under them.
  * Stage P: where the time goes.
  * Stage S: blend screen, seed 136 (x3e, x3u, x3r).
  * Stage B: blend read, seed 137.
  * Stage F: fast form, seed 138, about 100x target, judged as itself.
  * Part T: property tests (seeded numpy, no install).
  * Part X: removal list (nothing removed without Wayne's yes).
  * Budget: 16 box-hours, cap 27.5.
* **Next steps:**
  1. GP2 plan review (fresh plan-verifier, cap 2).
  2. Build on `gp2` from `gp1` 01c5510 (archive only), then build verification (cap 2).
  3. Stages R, P, S, B, F on gb10-d under `~/gp2-run`, each reviewed before the next.
  4. A fresh Fable roadmap agent writes the spec GP2's outcome table selects.
* **Stage R needs one external read:** chipzen.ai/rules is client-rendered and the API returns 403 from gb10-c. Hand
  Wayne a ready prompt for a Claude session on his PC (ego-browser, signed in). Without it, T is the smallest limit any
  source states (spec fallback). Sources disagree: our notes say 5 s per decision; the literature studies say 1 s or
  200 ms.
* **Live:** `poker-ai-lab-v5` is the Season 17 entry (entered 2026-11-30 09:25 UTC, Wayne's yes). Round robin 12-01
  to 12-04, playoffs 12-05 to 12-06. Season 18 (next week) splits fields of 32 or more into Gold and Silver leagues.
  The account holds v5, v4, v3 (all UPLOADED); v3 is the one to give up at the next upload (Wayne's yes then).
* **Waiting on Wayne** (never blocking):
  * Deleting gb10-d scratch: `~/gp1-build`, `~/gp1-fix2*`, `~/gp1-vD`, `~/gp1-verify*` (18 paths).
  * The HF repo `poker-ai-lab-hunl-v5` going public (his step; allowed after 2026-11-29 23:59 UTC).

## Standing rules (Wayne)

* **Language:** think, work and reply in English. Chinese only when he asks for it in that message ("explain in Chinese"), for that reply.
* **Docs:** key points only: numbers, verdicts, paths, next actions. No narration.
* **Goal:** the long-term strongest bot ("future king"), not a season. Think from first principles.
* **Architecture:** opponent model plus decision procedure plus safety blend. No new per-opponent expert, gate class or
  switched fixed strategy (2026-11-21, 2026-11-27).
* **Who decides:** design calls are the main session's. Open questions and any STOP go to a fresh Fable roadmap
  agent, never to Wayne. Wayne's yes is needed for uploads, swaps, registrations, deletions and installs.
* **Upload gate:** at least 80% against each of the 23 league opponents over 400 matches, plus a head-to-head win over
  `holdem-chipzen` 102b05e (Wilson lower bound above 50%), a fresh verifier CONFIRMED, then Wayne's yes.
* **Gates per slice:** plan review READY/REVISE (cap 2), build verifier (cap 2, then fix first-hand), and per stage
  the review in research `docs/research/review/`: the self-check (`recnum.py`), a fresh evidence verifier and a
  separate omissions reader. Then the experiments entry, roadmap "Where we are", restore.md and HANDOFF, pushed.
* **Repos:** `origin` is PUBLIC. Branches `research` and `holdem-chipzen` go to origin and archive. Code branches and
  `train-essentials` go to the private archive only.
* **Boxes:**
  * All compute runs on gb10-d. gb10-c is the control seat only: no Python env, no install (reaffirmed 2026-11-30).
  * gb10-d is shared. Keep poker on cores 0 to 17 and watch swap.
  * While `ppw.campaign` or `ppw.monitor` runs there (check: `ps -eo pid,args | grep -E "[p]pw\.(campaign|monitor)"`),
    do only ssh reads.
  * GPU commands run under `flock /tmp/gpu-job.lock`. The page-cache drop is attempted and logged; gb10-d has no
    passwordless sudo.
* **Box hygiene:**
  * Ship code with `git -c core.autocrlf=false archive`; send scripts with scp; launch long runs with `setsid -f`.
  * Kill by pid, never `pkill -f` a pattern the ssh command line contains.
  * Wait loops end on a dead driver as well as on the done and failed markers.
  * Times come from `ssh gb10-d 'date -u "+%F %H:%M"'`; the box clock is UTC+8.
* **chipzen.ai:** never contacted from a box. From gb10-c, Wayne allowed replay fetches: one fetcher, 3 s pacing,
  stop at the first 429. Account actions go through Wayne's PC session (ego-browser).

## Where things are

* **Plan and results:** research `docs/research/roadmap.md` ("Where we are", "### GP2."), `experiments.md` (14.57 to
  14.62 are GP0 and GP1), `restore.md` (clean-machine entry, code lines, data).
* **Code:**
  * `gp1` 01c5510 (worktree `~/poker-ai-lab-gp1`, archive only) is GP2's base. `gp0` e1424cd is in `~/poker-ai-lab-gp0`.
  * The v5 shipped line is tag `v5-c1v5` = `c1v5-root` b14b176.
* **gb10-d:**
  * `~/gp1-run` holds `code` and `stageD`, `stageS`, `stageB`; drive outputs; `archive`.
  * Also there: `~/gp0-run`, and `~/chipzen-replays` (45,037 files).
  * The seed registry `~/poker-ai-lab-rl/tools/seed_registry.txt` ends at 135.
* **train-essentials** (archive): GP1 stage tarballs 85af4b6 (D), 167444e (S), a4ad36c (B); GP0 ef36730.
* **HF:** `poker-ai-lab-hunl-v5` (v5), `poker-ai-lab-hunl-ppo` (fb2-900); both uploaded private; making v5 public is Wayne's step.

## Traps

* A `bash -c "while pgrep -f PATTERN"` chain matches its own command line; wait on a pid with `kill -0`.
* Never replace a bash script a live run executes; ship fixes under a new path.
* RL weights are `*.npz` and gitignored: commit with `git add -f`.
* Hosted bot: pure Python plus numpy (numba is not deployable; compiled extensions unverified until GP2 Stage R).
* `deploy/Dockerfile` copies rl files by name: a new runtime module or table goes there and in `deploy/hf_package.sh`.
* Live NLHE `round_start` stacks are post-blind; take hand-start stacks from the previous `round_result`.
* `~/poker-ai-lab-rl` on gb10-d is a copied tree (no git, CRLF risk): check `file x.sh` after syncing.
* `ext:` field bots are seeded only in the x2r line (30cfa1a); pair on/off runs there.
* Tests can pass while result-deciding parts are wrong: every experiment commits a fault-plant runner.
* bp100 runs take 1.4 to 2.0 times their smoke estimate (14.62): size them with a factor of 2.
