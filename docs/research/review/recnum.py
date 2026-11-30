"""Record numbers for a GP1 stage entry, generated from the stage's own files, and a check of an entry against them.

  recnum.py print <stage dir>                 every number the entry may quote, formatted as the entry quotes it
  recnum.py check <stage dir> <entry.md>      numbers in the entry that the print output does not contain

The stage dir is a local copy of ~/gp1-run/stage<X> (result.json, runs.jsonl, progress). Numbers are formatted with one
decimal for points, signed, and intervals as [lo, hi]; shares with two decimals; seconds as given. The check is a
screen: a number it lists is either a typing error or a number from another source (a date, a hash, a spec literal),
to be confirmed by hand.
"""
import json
import os
import re
import sys


def pt(x):
    s = f"{x:+.1f}"
    return "0.0" if s in ("+0.0", "-0.0") else s


def iv(p):
    return f"{pt(p['gain'])} [{pt(p['lo'])}, {pt(p['hi'])}]"


def gen(d):
    res = json.load(open(os.path.join(d, "result.json")))
    out = [f"stage {res['stage']} seed {res['seed']} status {res['status']} verdict {res['verdict']} chosen {res.get('chosen')}"]
    if res.get("reason"):
        out.append(f"reason {res['reason']}")
    for k, v in (res.get("lines") or {}).items():
        out.append(f"line {k}: {v}")
    for k, p in (res.get("pools") or {}).items():
        out.append(f"pool {k}: {iv(p)} n {p['n']} cells {p.get('cells')}")
    for c, pairs in (res.get("cells") or {}).items():
        for k, p in pairs.items():
            out.append(f"cell {c} {k}: {iv(p)} n {p['n']}")
    for c, rep in (res.get("reported") or {}).items():
        for k, v in rep.get("hands_per_win", {}).items():
            out.append(f"hpw {c} {k}: {v}")
        for k, v in rep.get("allin_share", {}).items():
            if v.get("share") is not None:
                out.append(f"allin {c} {k}: {v['share']:.2f} ({v['allin']}/{v['overrides']})")
        for k, v in rep.get("numpy_secs_per_decision", {}).items():
            out.append(f"secs {c} {k}: {v}")
        for arm, tab in rep.get("fold_calibration", {}).items():
            for b, t in tab.items():
                out.append(f"calib {c} {arm} sb3={b}: spots {t['spots']} actual {t['actual']} pred {t['pred']} err {pt(t['err'])}")
        for arm, t in rep.get("fold_calibration_over3", {}).items():
            out.append(f"calib>3 {c} {arm}: spots {t['spots']} err {pt(t['err'])}")
        for arm, kinds in rep.get("overrides", {}).items():
            out.append(f"overrides {c} {arm}: {sum(kinds.values())}")
    rp = os.path.join(d, "runs.jsonl")
    if os.path.exists(rp):
        for line in open(rp):
            r = json.loads(line)
            out.append(f"run {r['run']}: {r['matches']}/{r['expected']} seed {r['seed']} secs_mean {r['secs_mean']} "
                       f"wall_h {r['wall'] / 3600:.2f} overrides {r['overrides']}")
    pp = os.path.join(d, "progress")
    if os.path.exists(pp):
        out += ["progress " + l.rstrip() for l in open(pp)]
    return "\n".join(out)


NUM = re.compile(r"(?<![\w.])[+-]?\d+(?:,\d{3})*(?:\.\d+)?")


def check(d, entry):
    text = gen(d)
    have = set(m.group().replace(",", "") for m in NUM.finditer(text))
    have |= set(h.lstrip("+") for h in list(have))
    miss = []
    for i, line in enumerate(open(entry), 1):
        for m in NUM.finditer(line):
            n = m.group().replace(",", "")
            if n.lstrip("+") not in have and n not in have:
                miss.append(f"{i}: {m.group()}  | {line.strip()[:110]}")
    print("\n".join(miss) if miss else "every number in the entry appears in the stage files")
    return 0


if __name__ == "__main__":
    if sys.argv[1] == "print":
        print(gen(sys.argv[2]))
    else:
        sys.exit(check(sys.argv[2], sys.argv[3]))
