#!/usr/bin/env python3
"""Session handoff helper for the Camadas repo. Works with any AI tool or by hand.

    python3 scripts/handoff.py start         # print the context bundle for a new session
    python3 scripts/handoff.py checkpoint --author balthazar --tool "Claude Opus 5.5" --slug topic [--title "..."]
    python3 scripts/handoff.py check         # validate handoff files, skills mirrors, CSV contract, secrets
    python3 scripts/handoff.py sync-skills   # mirror .agents/skills -> .claude/skills and .github/skills

Standard library only (Python 3.8+). See AGENTS.md.
"""
import argparse
import datetime as dt
import filecmp
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HANDOFF = ROOT / "handoff"
CHECKPOINTS = HANDOFF / "checkpoints"
STATUS = HANDOFF / "STATUS.md"
DECISIONS = ROOT / "docs" / "DECISIONS.md"
SKILLS = ROOT / ".agents" / "skills"
MIRRORS = [ROOT / ".claude" / "skills", ROOT / ".github" / "skills"]
TEMPLATE = CHECKPOINTS / "TEMPLATE.md"
NOT_CHECKPOINTS = {"TEMPLATE.md", "README.md"}
REQUIRED_SECTIONS = ["Goal", "Done", "Decisions", "State after this session", "Next steps",
                     "Open questions", "How to verify", "Notes for the next agent"]
CHECKPOINT_NAME = re.compile(r"^\d{4}-\d{2}-\d{2}-\d{4}_[a-z0-9-]+_[a-z0-9-]+_[a-z0-9-]+\.md$")
CSV_V1 = ["t", "tester", "mode", "lang", "type", "key", "title", "layer", "src", "views", "lat", "lon"]
SECRET_PATTERNS = [re.compile(p) for p in (
    r"sk-[A-Za-z0-9_-]{20,}", r"AKIA[0-9A-Z]{16}", r"ghp_[A-Za-z0-9]{30,}", r"github_pat_[A-Za-z0-9_]{30,}",
    r"AIza[0-9A-Za-z_-]{35}", r"xox[baprs]-[A-Za-z0-9-]{10,}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----")]


def git(*args, check=False):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} failed: {r.stderr.strip()}")
    return r.stdout.strip() if r.returncode == 0 else ""


def base_ref():
    for ref in ("origin/main", "main"):
        if git("rev-parse", "--verify", "--quiet", ref):
            mb = git("merge-base", "HEAD", ref)
            if mb:
                return mb
    return ""


def checkpoint_files():
    if not CHECKPOINTS.exists():
        return []
    return sorted(p for p in CHECKPOINTS.glob("*.md") if p.name not in NOT_CHECKPOINTS)


def slugify(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s or "x"


# ---------------------------------------------------------------- start
def cmd_start(args):
    out = []
    branch = git("rev-parse", "--abbrev-ref", "HEAD") or "(unknown)"
    out.append(f"# Camadas — session start ({dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC)\n")
    out.append(f"Branch: {branch}")
    st = git("status", "-sb")
    if st:
        out.append("git status:\n" + "\n".join("  " + l for l in st.splitlines()[:15]))
    if branch == "main":
        out.append("\n!! You are on main. Create a branch before editing: git checkout -b <author>/<topic>")
    out.append("\nTip: run `git fetch` first so ahead/behind is accurate.\n")

    out.append("=" * 70 + "\n## handoff/STATUS.md\n")
    out.append(STATUS.read_text(encoding="utf-8") if STATUS.exists() else "(missing!)")

    cps = checkpoint_files()
    out.append("=" * 70 + f"\n## Latest checkpoints ({len(cps)} total)\n")
    for p in cps[-args.n:]:
        out.append(f"---- {p.relative_to(ROOT)} ----\n")
        out.append(p.read_text(encoding="utf-8"))

    if DECISIONS.exists():
        heads = [l for l in DECISIONS.read_text(encoding="utf-8").splitlines() if l.startswith("### D")]
        out.append("=" * 70 + f"\n## Decisions (last {min(10, len(heads))} of {len(heads)}; read the full entry if relevant)\n")
        out.extend(heads[-10:])

    out.append("\n" + "=" * 70)
    out.append("Rules: AGENTS.md. Next: summarise this to your human in their language, "
               "state your plan, ask about anything ambiguous, then work on a branch.")
    print("\n".join(out))


# ---------------------------------------------------------------- checkpoint
def cmd_checkpoint(args):
    now = dt.datetime.now(dt.timezone.utc)
    author, tool, slug = slugify(args.author), slugify(args.tool.split()[0]), slugify(args.slug)
    name = f"{now:%Y-%m-%d-%H%M}_{author}_{tool}_{slug}.md"
    path = CHECKPOINTS / name
    if path.exists():
        raise SystemExit(f"{path} already exists")
    base = base_ref()
    head = git("rev-parse", "--short", "HEAD")
    rng = f"{base}..HEAD" if base else "HEAD~5..HEAD"
    commits = git("log", "--reverse", "--format=- `%h` %s", rng) or "- (none yet)"
    files = git("diff", "--name-status", rng)
    dirty = git("status", "--porcelain")
    file_lines = [f"- {l}" for l in files.splitlines()] if files else []
    if dirty:
        file_lines += [f"- (uncommitted) {l.strip()}" for l in dirty.splitlines()]
    text = TEMPLATE.read_text(encoding="utf-8").format(
        date_utc=now.strftime("%Y-%m-%d %H:%M"), author=args.author, tool=args.tool,
        branch=git("rev-parse", "--abbrev-ref", "HEAD"), base=(base[:7] if base else "?"), head=head or "?",
        title=args.title or args.slug.replace("-", " ").capitalize(),
        commits=commits, files="\n".join(file_lines) or "- (none)")
    path.write_text(text, encoding="utf-8")
    print(path.relative_to(ROOT))
    print("Now fill every '<!-- fill' section, update handoff/STATUS.md, then run: python3 scripts/handoff.py check")


# ---------------------------------------------------------------- check
def check_status(errors):
    if not STATUS.exists():
        errors.append("handoff/STATUS.md is missing")
        return
    if not re.search(r"^Last updated: \d{4}-\d{2}-\d{2}", STATUS.read_text(encoding="utf-8"), re.M):
        errors.append("handoff/STATUS.md needs a 'Last updated: YYYY-MM-DD …' line")


def check_checkpoints(errors):
    if not TEMPLATE.exists():
        errors.append("handoff/checkpoints/TEMPLATE.md is missing")
    for p in checkpoint_files():
        rel = p.relative_to(ROOT)
        if not CHECKPOINT_NAME.match(p.name):
            errors.append(f"{rel}: name must be YYYY-MM-DD-HHMM_<author>_<tool>_<slug>.md (lowercase)")
        t = p.read_text(encoding="utf-8")
        for s in REQUIRED_SECTIONS:
            if not re.search(rf"^## {re.escape(s)}\s*$", t, re.M):
                errors.append(f"{rel}: missing section '## {s}'")
        if "<!-- fill" in t:
            errors.append(f"{rel}: still has '<!-- fill' placeholders")


def check_branch_has_checkpoint(errors, warnings):
    branch = git("rev-parse", "--abbrev-ref", "HEAD")
    base = base_ref()
    if not branch or branch in ("main", "HEAD") or not base:
        return
    if not git("rev-list", f"{base}..HEAD"):
        return
    changed = set(git("diff", "--name-only", f"{base}..HEAD").splitlines())
    changed |= {l[3:] for l in git("status", "--porcelain").splitlines()}
    touched = [c for c in changed if c.startswith("handoff/checkpoints/")
               and Path(c).name not in NOT_CHECKPOINTS]
    if not touched:
        errors.append(f"branch '{branch}' has commits but no new checkpoint in handoff/checkpoints/")
    if "handoff/STATUS.md" not in changed:
        warnings.append("handoff/STATUS.md was not updated on this branch")


def check_skills(errors):
    if not SKILLS.exists():
        errors.append(".agents/skills is missing")
        return
    names = sorted(d.name for d in SKILLS.iterdir() if d.is_dir())
    for n in names:
        sk = SKILLS / n / "SKILL.md"
        if not sk.exists():
            errors.append(f".agents/skills/{n}: missing SKILL.md")
            continue
        head = sk.read_text(encoding="utf-8").split("---")
        fm = head[1] if len(head) > 2 else ""
        if not re.search(rf"^name:\s*{re.escape(n)}\s*$", fm, re.M):
            errors.append(f".agents/skills/{n}/SKILL.md: frontmatter 'name' must be '{n}'")
        if not re.search(r"^description:\s*\S", fm, re.M):
            errors.append(f".agents/skills/{n}/SKILL.md: frontmatter needs a 'description'")
    for m in MIRRORS:
        rel = m.relative_to(ROOT)
        for n in names:
            a, b = SKILLS / n, m / n
            if not b.exists():
                errors.append(f"{rel}/{n} missing — run: python3 scripts/handoff.py sync-skills")
                continue
            cmp = filecmp.dircmp(a, b)
            if cmp.left_only or cmp.right_only or cmp.diff_files:
                errors.append(f"{rel}/{n} differs from .agents/skills/{n} — run sync-skills")
        if m.exists():
            for extra in sorted(d.name for d in m.iterdir() if d.is_dir() and d.name not in names):
                errors.append(f"{rel}/{extra} has no canonical copy in .agents/skills — run sync-skills")


def object_keys(body):
    """Keys of a JS object literal body, in order (handles `k:v`, shorthand `k`, and `...spread`)."""
    parts, depth, cur, quote = [], 0, "", ""
    for ch in body:
        if quote:
            cur += ch
            if ch == quote:
                quote = ""
            continue
        if ch in "\"'`":
            quote = ch
        elif ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        elif ch == "," and depth == 0:
            parts.append(cur)
            cur = ""
            continue
        cur += ch
    parts.append(cur)
    keys = []
    for p in (x.strip() for x in parts):
        mk = re.match(r"([A-Za-z_][A-Za-z0-9_]*)\s*(:|$)", p)
        if mk:
            keys.append(mk.group(1))
    return keys


def check_city_memory(errors):
    """memoria/places: every hooks file valid (scripts/memory.py check), so a batch PR cannot break the app."""
    if not (ROOT / "scripts" / "memory.py").exists() or not (ROOT / "memoria" / "places").exists():
        return
    import subprocess
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "memory.py"), "check"], capture_output=True, text=True)
    if r.returncode:
        errors.append("city memory: " + "; ".join(l.strip("- ").strip() for l in r.stdout.splitlines() if l.startswith("  -"))[:600])


def check_csv_contract(errors):
    html = ROOT / "index.html"
    if not html.exists():
        return
    m = re.search(r"const e=\{(.*?)\};", html.read_text(encoding="utf-8"), re.S)
    if not m:
        errors.append("index.html: could not find the logEvent() record (const e={...}) to verify the CSV contract")
        return
    keys = object_keys(m.group(1))
    if keys[:len(CSV_V1)] != CSV_V1:
        errors.append(f"index.html: CSV v1 columns changed. Expected prefix {CSV_V1}, found {keys[:len(CSV_V1)]}. "
                      "See docs/EVENT-LOG.md")


def check_decisions(errors):
    if not DECISIONS.exists():
        errors.append("docs/DECISIONS.md is missing")
        return
    ids = [int(x) for x in re.findall(r"^### D(\d+)\.", DECISIONS.read_text(encoding="utf-8"), re.M)]
    if ids != sorted(ids) or len(ids) != len(set(ids)):
        errors.append(f"docs/DECISIONS.md: ids must be unique and increasing (found {ids})")


def check_secrets(errors):
    for f in git("ls-files").splitlines() + [l[3:] for l in git("status", "--porcelain").splitlines()
                                              if l.startswith("??")]:
        p = ROOT / f
        if not p.is_file() or p.suffix in (".png", ".jpg", ".pdf") or p.stat().st_size > 2_000_000:
            continue
        try:
            t = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for pat in SECRET_PATTERNS:
            if pat.search(t):
                errors.append(f"{f}: looks like it contains a secret ({pat.pattern[:20]}…)")


def cmd_check(args):
    errors, warnings = [], []
    check_status(errors)
    check_checkpoints(errors)
    check_branch_has_checkpoint(errors, warnings)
    check_skills(errors)
    check_csv_contract(errors)
    check_city_memory(errors)
    check_decisions(errors)
    check_secrets(errors)
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"FAIL  {e}")
    if errors:
        print(f"\n{len(errors)} problem(s). See AGENTS.md.")
        sys.exit(1)
    print("OK — handoff files, skills mirrors, CSV contract, decisions and secrets look fine.")


# ---------------------------------------------------------------- sync-skills
def cmd_sync(args):
    names = sorted(d.name for d in SKILLS.iterdir() if d.is_dir())
    for m in MIRRORS:
        m.mkdir(parents=True, exist_ok=True)
        for d in m.iterdir():
            if d.is_dir() and d.name not in names:
                shutil.rmtree(d)
        for n in names:
            if (m / n).exists():
                shutil.rmtree(m / n)
            shutil.copytree(SKILLS / n, m / n)
        print(f"synced {len(names)} skill(s) -> {m.relative_to(ROOT)}")


def main():
    ap = argparse.ArgumentParser(description="Camadas session handoff helper (see AGENTS.md)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("start", help="print the context bundle for a new session")
    s.add_argument("-n", type=int, default=2, help="how many latest checkpoints to print (default 2)")
    s.set_defaults(func=cmd_start)
    c = sub.add_parser("checkpoint", help="create a new checkpoint file from the template")
    c.add_argument("--author", required=True)
    c.add_argument("--tool", required=True, help='e.g. "Claude Opus 5.5", "Codex", "Cursor + GPT-5"')
    c.add_argument("--slug", required=True, help="short topic, e.g. missed-stories")
    c.add_argument("--title")
    c.set_defaults(func=cmd_checkpoint)
    sub.add_parser("check", help="validate before a PR").set_defaults(func=cmd_check)
    sub.add_parser("sync-skills", help="mirror .agents/skills to tool-specific folders").set_defaults(func=cmd_sync)
    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
