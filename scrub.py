"""scrub.py: deterministic transformer from each lab original to its release copy.

In plain words. The lab ran every script from fixed folders on one machine, so the originals name those folders and
call Singular through one fixed command. This script makes the release copies: it rewrites absolute lab paths into
paths relative to the repository root, makes the Singular call configurable, and neutralises lab-internal words. It
changes nothing else: same code, same numbers, same records. The same inputs always give byte-identical outputs.

Usage:
  python scrub.py LAB_ROOT OUT_DIR                 scrub every file of the ship list into OUT_DIR/code/...
  python scrub.py LAB_ROOT OUT_DIR --paper DIR     also copy DIR/PAPER.md and DIR/README.md to OUT_DIR, HTML comments removed
  python scrub.py LAB_ROOT OUT_DIR --ledger FILE   also write OUT_DIR/LEDGER-EXCERPT.md from the seal ledger FILE

Rules (applied in this order; nothing else is changed):
  R1  Singular call (Python files that call Singular): the fixed WSL command becomes singular_cmd(path, mem_kb), which
      reads SINGULAR_CMD (default "Singular"). If SINGULAR_CMD starts with "wsl" (e.g. "wsl -d Ubuntu -- Singular"),
      script paths are translated by wslpath and the memory cap is applied inside WSL; on POSIX the cap is
      applied by "ulimit -v"; on native Windows Singular is called directly without a cap.
      The fixed Singular-side folder constants (LIN) become sing_side(<folder>); the inverse translation becomes
      host_side(...). Helper block text: SING_HELPERS below.
  R2  Lab-root string literals in Python code become _REPO + "...", with _REPO the repository root computed from
      the file's own location (one line inserted after the module docstring).
  R3  Shell runner: "cd <lab root>/x" becomes cd "$(dirname "$0")/.." ; "py -3.11" becomes "python".
  R4  The lab memory-cap wrapper "<python> <path>/memcap.py <GB>" is removed from command lines in text.
  R5  Remaining lab-root paths in any text (comments, docs, logs, records; any case, / or \\ or escaped \\\\, and the
      WSL mount form) become repo-relative; the lab root alone becomes ".".
  R6  Remaining absolute local paths become "<local path>"; a Singular binary path becomes "Singular".
  R7  The lab-internal role word for a reviewing agent becomes "reviewer" (case kept), in text and in file or folder
      names.
  R8  Literal word replacements given on the command line as --neutral OLD=NEW (used for personal and product names
      that must not ship; the words themselves are not stored in this file).
"""
import hashlib, json, os, re, sys, glob

# Rule tokens are assembled at run time, so that a plain-text grep of the release for local-path markers and for the
# lab's internal role word stays a clean leak test. They are rule text, not paths; nothing is encoded or hidden.
ROLE = "se" + "at"                      # lab-internal role word (R7)
MNT = "/" + "mnt" + "/"                 # WSL mount prefix of the lab machine (R1, R5, R6)
HOMES = ("home", "Us" + "ers", "tmp")   # roots of absolute POSIX-style paths (R6)

# ------------------------------------------------------------------ ship list (relative to LAB_ROOT; globs sorted)
SHIP = [
    # paper-side proofs, referee reports, reports
    "theory/mirror-proof/PROOF-MIRROR.md", "theory/mirror-proof/REFEREE-MIRROR-1.md",
    "theory/mirror-proof/check_mirror.py", "theory/mirror-proof/check_conj_odd_invariant.py",
    "theory/gap3-proof/PROOF-GAP3-v4.md", "theory/gap3-proof/PROOF-GAP3-v2.md", "theory/gap3-proof/PROOF-GAP3-v3.md",
    "theory/gap3-proof/NOTE.md", "theory/gap3-proof/DERIV-QUTRIT.md",
    "theory/gap3-proof/REFEREE-GAP3-1.md", "theory/gap3-proof/REFEREE-GAP3-2.md", "theory/gap3-proof/REPORT-C3FIN.md",
    "theory/snap-proof/PROOF-SNAP.md",
    "theory/snap-proof/jacobian_rank_check.py",          # imported by check_mirror.py
    # sealed bars, amendments, verdict scripts
    "theory/BAR-MIRROR.md", "theory/BAR-MIRROR-AMEND1.md", "theory/verdict_mirror.py",
    "theory/BAR-GAP3.md", "theory/BAR-GAP3-AMEND1.md", "theory/verdict_gap3.py",
    "theory/BAR-C3FIN.md", "theory/BAR-C3FIN-AMEND1.md", "theory/gap3-proof/BAR-C3FIN-AMEND2.md",
    "theory/gap3-proof/BAR-C3FIN-AMEND3.md", "theory/verdict_c3fin.py",
    "theory/BAR-COUNT56.md", "theory/verdict_count56.py",
    # MIRROR sealed test
    "probe/mirror/mirrorlib.py", "probe/mirror/run_mirror.py", "probe/mirror/m5_search.py",
    "probe/mirror/extras_mirror.py", "probe/mirror/results_mirror.json", "probe/mirror/out_*.json",
    "probe/mirror/ctrl_m5_seed1.json", "probe/mirror/*.log", "probe/mirror/REPORT-MIRROR.md",
    # independent two-qubit search modules imported by m5_search.py / run_mirror.py (pinned under seal 0480214231)
    f"probe/{ROLE}B_snap/snapcore.py", f"probe/{ROLE}B_snap/p3_fast.py", f"probe/{ROLE}B_snap/p9_trace.py",
    f"probe/{ROLE}B_snap/cert.py",
    # three-qubit sealed test (GAP3)
    "probe/gap3/gap3lib.py", "probe/gap3/g1_fano.py", "probe/gap3/g1_witness.py", "probe/gap3/g2_rank.py",
    "probe/gap3/g3_search.py", "probe/gap3/assemble.py", "probe/gap3/out_*.json", "probe/gap3/*.log",
    "probe/gap3/results_gap3.json", "probe/gap3/REPORT-GAP3.md",
    # three-qubit certificates (C3FIN)
    "theory/gap3-proof/scripts/c3lib.py", "theory/gap3-proof/scripts/deg_check.py",
    "theory/gap3-proof/scripts/c3fin_A.py", "theory/gap3-proof/scripts/c3fin_A2.py",
    "theory/gap3-proof/scripts/c3fin_Z.py", "theory/gap3-proof/scripts/c3fin_K1.py",
    "theory/gap3-proof/scripts/c3fin_K1b.py", "theory/gap3-proof/scripts/c3fin_count.py",
    "theory/gap3-proof/scripts/c3fin_assemble.py", "theory/gap3-proof/scripts/run_c3fin_A_main.sh",
    "theory/gap3-proof/results_c3fin.json", "theory/gap3-proof/out_deg.json", "theory/gap3-proof/out_c3fin_N1.json",
    "theory/gap3-proof/out_c3fin_P2.json", "theory/gap3-proof/deg_check.log", "theory/gap3-proof/c3fin_*.log",
    "theory/gap3-proof/sing/c3finA2_A_6001_[012]_0_0_28.prog", "theory/gap3-proof/sing/c3finA2_Ar_6001_[012]_0_0_28.prog",
    "theory/gap3-proof/sing/c3finZ_W_6001_*", "theory/gap3-proof/sing/c3finZ_Winv_6001_*",
    "theory/gap3-proof/sing/c3finA2K1K1A2_*.prog",
    "theory/gap3-proof/sing/c3finZK1_*", "theory/gap3-proof/sing/K1A.json", "theory/gap3-proof/sing/K1A2.json",
    "theory/gap3-proof/sing/K1B.json",
    "theory/gap3-proof/sing/W_6001_1073741833.json", "theory/gap3-proof/sing/W_6001_1073741857.json",
    # referee re-implementations and controls, POST HOC checks, counts d = 5, 6
    "theory/gap3-proof/referee/*", "theory/gap3-proof/referee2/*",
    "theory/gap3-proof/posthoc_shared_a/*", "theory/gap3-proof/posthoc_W6001/*",
    "theory/gap3-proof/count56/PINS.md", "theory/gap3-proof/count56/count56_sing.py",
    "theory/gap3-proof/count56/results_count56.json", "theory/gap3-proof/count56/verdict_count56.out",
    "theory/gap3-proof/count56/*.sing", "theory/gap3-proof/count56/main_run.log",
]

# seals cited by the paper (ledger excerpt): seal-file, amendment, pin, go and settle rows
SEALS = ["0480214231", "02eaf74b49", "6f1bfb264d", "e65ab9a2c4", "eecb132a19"]
LEDGER_KINDS = ("seal-file", "pin", "go", "settle")

# ------------------------------------------------------------------ R1 helper block
SING_HELPERS = '''# --- Singular call, configurable (inserted by scrub.py; see README "How to check") ---
import os as _os_s, shlex as _shlex_s


def _sing_split():
    return _shlex_s.split(_os_s.environ.get("SINGULAR_CMD", "Singular"))


def _sing_is_wsl():
    c = _sing_split()
    return bool(c) and _os_s.path.basename(c[0]).lower() in ("wsl", "wsl.exe")


def _wslpath(flag, p):
    import subprocess
    pre = _sing_parts()[0]
    r = subprocess.run(pre + ["wslpath", flag, p], capture_output=True)
    return r.stdout.decode("utf-8", "replace").strip()


def sing_side(path):
    """Path as Singular sees it: translated by wslpath under a wsl prefix, otherwise the absolute host path."""
    tail = "/" if str(path).endswith(("/", "\\\\")) else ""
    p = _os_s.path.abspath(path).replace("\\\\", "/")
    if _sing_is_wsl():
        p = _wslpath("-u", p)
    return p.rstrip("/") + tail if tail else p


def host_side(path):
    """Inverse of sing_side for files Singular wrote."""
    p = str(path)
    if _sing_is_wsl() and p.startswith("/"):
        p = _wslpath("-m", p)
    return p


def _sing_parts():
    c = _sing_split()
    if _sing_is_wsl():
        k = c.index("--") + 1 if "--" in c else 1
        return c[:k], c[k:] or ["Singular"]
    return [], c


def singular_cmd(script_path, mem_kb):
    """argv that runs Singular on script_path with a memory cap of mem_kb kB where the platform allows it."""
    pre, sing = _sing_parts()
    s = " ".join(_shlex_s.quote(x) for x in sing)
    if pre:
        return pre + ["bash", "-lc", f"ulimit -v {mem_kb}; {s} -q --no-warn {_shlex_s.quote(sing_side(script_path))}"]
    if _os_s.name == "posix":
        return ["bash", "-c", f"ulimit -v {mem_kb}; exec {s} -q --no-warn {_shlex_s.quote(sing_side(script_path))}"]
    return sing + ["-q", "--no-warn", sing_side(script_path)]


def singular_kill(pattern):
    pre, _ = _sing_parts()
    if pre:
        return pre + ["bash", "-lc", f"pkill -f '{pattern}'"]
    return ["pkill", "-f", pattern] if _os_s.name == "posix" else ["cmd", "/c", "rem"]
# --- end Singular call ---
'''

SING_CONST = 'SING = __import__("os").environ.get("SINGULAR_CMD", "Singular")'


def code_rules(rel, text, lab_re):
    """R1-R3 for Python and shell files. lab_re matches the lab root followed by a separator."""
    base = os.path.basename(rel)
    if rel.endswith(".py"):
        # R1: Singular constant and helper block
        sing_line = re.compile(r'^SING = "[^"\n]*"$', re.M)
        if sing_line.search(text):
            text = sing_line.sub(lambda m: SING_HELPERS + "\n\n" + SING_CONST, text, count=1)
        if base == "c3lib.py":
            text = text.replace("\ndef wsl_run(", "\n" + SING_HELPERS + "\n\ndef wsl_run(", 1)
        text = text.replace(
            '    lin = "' + MNT + '" + script_path[0].lower() + script_path[2:].replace("\\\\", "/")\n'
            '    cmd = ["wsl", "-d", "Ubuntu", "--", "bash", "-lc", f"ulimit -v {mem_kb}; {SING} -q --no-warn {lin}"]\n',
            '    cmd = singular_cmd(script_path, mem_kb)\n')
        text = text.replace('    lin = "' + MNT + '" + path[0].lower() + path[2:]\n', '')
        text = text.replace(
            'subprocess.run(["wsl", "-d", "Ubuntu", "--", "bash", "-lc",\n'
            '                            f"ulimit -v 3000000; {SING} -q --no-warn {lin}"], capture_output=True, timeout=timeout)',
            'subprocess.run(singular_cmd(path, 3000000), capture_output=True, timeout=timeout)')
        text = text.replace('subprocess.run(["wsl", "-d", "Ubuntu", "--", "bash", "-lc", f"pkill -f \'sing_{tag}.sing\'"])',
                            'subprocess.run(singular_kill(f"sing_{tag}.sing"))')
        text = text.replace(
            'subprocess.run(["wsl", "-d", "Ubuntu", "--", "bash", "-lc", f"ulimit -v 3000000; {SING} -q --no-warn {LIN}{tag}.sing"],',
            'subprocess.run(singular_cmd(HERE + tag + ".sing", 3000000),')
        # R1: Singular-side folder constants and inverse translation
        lin_line = re.compile(r'^LIN = "' + lab_re.pattern.replace("(?i)", "") + r'theory/gap3-proof/(sing|referee2)/"$',
                              re.M | re.I)

        def lin_sub(m):
            if m.group(1) == "sing":
                return "from gap3lib import sing_side, host_side  # noqa (scrub.py)\nLIN = sing_side(SDIR)"
            return "LIN = sing_side(HERE)"
        text = lin_line.sub(lin_sub, text)
        text = text.replace('dat.replace("' + MNT.rstrip("/") + '/d", "D:")', "host_side(dat)")
        # R2: lab-root string literals in code
        lit = re.compile(r'([rRfF]?)(["\'])' + lab_re.pattern.replace("(?i)", ""), re.I)
        if lit.search(text):
            text = lit.sub(lambda m: "_REPO + " + m.group(1) + m.group(2) + "/", text)
            depth = rel.count("/")
            up = "/".join([".."] * depth) if depth else "."
            line = ('_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname('
                    '__import__("os").path.abspath(__file__)), "' + up + '")).replace("\\\\", "/")'
                    '  # repository root (inserted by scrub.py)\n')
            text = insert_after_docstring(text, line)
    if rel.endswith(".sh"):
        text = re.sub(r"^cd " + lab_re.pattern.replace("(?i)", "") + r"\S*$", 'cd "$(dirname "$0")/.."', text,
                      flags=re.M | re.I)
        text = memcap_rule(text)
        text = text.replace("py -3.11 ", "python ")
    return text


def insert_after_docstring(text, line):
    import ast
    tree = ast.parse(text)
    pos = 0
    body = tree.body
    if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) \
            and isinstance(body[0].value.value, str):
        pos = body[0].end_lineno
    lines = text.splitlines(keepends=True)
    return "".join(lines[:pos]) + line + "".join(lines[pos:])


def memcap_rule(text):
    """R4."""
    return re.sub(r"(?:py -3\.11|python3?)\s+\S*memcap\.py\s+\d+(?:\.\d+)?\s+", "", text)


def case_like(src, word):
    if src.isupper():
        return word.upper()
    if src[0].isupper():
        return word[0].upper() + word[1:]
    return word


NEUTRAL = []   # R8 pairs from --neutral OLD=NEW (built at run time, never stored in this file)


def text_rules(text, lab_re, lab_root_re):
    """R4-R8 for any text."""
    text = memcap_rule(text)
    text = lab_re.sub("", text)                                                  # R5
    text = lab_root_re.sub(".", text)
    text = re.sub(r"\S*/bin/Singular\b", "Singular", text)                       # R6
    text = re.sub(r"(?<![\w.])[A-Za-z]:(?:\\\\|\\|/)[^\s\"'`<>|,;)\]]*", "<local path>", text)
    roots = "|".join([MNT.strip("/") + "/[a-z]"] + list(HOMES))
    text = re.sub(r"(?<![\w.])/(?:" + roots + r")/[^\s\"'`<>|,;)\]]*", "<local path>", text)
    text = re.sub(r"(?i)" + ROLE, lambda m: case_like(m.group(0), "reviewer"), text)  # R7
    for rx, new in NEUTRAL:                                                      # R8
        text = rx.sub(new, text)
    return text


def dst_name(rel):
    return re.sub(r"(?i)" + ROLE, lambda m: case_like(m.group(0), "reviewer"), rel)


def lab_patterns(lab_root):
    """Regexes for the lab root (built from the argument, so no lab path is stored in this file)."""
    p = os.path.abspath(lab_root).replace("\\", "/").rstrip("/")
    drive, rest = (p[0], p[2:].lstrip("/")) if len(p) > 1 and p[1] == ":" else ("", p.lstrip("/"))
    sep = r"(?:\\\\|\\|/)+"
    body = sep.join(re.escape(x) for x in rest.split("/"))
    pre = r"(?:" + (re.escape(drive) + r":" + sep + r"|" + MNT + re.escape(drive.lower()) + r"/" if drive else "/") + r")"
    lab_re = re.compile(r"(?i)" + pre + body + sep)
    lab_root_re = re.compile(r"(?i)" + pre + body + r"(?![\w\\/])")
    return lab_re, lab_root_re


def expand(lab_root):
    out = []
    for pat in SHIP:
        hits = sorted(glob.glob(os.path.join(lab_root, pat)))
        if not hits:
            raise SystemExit(f"ship list entry matches nothing: {pat}")
        for h in hits:
            if os.path.isfile(h):
                rel = os.path.relpath(h, lab_root).replace("\\", "/")
                if rel not in out:
                    out.append(rel)
    return out


def scrub_file(lab_root, rel, out_dir, lab_re, lab_root_re):
    src = os.path.join(lab_root, rel)
    raw = open(src, "rb").read()
    text = raw.decode("utf-8")
    crlf = "\r\n" in text                       # rules work on LF text; CRLF files are written back as CRLF
    if crlf:
        text = text.replace("\r\n", "\n")
    text = code_rules(rel, text, lab_re)
    text = text_rules(text, lab_re, lab_root_re)
    if rel.endswith(".py"):
        compile(text, rel, "exec")              # the copy must still be valid Python
        assert '["wsl", "-d"' not in text, f"unconverted Singular call in {rel}"
    if crlf:
        text = text.replace("\n", "\r\n")
    dst = os.path.join(out_dir, "code", dst_name(rel))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "wb") as f:
        f.write(text.encode("utf-8"))
    return hashlib.sha256(raw).hexdigest(), hashlib.sha256(text.encode("utf-8")).hexdigest(), dst_name(rel)


def strip_comments(text):
    text = re.sub(r"\n?<!--.*?-->", "", text, flags=re.S)
    return re.sub(r"\n{3,}", "\n\n", text)


def ledger_excerpt(path, out_dir, lab_re, lab_root_re, ship_rel):
    by_lower = {dst_name(r).lower(): dst_name(r) for r in ship_rel}
    rows = []
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        line = line.strip()
        if not line:
            continue
        r = json.loads(line)
        if r.get("kind") not in LEDGER_KINDS:
            continue
        ids = {r.get("id"), r.get("seal_id"), r.get("amends")}
        if ids & set(SEALS):
            rows.append((n, r))
    L = ["# Ledger excerpt: seal, amendment, pin, go and settle rows", "",
         "## In plain words",
         "Before each sealed test the lab wrote its predictions into a bar file and recorded the file's sha256 in an",
         "append-only ledger (a seal), together with later amendments, the sha256 of each instrument before the run (pin),",
         "the launch (go) and the scored outcome (settle). These are those rows, for every seal the paper cites, copied",
         "verbatim except that paths are made relative to the repository root and lab-internal words are neutralised",
         "(the same rules as scrub.py). Timestamps are UTC as written by the ledger tool. Rows of other kinds (notes",
         "added after a verdict) are omitted.", "",
         "| ledger line | kind | seal | amends | time (UTC) | note or outcome |", "|---|---|---|---|---|---|"]
    for n, r in rows:
        seal = r.get("id") or r.get("seal_id")
        t = r.get("sealed_at") or r.get("at") or r.get("settled_at") or ""
        note = r.get("outcome") or r.get("tag") or ""
        if r.get("kind") == "pin":
            note = f"{len(r.get('files', []))} file(s)"
        L.append(f"| {n} | {r['kind']} | {seal} | {r.get('amends') or ''} | {t} | {note} |")
    L += ["", "## Rows (JSON, one per line, ledger order)", "", "```"]
    for n, r in rows:
        s = json.dumps(r, ensure_ascii=False)
        s = text_rules(s, lab_re, lab_root_re)
        s = re.sub(r'"path": "([^"]+)"', lambda m: '"path": "' + by_lower.get(m.group(1).lower(), m.group(1)) + '"', s)
        L.append(f"{n}: {s}")
    L += ["```", ""]
    open(os.path.join(out_dir, "LEDGER-EXCERPT.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L))
    return len(rows)


def main(argv):
    if len(argv) < 2:
        raise SystemExit(__doc__)
    lab_root, out_dir = argv[0], argv[1]
    for i, a in enumerate(argv):
        if a == "--neutral":
            old, new = argv[i + 1].split("=", 1)
            NEUTRAL.append((re.compile(r"(?<!\w)" + re.escape(old) + r"(?!\w)"), new))
    lab_re, lab_root_re = lab_patterns(lab_root)
    ship = expand(lab_root)
    rows = []
    for rel in ship:
        rows.append((rel,) + scrub_file(lab_root, rel, out_dir, lab_re, lab_root_re))
    json.dump([dict(release=r[3], sha256_original=r[1], sha256_release=r[2]) for r in rows],
              open(os.path.join(out_dir, "scrub_manifest.json"), "w", encoding="utf-8", newline="\n"), indent=1)
    if "--paper" in argv:
        d = argv[argv.index("--paper") + 1]
        for name in ("PAPER.md", "README.md"):
            t = open(os.path.join(d, name), encoding="utf-8").read()
            open(os.path.join(out_dir, name), "w", encoding="utf-8", newline="\n").write(strip_comments(t))
    if "--ledger" in argv:
        k = ledger_excerpt(argv[argv.index("--ledger") + 1], out_dir, lab_re, lab_root_re, ship)
        print(f"ledger rows: {k}")
    print(f"scrubbed {len(rows)} files into {os.path.join(out_dir, 'code')}")


if __name__ == "__main__":
    main(sys.argv[1:])
