"""Build the GitHub Pages site: home page + game.

Inputs: docs/spec (milestones, tasks, vision), git history, exported game in --site/game.
Output: --site/index.html, plus --site/game-<sha7>/ (a copy with a unique path, no cache hits).
Stdlib only.
"""
import argparse
import datetime
import html
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "docs" / "spec"


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True,
                          text=True, check=True).stdout.strip()


def vision_summary() -> str:
    text = (SPEC / "00-vision.md").read_text(encoding="utf-8")
    m = re.search(r"## Summary\n\n(.+?)\n\n", text, re.S)
    return m.group(1).strip() if m else ""


def spec_list() -> list[tuple[str, str]]:
    out = []
    for p in sorted(SPEC.glob("0*.md")):
        title = p.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        out.append((p.name, title))
    return out


def milestone_rows() -> list[tuple[str, str, str, str]]:
    text = (SPEC / "milestones" / "README.md").read_text(encoding="utf-8")
    return [m.groups() for m in re.finditer(
        r"^\| \[(M\d+)\]\(([^)]+)\) \| (.+?) \| (.+?) \|$", text, re.M)]


def task_progress(path: Path) -> list[tuple[str, int, int]]:
    """Per '## section' done/total from checkbox lines."""
    sections: list[list] = []
    cur = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            cur = [line[3:].strip(), 0, 0]
            sections.append(cur)
        elif cur and re.match(r"- \[[ x]\] ", line):
            cur[2] += 1
            if line.startswith("- [x]"):
                cur[1] += 1
    return [tuple(s) for s in sections]


def bar(done: int, total: int) -> str:
    pct = 0 if total == 0 else round(100 * done / total)
    return (f'<div class="bar"><span style="width:{pct}%"></span></div>'
            f'<small>{done}/{total} ({pct}%)</small>')


def repo_stats() -> dict:
    log = git("log", "-1", "--format=%h%x1f%ad%x1f%s", "--date=short").split("\x1f")
    return {
        "commits": git("rev-list", "--count", "HEAD"),
        "sha": log[0], "date": log[1], "subject": log[2],
    }


def render(sha7: str, game_dir_name: str) -> str:
    e = html.escape
    stats = repo_stats()
    built = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    ms_html = "".join(
        f'<tr><td><a href="https://github.com/garyxuehong/g1/blob/main/docs/spec/milestones/{e(f)}">'
        f'{e(i)}</a></td><td>{e(n)}</td><td>{e(s)}</td></tr>'
        for i, f, n, s in milestone_rows())

    prog_html = ""
    for tf in sorted((SPEC / "milestones").glob("M*-tasks.md")):
        secs = task_progress(tf)
        done = sum(d for _, d, _ in secs)
        total = sum(t for _, _, t in secs)
        rows = "".join(f"<tr><td>{e(t)}</td><td>{bar(d, n)}</td></tr>" for t, d, n in secs)
        prog_html += (f"<h3>{e(tf.name.replace('-tasks.md', ''))}: "
                      f"{done}/{total} tasks</h3>{bar(done, total)}"
                      f"<table>{rows}</table>")

    specs_html = "".join(
        f'<li><a href="https://github.com/garyxuehong/g1/blob/main/docs/spec/{e(f)}">{e(t)}</a></li>'
        for f, t in spec_list())

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>g1</title>
<style>
body {{ font-family: system-ui, sans-serif; max-width: 760px; margin: 0 auto; padding: 16px;
       line-height: 1.5; color: #1d2421; }}
h1 {{ margin-bottom: 4px; }}
h2 {{ margin-top: 28px; border-bottom: 1px solid #ddd; padding-bottom: 4px; }}
table {{ border-collapse: collapse; width: 100%; }}
td, th {{ border-bottom: 1px solid #eee; padding: 6px 4px; text-align: left; vertical-align: top; }}
.bar {{ background: #e5ebe6; border-radius: 4px; height: 10px; width: 100%; min-width: 120px; }}
.bar span {{ display: block; background: #3f7a4f; height: 10px; border-radius: 4px; }}
.btn {{ display: inline-block; padding: 12px 18px; margin: 6px 6px 6px 0; border-radius: 8px;
       background: #3f7a4f; color: #fff; text-decoration: none; font-weight: 600; }}
.btn.alt {{ background: #6b7a70; }}
small {{ color: #5b6a60; }}
</style>
</head>
<body>
<h1>g1</h1>
<p>{e(vision_summary())}</p>

<h2>Play</h2>
<a class="btn" href="{e(game_dir_name)}/">Play (cached)</a>
<a class="btn alt" href="game-{e(sha7)}/">Play (latest build, no cache)</a>
<p><small>Cached uses the browser's stored copy if it has one. Latest build loads from a new path, so it always fetches the current files.</small></p>

<h2>Milestones</h2>
<table><tr><th>ID</th><th>Name</th><th>Status</th></tr>{ms_html}</table>

<h2>Progress</h2>
{prog_html}

<h2>Repo</h2>
<p>Commits: {e(stats['commits'])} · Latest: <code>{e(stats['sha'])}</code> {e(stats['date'])} — {e(stats['subject'])}</p>
<p>Site built: {e(built)} from <code>{e(sha7)}</code></p>
<p><a href="https://github.com/garyxuehong/g1">Repo</a></p>

<h2>Specs</h2>
<ul>{specs_html}</ul>
</body>
</html>
"""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", required=True, help="site output dir containing game/")
    ap.add_argument("--sha", default=None, help="commit sha; defaults to HEAD")
    args = ap.parse_args()

    site = Path(args.site)
    sha7 = (args.sha or git("rev-parse", "HEAD"))[:7]
    game = site / "game"
    if not (game / "index.html").exists():
        raise SystemExit(f"missing {game}/index.html")

    fresh = site / f"game-{sha7}"
    if fresh.exists():
        shutil.rmtree(fresh)
    shutil.copytree(game, fresh)

    (site / "index.html").write_text(render(sha7, "game"), encoding="utf-8")
    print(f"wrote {site}/index.html, game/ and game-{sha7}/")


if __name__ == "__main__":
    main()
