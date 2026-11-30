# Stage record review (Wayne, 2026-11-30)

Every stage record (experiments entry, roadmap "Where we are", restore.md, HANDOFF) goes through three steps before
the next stage starts.

1. **Self-check (main session):**
   * `python recnum.py print <stage dir>` prints every quotable number from the stage's `result.json`,
     `runs.jsonl` and `progress`.
   * `python recnum.py check <stage dir> <entry.md>` lists each number in the entry that the stage files lack. Each
     one is confirmed by hand or comes from another source (a hash, a date, a spec literal).
   * Every command written into restore.md or the entry is run verbatim, from a fresh clone, in the directory the
     text names.
   * The spec's "Reported" and "Lines" lists for the stage are ticked against the entry.
   * Every universal or causal word ("throughout", "every", "fixed", "still", "because") points to a log line or a
     number, or is narrowed.
2. **Two fresh agents, in parallel:**
   * The evidence `verifier` replays the read byte for byte, recomputes the lines from the rows with its own script,
     checks every number in the entry, and reads the archive back. It returns CONFIRMED or REFUTED.
   * The omissions reader is a general-purpose agent on a cheaper model, reporting P1 and P2 only. Its brief is
     `omissions_brief.md` with the paths filled in. It returns COMPLETE or GAP.
3. **Fixes:**
   * Facts block; style is advice.
   * A REFUTED claim is narrowed or cut, never propped up with more evidence.
   * Check each finding first-hand. Collect every fix, apply them in one pass, then run one narrow evidence pass on
     the diff if any fix added a number.
