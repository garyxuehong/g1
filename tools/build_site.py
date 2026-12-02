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


def task_sections(path: Path) -> list[tuple[str, list[tuple[bool, str]]]]:
    """Per '## section': list of (done, task text) from checkbox lines."""
    sections: list[tuple[str, list[tuple[bool, str]]]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            sections.append((line[3:].strip(), []))
        elif sections and (m := re.match(r"- \[([ x])\] (.*)$", line)):
            sections[-1][1].append((m.group(1) == "x", m.group(2)))
    return sections


def requirements() -> dict[str, tuple[str, list[str]]]:
    """Requirement ID (e.g. CAM-02) -> (title, body lines) from docs/spec."""
    reqs: dict[str, tuple[str, list[str]]] = {}
    for p in sorted(SPEC.glob("0*.md")):
        cur = None
        for line in p.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^## ([A-Z]+-\d+) (.+)$", line)
            if m:
                cur = m.group(1)
                reqs[cur] = (m.group(2).strip(), [])
            elif line.startswith("## "):
                cur = None
            elif cur:
                reqs[cur][1].append(line)
    return reqs


def inline(text: str) -> str:
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(text))


def body_html(lines: list[str]) -> str:
    out: list[str] = []
    in_code = in_list = False
    for raw in lines:
        if raw.strip().startswith("```"):
            out.append("</pre>" if in_code else "<pre>")
            in_code = not in_code
            continue
        if in_code:
            out.append(html.escape(raw) + "\n")
            continue
        line = raw.strip()
        if not line:
            continue
        if line.startswith("- "):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{inline(line[2:])}</li>")
        else:
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append(f"<p>{inline(line)}</p>")
    if in_list:
        out.append("</ul>")
    if in_code:
        out.append("</pre>")
    return "".join(out)


def task_html(done: bool, text: str, reqs: dict[str, tuple[str, list[str]]]) -> str:
    ids = list(dict.fromkeys(re.findall(r"\b([A-Z]+-\d+)\b", text)))
    details = ""
    for rid in ids:
        if rid in reqs:
            title, lines = reqs[rid]
            details += f"<h4>{html.escape(rid)} {html.escape(title)}</h4>{body_html(lines)}"
    if not details:
        details = "<p>No linked spec requirement.</p>"
    mark = "✅" if done else "⬜"
    return (f"<details><summary>{mark} {inline(text)}</summary>"
            f'<div class="spec">{details}</div></details>')


def bar(done: int, total: int) -> str:
    pct = 0 if total == 0 else round(100 * done / total)
    state = "done" if total and done == total else "todo"
    return (f'<div class="bar {state}"><span style="width:{pct}%"></span></div>'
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

    reqs = requirements()
    prog_html = ""
    for tf in sorted((SPEC / "milestones").glob("M*-tasks.md")):
        secs = task_sections(tf)
        all_items = [item for _, items in secs for item in items]
        done = sum(1 for d, _ in all_items if d)
        total = len(all_items)
        body = ""
        for title, items in secs:
            sd = sum(1 for d, _ in items if d)
            body += f"<h4>{e(title)} ({sd}/{len(items)})</h4>"
            body += "".join(task_html(d, t, reqs) for d, t in items)
        name = tf.name.replace("-tasks.md", "")
        prog_html += (f'<details class="milestone"><summary><strong>{e(name)}: '
                      f"{done}/{total} tasks</strong> {bar(done, total)}</summary>"
                      f"{body}</details>")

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
.bar span {{ display: block; background: #2f6fd6; height: 10px; border-radius: 4px; }}
.bar.done span {{ background: #3f7a4f; }}
.btn {{ display: inline-block; padding: 12px 18px; margin: 6px 6px 6px 0; border-radius: 8px;
       background: #3f7a4f; color: #fff; text-decoration: none; font-weight: 600; }}
.btn.alt {{ background: #6b7a70; }}
small {{ color: #5b6a60; }}
details {{ border-bottom: 1px solid #eee; padding: 6px 0; }}
details.milestone {{ border: 1px solid #dde4de; border-radius: 8px; padding: 10px 12px; margin: 10px 0; }}
details.milestone > summary {{ font-size: 1.05em; }}
details.milestone .bar {{ display: inline-block; vertical-align: middle; width: 160px; }}
summary {{ cursor: pointer; }}
.spec {{ margin: 8px 0 4px 22px; font-size: 0.95em; }}
.spec h4 {{ margin: 12px 0 4px; }}
.spec p {{ margin: 4px 0; }}
pre {{ background: #f3f6f4; padding: 8px; overflow-x: auto; font-size: 0.85em; }}
code {{ background: #f3f6f4; padding: 0 3px; border-radius: 3px; }}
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
