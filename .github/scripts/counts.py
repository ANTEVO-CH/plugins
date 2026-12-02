#!/usr/bin/env python3
"""Every count in this repository, worked out from the repository itself.

How many plugins, how many skills, how many builds and how many engines used
to be typed by hand in a dozen places (the README, the plugin READMEs, the
manifests, the badge, the alt texts and four pictures), and they drifted: the
pictures still said "eight plugins, 51 skills" when there were nine and 64.

The numbers come from the files, never from a person:
  plugins      .claude-plugin/marketplace.json
  skills       plugins/<plugin>/skills/*/SKILL.md
  builds       the skills of antevo-build
  engines      assets/src/pictures.json, checked against every connector in
               plugins/*/.mcp.json (a connector with no engine fails the check)

  python3 .github/scripts/counts.py            check: exit 1 if any count, any
                                               alt text or any picture is stale
  python3 .github/scripts/counts.py --write    fix the text, then redraw the
                                               pictures that changed

The check needs nothing beyond Python. --write also needs Google Chrome (or
CHROME=/path/to/chrome) and Pillow to draw the pictures. Each picture is drawn
from an HTML page built here; assets/src/pictures.lock records the hash of the
page each PNG was drawn from, so the check knows a picture is stale without
drawing it. The words the files cannot supply (labels, taglines, the engines'
descriptions) live in assets/src/pictures.json.
"""
from __future__ import annotations

import glob
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(ROOT, "assets", "src")
LOCK = os.path.join(SRC, "pictures.lock")


def path(*p):
    return os.path.join(ROOT, *p)


def read(rel):
    with open(path(rel), encoding="utf-8") as f:
        return f.read()


def write(rel, text):
    with open(path(rel), "w", encoding="utf-8") as f:
        f.write(text)


# ─── numbers in words ───────────────────────────────────────────────

_ONES = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
         "fifteen sixteen seventeen eighteen nineteen").split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def w(n: int) -> str:
    """12 → "twelve", 22 → "twenty-two" (the house style spells out numbers under 100)."""
    if n < 20:
        return _ONES[n]
    if n < 100:
        t, o = divmod(n, 10)
        return _TENS[t] + ("-" + _ONES[o] if o else "")
    return str(n)


def W(n: int) -> str:
    s = w(n)
    return s[:1].upper() + s[1:]


def join(names):
    names = list(names)
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


# ─── the facts ──────────────────────────────────────────────────────

def facts() -> dict:
    market = json.loads(read(".claude-plugin/marketplace.json"))
    pics = json.loads(read("assets/src/pictures.json"))
    problems = []

    names = [p["name"] for p in market["plugins"]]
    skills = {n: sorted(os.path.basename(os.path.dirname(s))
                        for s in glob.glob(path("plugins", n, "skills", "*", "SKILL.md")))
              for n in names}

    # Plugins in the order the README's skills table lists them; the rest after.
    readme = read("README.md")
    order = re.findall(r"^\| \*\*(antevo-[a-z0-9-]+)\*\* \|", readme, re.M)
    plugins = [n for n in order if n in skills] + [n for n in names if n not in order]
    for n in names:
        if n not in order:
            problems.append(f"README.md: the skills table has no row for {n}")

    # Engines: every connector in every plugin must belong to one.
    engines = pics["engines"]
    by_url = {}
    for e in engines:
        for u in [e["address"], *e.get("also", [])]:
            by_url[u] = e

    def connectors(plugin):
        mcp = json.loads(read(f"plugins/{plugin}/.mcp.json"))
        servers = mcp.get("mcpServers", mcp)
        return [s.get("url") for s in servers.values() if s.get("url")]

    reached = {}
    for n in names:
        for u in connectors(n):
            if u not in by_url:
                problems.append(f"plugins/{n}/.mcp.json: {u} is not an engine in assets/src/pictures.json")
            else:
                reached.setdefault(by_url[u]["name"], set()).add(n)
    build_engines = []
    for u in connectors("antevo-build"):
        e = by_url.get(u)
        if e and e not in build_engines:
            build_engines.append(e)

    builds = skills.get("antevo-build", [])
    build_order = re.findall(r"^- \*\*[^*]+\*\* \(`([a-z0-9-]+)`\)", readme, re.M)
    builds_ordered = [b for b in build_order if b in builds] + [b for b in builds if b not in build_order]

    return {
        "problems": problems,
        "pics": pics,
        "plugins": plugins,
        "skills": skills,
        "n_plugins": len(names),
        "n_skills": sum(len(v) for v in skills.values()),
        "engines": engines,
        "n_engines": len(engines),
        "n_public": sum(1 for e in engines if e["public"]),
        "direct": [e for e in engines
                   if reached.get(e["name"], set()) - {"antevo-build"}],
        "build_engines": build_engines,
        "builds": builds_ordered,
        "readme": readme,
    }


def short(F, plugin):
    return F["pics"]["plugins"].get(plugin, {}).get("short") or plugin.replace("antevo-", "").replace("-", " ").title()


def build_card(F, slug):
    """name, tagline, finding and level for one build: pictures.json first, then
    the build's own example (its title, subtitle and first check)."""
    c = dict(F["pics"]["builds"].get(slug, {}))
    tpl = path("plugins", "antevo-build", "template", c.get("template", slug) + ".json")
    ex = json.load(open(tpl, encoding="utf-8")) if os.path.exists(tpl) else {}
    first = ((ex.get("tries") or {}).get("items") or [{}])[0]
    return {
        "slug": slug,
        "name": c.get("name") or (ex.get("kind") or slug).split(" · ")[0],
        "tagline": c.get("tagline") or (ex.get("subtitle", "") + "."),
        "finding": c.get("finding") or first.get("verdict", ""),
        "level": c.get("level") or first.get("level", "ink"),
        "page": f"antevo.ch/mcp/build/{slug}" if f"antevo.ch/mcp/build/{slug}" in F["readme"] else "",
    }


def alt_groups(engines):
    groups = {"free": ("is free", "are free"), "account": ("needs any Antevo account", "need any Antevo account"),
              "yours": ("needs your account", "need your account"),
              "arrangement": ("is by arrangement", "are by arrangement")}
    parts = []
    for g, (one, many) in groups.items():
        names = [e["alt"] for e in engines if e["group"] == g]
        if names:
            parts.append(f"{join(names)} {one if len(names) == 1 else many}")
    return "; ".join(parts)


# ─── the text ───────────────────────────────────────────────────────
# (file, pattern, replacement). Each pattern must be found: a sentence that
# was reworded so the pattern no longer matches fails the check, so a count
# can never slip out of reach silently.

def rules(F):
    np_, ns, nb = F["n_plugins"], F["n_skills"], len(F["builds"])
    be = F["build_engines"]
    be_pub = [e for e in be if e["public"]]
    be_sign = [e["name"] for e in be if not e["public"]]
    cards = [build_card(F, b) for b in F["builds"]]
    per_plugin = ", ".join(f"{short(F, p)} {len(F['skills'][p])}" for p in F["plugins"])
    builds_alt = (f'{W(nb)} builds, one prompt each: {join(c["name"] for c in cards)}, '
                  f'each with one finding from its own run, and a last line for your own build.')
    engines_alt = (f'{W(F["n_engines"])} Antevo engines, {w(F["n_public"])} without an account: '
                   f'{alt_groups(F["engines"])}. Each is a remote MCP server with its address.')
    table_rows = len(re.findall(r"^\| \*\*[IVXLC]+\.\*\* \|", F["readme"], re.M))

    r = [
        ("README.md", r'(<img alt=")Antevo for Claude: [a-z-]+ plugins, \d+ skills\.',
         rf"\g<1>Antevo for Claude: {w(np_)} plugins, {ns} skills."),
        ("README.md", r"\*\*[A-Z][a-z-]+ plugins and \d+ skills", f"**{W(np_)} plugins and {ns} skills"),
        ("README.md", r"Claude-\d+%20plugins%20%C2%B7%20\d+%20skills", f"Claude-{np_}%20plugins%20%C2%B7%20{ns}%20skills"),
        ("README.md", r'<img alt="[A-Z][a-z-]+ Antevo engines, [^"]*"', f'<img alt="{engines_alt}"'),
        ("README.md", r"The plugins connect [a-z-]+ of them directly; `antevo-build` connects [a-z-]+ at once(?:: [^\n]*?household)?\.",
         f"The plugins connect {w(len(F['direct']))} of them directly; `antevo-build` connects {w(len(be))} at once."),
        ("README.md", r'<img alt="[A-Z][a-z-]+ builds, one prompt each: [^"]*"', f'<img alt="{builds_alt}"'),
        ("README.md", r"`antevo-build` connects [a-z-]+ engines in one install", f"`antevo-build` connects {w(len(be))} engines in one install"),
        ("README.md", r"# [a-z-]+ builds on [a-z-]+ engines — [a-z-]+ public, [a-z-]+ sign in",
         f"# {w(nb)} builds on {w(len(be))} engines — {w(len(be_pub))} public, {w(len(be_sign))} sign in"),
        ("README.md", r'<img alt="[A-Z][a-z-]+ plugins, \d+ skills: [^"]*"', f'<img alt="{W(np_)} plugins, {ns} skills: {per_plugin}."'),
        ("README.md", r"\| \*\*antevo-build\*\* \| \*[a-z-]+ engines public; [^*|]+ sign in\* \|",
         f"| **antevo-build** | *{w(len(be_pub))} engines public; {join(be_sign)} sign in* |"),
        ("README.md", r"All [a-z-]+ are listed in the official", f"All {w(table_rows)} are listed in the official"),
        ("plugins/antevo-build/README.md", r'<img alt="[A-Z][a-z-]+ builds, one prompt each: [^"]*"', f'<img alt="{builds_alt}"'),
        ("plugins/antevo-build/README.md", r"This plugin connects [a-z-]+ Antevo engines", f"This plugin connects {w(len(be))} Antevo engines"),
        ("plugins/antevo-build/README.md", r"## The [a-z-]+ engines", f"## The {w(len(be))} engines"),
        ("plugins/antevo-build/README.md", r"[a-z-]+ builds so far", f"{w(nb)} builds so far"),
        ("plugins/antevo-build/.claude-plugin/plugin.json", r"Build your own tools on [a-z-]+ Antevo engines",
         f"Build your own tools on {w(len(be))} Antevo engines"),
        (".claude-plugin/marketplace.json", r"Build your own tools on [a-z-]+ Antevo engines",
         f"Build your own tools on {w(len(be))} Antevo engines"),
    ]
    for p in F["plugins"]:
        rel = f"plugins/{p}/README.md"
        if re.search(r"^- \*\*[A-Z][a-z-]+ skills?\*\*", read(rel), re.M):
            n = len(F["skills"][p])
            r.append((rel, r"^- \*\*[A-Z][a-z-]+ skills?\*\*", f"- **{W(n)} skill{'s' if n != 1 else ''}**"))
    return r


def text_pass(F, fix: bool):
    stale = []
    files = {}
    for rel, pat, rep in rules(F):
        text = files.setdefault(rel, read(rel))
        if not re.search(pat, text, re.M):
            F["problems"].append(f"{rel}: the counted sentence was not found ({pat[:60]}…); "
                                 "reword it back or update .github/scripts/counts.py")
            continue
        new = re.sub(pat, rep, text, flags=re.M)
        if new != text:
            stale.append(rel)
            files[rel] = new
    if fix:
        for rel in set(stale):
            write(rel, files[rel])
    return sorted(set(stale))


# ─── the pictures ───────────────────────────────────────────────────

TOKENS = {
    "light": dict(bg="#f2efe9", card="#fbf9f4", code="#ebe7df", ink="#252c28", accent="#592e2b", rule="#cbcbbf",
                  muted="#666c61", bronze="#75603f", green="#2f7a52", amber="#9a6a1f", red="#a3412a"),
    "dark": dict(bg="#1f2522", card="#283029", code="#2a322c", ink="#f2efe9", accent="#e0d1b5", rule="#46504a",
                 muted="#bfc5b8", bronze="#c8b89b", green="#86c29c", amber="#e2b663", red="#e0876f"),
}
FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:'
         'ital,wght@0,400;0,500;1,400&family=DM+Sans:opsz,wght@9..40,400;9..40,500&display=block">')
WIDTH = 1280  # CSS pixels, drawn at 2x: every PNG is 2560 wide


def page(mode, body, extra_css=""):
    t = TOKENS[mode]
    root = ";".join(f"--{k}:{v}" for k, v in t.items())
    return f"""<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>
:root{{{root}}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:var(--bg);width:{WIDTH}px}}
body{{padding:58px 72px 56px;color:var(--ink);font-family:"DM Sans",Arial,sans-serif;-webkit-font-smoothing:antialiased}}
.serif{{font-family:"Cormorant Garamond",Georgia,serif;font-weight:400}}
.mono{{font-family:ui-monospace,"SF Mono",Menlo,monospace}}
.kicker{{font-size:12.2px;letter-spacing:.16em;text-transform:uppercase;color:var(--bronze)}}
.head{{display:grid;grid-template-columns:1fr 404px;align-items:end;padding-bottom:30px;border-bottom:1px solid var(--rule)}}
.head h1{{font-family:"Cormorant Garamond",Georgia,serif;font-weight:400;font-size:58px;line-height:1.03;letter-spacing:-.01em;margin-top:20px}}
.head h1 em{{display:block;color:var(--accent);font-style:italic}}
.head p{{font-size:15px;line-height:25px;color:var(--muted);padding-bottom:4px}}
.green{{color:var(--green)}} .amber{{color:var(--amber)}} .red{{color:var(--red)}} .bronze{{color:var(--bronze)}} .ink{{color:var(--ink)}}
{extra_css}
</style></head><body>{body}</body></html>"""


def e(s):
    return html.escape(s, quote=False)


def picture_plugins(F, mode):
    ps = F["plugins"]
    cols = 3 if len(ps) % 4 and len(ps) % 3 == 0 else 4
    cells = []
    for p in ps:
        c = F["pics"]["plugins"].get(p, {})
        label = c.get("label", "").replace("{build_engines}", w(len(F["build_engines"])))
        cells.append(f'<div class="cell"><div class="n serif">{len(F["skills"][p])}</div><div>'
                     f'<div class="name serif">{e(short(F, p))}</div><div class="slug mono">{p}</div>'
                     f'<div class="kicker {c.get("tone", "bronze")}">{e(label)}</div></div></div>')
    css = f""".grid{{display:grid;grid-template-columns:repeat({cols},1fr);column-gap:36px}}
.cell{{display:grid;grid-template-columns:77px 1fr;align-items:center;padding:20px 0 19px;border-bottom:1px solid var(--rule)}}
.n{{font-size:62px;line-height:1;color:var(--accent)}}
.name{{font-size:26px;line-height:1.1}}
.cell .kicker{{font-size:11px}}
.slug{{font-size:11.4px;color:var(--muted);margin:5px 0 10px}}
.code{{display:flex;justify-content:space-between;align-items:center;margin-top:27px;height:51px;padding:0 21px;
  background:var(--code);border:1px solid var(--rule)}}
.code .mono{{font-size:15px}} .code span:last-child{{font-size:13px;color:var(--muted)}}"""
    body = (f'<div class="kicker">The plugins</div><div class="head"><h1>{W(F["n_plugins"])} plugins,'
            f'<em>{F["n_skills"]} skills.</em></h1><p>A skill is the know-how: which tool to call, in what order, and how '
            f'to say what the answer means without overclaiming. Each plugin adds its connection and its skills in '
            f'one install.</p></div><div class="grid">{"".join(cells)}</div>'
            f'<div class="code"><span class="mono">/plugin marketplace add ANTEVO-CH/plugins</span>'
            f'<span>Claude Code · Claude Desktop · claude.ai</span></div>')
    return page(mode, body, css)


def picture_builds(F, mode):
    cards = [build_card(F, b) for b in F["builds"]]
    rows = []
    for c in cards:
        rows.append(f'<div class="row"><div><div class="name serif">{e(c["name"])}</div>'
                    f'<div class="tag serif">{e(c["tagline"])}</div></div><div class="right">'
                    + (f'<div class="find {c["level"]}"><i></i>{e(c["finding"])}</div>' if c["finding"] else "")
                    + (f'<div class="page mono">{c["page"]}</div>' if c["page"] else "") + "</div></div>")
    rows.append(f'<div class="row yours"><div><div class="name serif">Your build</div>'
                f'<div class="tag serif">{W(len(F["build_engines"]))} engines, one install. So, what would you build?</div>'
                f'</div><div class="right"><div class="page mono">antevo.ch/mcp/build</div></div></div>')
    half = (len(rows) + 1) // 2
    css = """.cols{display:grid;grid-template-columns:1fr 1fr;column-gap:35px;align-items:start}
.row{display:flex;justify-content:space-between;align-items:flex-end;gap:18px;padding:15px 0 12px;border-bottom:1px solid var(--rule)}
.row>div:first-child{min-width:0}
.row .name{font-size:22px;line-height:1.2;white-space:nowrap}
.row .tag{font-size:15px;line-height:1.3;font-style:italic;color:var(--accent);margin-top:3px}
.right{text-align:right;white-space:nowrap}
.find{font-size:12px;font-weight:500;margin-bottom:8px}
.find i{display:inline-block;width:6px;height:6px;border-radius:50%;background:currentColor;margin-right:8px;vertical-align:1px}
.find.ink{color:var(--ink)}
.page{font-size:9.5px;color:var(--muted)}
.yours{border-top:4px solid var(--bronze);border-bottom:0;margin-top:-1px}
.yours .name{color:var(--accent)}
.foot{display:flex;justify-content:space-between;margin-top:27px;padding-top:26px;border-top:1px solid var(--rule);font-size:12px;color:var(--muted)}
.foot .mono{font-size:12.5px}"""
    body = (f'<div class="kicker">Build with Antevo</div><div class="head"><h1>{W(len(cards))} builds,'
            f'<em>one prompt each.</em></h1><p>Each build is a recipe, an example from a real run and a Claude skill. '
            f'Your assistant asks the engines in turn, says what each finding means, and lists the next steps with the '
            f'official links.</p></div><div class="cols" style="margin-top:8px"><div>{"".join(rows[:half])}</div>'
            f'<div>{"".join(rows[half:])}</div></div><div class="foot"><span>Real runs, company names replaced with '
            f'invented ones. A screen is not legal clearance. Not advice.</span>'
            f'<span class="mono">/plugin install antevo-build@antevo</span></div>')
    return page(mode, body, css)


def picture_engines(F, mode):
    cells = []
    for en in F["engines"]:
        tone = "green" if en["public"] else "bronze"
        cells.append(f'<div class="cell"><div class="kicker {tone}">{e(en["label"])}</div>'
                     f'<div class="name serif">{e(en["name"])}</div><p>{e(en["desc"])}</p>'
                     f'<div class="addr mono">{en["address"].removeprefix("https://")}</div></div>')
    css = """.grid{display:grid;grid-template-columns:repeat(3,1fr);column-gap:45px}
.cell{padding:32px 0 26px;border-bottom:1px solid var(--rule)}
.cell .name{font-size:36px;line-height:1.1;margin:12px 0 10px}
.cell p{font-size:15.5px;line-height:22px;color:var(--muted);min-height:44px}
.addr{font-size:13.5px;margin-top:10px}
.foot{display:flex;justify-content:space-between;margin-top:22px;font-size:13px;color:var(--muted)}
.foot b{font-weight:400;letter-spacing:.14em;color:var(--bronze);margin-right:8px}"""
    body = (f'<div class="kicker">The engines</div><div class="head"><h1>{W(F["n_engines"])} engines,'
            f'<em>{w(F["n_public"])} without an account.</em></h1><p>Each one is a remote MCP server over Streamable '
            f'HTTP, listed in the official MCP Registry under <span class="mono" style="font-size:14px">ch.antevo</span>. '
            f'Paste an address into any assistant that speaks MCP. There is nothing to download and nothing to run.</p>'
            f'</div><div class="grid">{"".join(cells)}</div><div class="foot"><span><b>FREE</b>no account, no personal data'
            f'</span><span><b>SIGN IN</b>OAuth 2.1 with PKCE; your account’s own permissions apply</span>'
            f'<span>antevo.ch/mcp</span></div>')
    return page(mode, body, css)


def picture_cover(F, mode):
    c = F["pics"]["cover"]
    logo = os.path.join(SRC, f"logo-{mode}.png")
    import base64
    data = base64.b64encode(open(logo, "rb").read()).decode()
    css = """body{height:640px;padding:0;position:relative}
.logo{position:absolute;left:70px;top:54px;width:122px;height:67px}
.repo{position:absolute;right:72px;top:63px;letter-spacing:.2em}
.left{position:absolute;left:72px;top:203px;width:640px}
.left h1{font-family:"Cormorant Garamond",Georgia,serif;font-weight:400;font-size:74px;line-height:.99;letter-spacing:-.02em;margin-top:22px;white-space:nowrap}
.left h1 em{display:block;color:var(--accent);font-style:italic}
.left p{font-size:17.2px;line-height:28px;color:var(--muted);margin-top:22px;width:590px}
.card{position:absolute;left:736px;top:165px;width:472px;height:344px;background:var(--card);padding:31px 32px;
  border-top:3px double var(--rule);border-bottom:3px double var(--rule)}
.card .q{font-size:31px;font-style:italic;color:var(--accent);margin:12px 0 26px;line-height:1.2}
.card .a{font-size:30px;line-height:33px;margin-top:12px}
.card .src{font-size:12.5px;line-height:18px;color:var(--bronze);margin-top:20px;padding-top:16px;border-top:1px solid var(--rule)}
.clients{position:absolute;left:72px;right:72px;top:556px;display:flex;justify-content:space-between;padding-top:22px;
  border-top:1px solid var(--rule);color:var(--muted)}"""
    body = (f'<img class="logo" alt="" src="data:image/png;base64,{data}">'
            f'<div class="kicker repo">ANTEVO-CH / PLUGINS</div>'
            f'<div class="left"><div class="kicker">For Claude Code, Claude Desktop and claude.ai</div>'
            f'<h1>Antevo for Claude.<em>{W(F["n_plugins"])} plugins, {F["n_skills"]} skills.</em></h1>'
            f'<p>Each plugin wires an Antevo connection and the skills that know how to read it. One install, and '
            f'your assistant asks the right engine.</p></div>'
            f'<div class="card"><div class="kicker">You ask</div><div class="q serif">“{e(c["ask"])}”</div>'
            f'<div class="kicker">Antevo answers</div><div class="a serif">{e(c["answer"])}</div>'
            f'<div class="src">{e(c["source"])}</div></div>'
            f'<div class="clients">{"".join(f"<span class=kicker style=color:var(--muted)>{e(x)}</span>" for x in c["clients"])}</div>')
    return page(mode, body, css)


PICTURES = {
    "cover-plugins": picture_cover,
    "plugins": picture_plugins,
    "builds": picture_builds,
    "engines": picture_engines,
}


def pages(F):
    return {f"{name}-{mode}": fn(F, mode) for name, fn in PICTURES.items() for mode in ("light", "dark")}


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def lock():
    try:
        return json.load(open(LOCK))
    except (OSError, ValueError):
        return {}


def draw(name, doc):
    """Draw one page to assets/<name>.png with headless Chrome, then trim the
    page to its content (the height follows the number of rows)."""
    from PIL import Image  # only --write needs it

    chrome = os.environ.get("CHROME") or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    with tempfile.TemporaryDirectory() as tmp:
        src, out = os.path.join(tmp, "p.html"), os.path.join(tmp, "p.png")
        open(src, "w", encoding="utf-8").write(doc)
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                        f"--window-size={WIDTH},2400", "--virtual-time-budget=8000", f"--screenshot={out}",
                        "file://" + src], check=True, capture_output=True)
        im = Image.open(out).convert("RGB")
    bg = im.getpixel((2, 2))
    px, (wd, ht) = im.load(), im.size
    last = 0
    for y in range(ht - 1, -1, -1):
        if any(px[x, y] != bg for x in range(0, wd, 3)):
            last = y
            break
    height = 1280 if name.startswith("cover-") else last + 1 + 112  # 56 CSS px below the last line
    im.crop((0, 0, wd, height)).save(path("assets", name + ".png"), optimize=True)


def picture_pass(F, fix: bool):
    want = {k: digest(v) for k, v in pages(F).items()}
    have = lock()
    stale = sorted(k for k in want if have.get(k) != want[k] or not os.path.exists(path("assets", k + ".png")))
    if fix and stale:
        docs = pages(F)
        for k in stale:
            draw(k, docs[k])
            have[k] = want[k]
        with open(LOCK, "w") as f:
            json.dump(dict(sorted(have.items())), f, indent=2)
            f.write("\n")
    return stale


def main(argv):
    fix = "--write" in argv
    if "--html" in argv:  # write the pages for a look in a browser
        out = argv[argv.index("--html") + 1]
        os.makedirs(out, exist_ok=True)
        for k, v in pages(facts()).items():
            open(os.path.join(out, k + ".html"), "w", encoding="utf-8").write(v)
        return 0
    F = facts()
    text = text_pass(F, fix)
    if fix:
        F = facts()  # the README feeds the order and the tables: read it again
    pics = picture_pass(F, fix)
    print(f"{F['n_plugins']} plugins, {F['n_skills']} skills, {len(F['builds'])} builds, "
          f"{F['n_engines']} engines ({F['n_public']} without an account), "
          f"{len(F['build_engines'])} in antevo-build")
    for p in F["problems"]:
        print("FAIL " + p)
    if fix:
        for t in text:
            print("fixed " + t)
        for p in pics:
            print("drew  assets/" + p + ".png")
        return 1 if F["problems"] else 0
    for t in text:
        print(f"FAIL {t}: a count is stale")
    for p in pics:
        print(f"FAIL assets/{p}.png: drawn from older counts or words")
    if text or pics or F["problems"]:
        print("Run: python3 .github/scripts/counts.py --write")
        return 1
    print("ok   every count matches the repository")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
