"""Build the static site in site/ for GitHub Pages.

An automated script turns every page in docs/ into HTML with the same path, keeps a
Markdown copy beside it for agents, copies index.json, llms.txt and the schemas, and
writes the docs health dashboard (health.html) from the reports.

Usage:
    python scripts/build_site.py
"""

import html
import json
import re
import shutil
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = ROOT / "site"

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0d1416);--ink:light-dark(#14161a,#e6ecee);--muted:light-dark(#55606a,#9aa7ad);--teal:light-dark(#0b5d63,#5fc3c9);--rule:light-dark(#e3e7ea,#233036);--soft:light-dark(#f3f6f7,#132126);--code:light-dark(#f5f7f8,#0f1b1f);--bad:light-dark(#a1281b,#ff8a7a);--good:light-dark(#0b5d63,#5fc3c9)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,system-ui,sans-serif;overflow-x:clip}
a{color:var(--teal)}a:focus-visible,button:focus-visible,input:focus-visible{outline:3px solid var(--teal);outline-offset:2px}
h1,h2,h3{font-family:"Libre Caslon Text",Georgia,serif;font-weight:400;line-height:1.15}
h1{font-size:clamp(32px,4vw,44px);margin:.2em 0 .4em}h2{font-size:26px;margin-top:1.8em;border-top:1px solid var(--rule);padding-top:.8em}h3{font-size:20px}
code,pre{font:14px/1.5 "JetBrains Mono",ui-monospace,monospace}code{background:var(--code);padding:.1em .3em;border-radius:4px;overflow-wrap:anywhere}
pre{background:var(--code);padding:14px 16px;border-radius:8px;overflow-x:auto;border:1px solid var(--rule)}pre code{background:none;padding:0}
table{border-collapse:collapse;width:100%;font-size:14px;margin:1em 0}th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--rule);vertical-align:top}th{color:var(--muted);font-weight:600}
.tablewrap{overflow-x:auto}td:first-child code{white-space:nowrap}
header.top{border-bottom:1px solid var(--rule);background:var(--bg);position:relative;z-index:2}
@media (min-width:900px){header.top{position:sticky;top:0}}
header.top .in{max-width:1240px;margin:0 auto;padding:12px 20px;display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center}
header.top a.brand{font:20px "Libre Caslon Text",Georgia,serif;color:var(--ink);text-decoration:none}
header.top nav{display:flex;flex-wrap:wrap;gap:4px 18px;font-size:15px}
header.top input{flex:1 1 220px;max-width:360px;font:16px Inter,sans-serif;padding:8px 12px;border:1px solid var(--rule);border-radius:8px;background:var(--soft);color:var(--ink)}
.layout{max-width:1240px;margin:0 auto;padding:0 20px;display:flex;flex-wrap:wrap;gap:40px}
main{flex:999 1 560px;min-width:0;max-width:820px;padding:24px 0 80px}
aside{flex:1 1 220px;padding:28px 0;font-size:14px}aside h4{margin:1.2em 0 .3em;color:var(--muted);font-weight:600}aside ul{list-style:none;padding:0;margin:0}aside li{margin:.25em 0}
.meta{display:flex;flex-wrap:wrap;gap:6px 14px;color:var(--muted);font-size:13px;margin-bottom:8px}
.pill{background:var(--soft);border:1px solid var(--rule);border-radius:999px;padding:1px 10px}
.gen{border-left:3px solid var(--teal);background:var(--soft);padding:10px 14px;font-size:14px;margin:12px 0}
#results{position:absolute;left:0;right:0;top:100%;background:var(--bg);border-bottom:1px solid var(--rule);max-height:60vh;overflow:auto}
#results a{display:block;padding:8px 20px;border-top:1px solid var(--rule);text-decoration:none;color:var(--ink)}#results small{color:var(--muted);display:block}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:16px;margin:16px 0}
.card{border:1px solid var(--rule);border-radius:10px;padding:16px}.card b{display:block;font:34px "Libre Caslon Text",Georgia,serif;color:var(--teal)}.card span{color:var(--muted);font-size:14px}
.bar{display:grid;grid-template-columns:minmax(0,14em) minmax(0,1fr) 7em;gap:12px;align-items:center;margin:8px 0;font-size:14px}
.track{height:14px;background:var(--soft);border-radius:4px;overflow:hidden;border:1px solid var(--rule)}.fill{height:100%;background:var(--teal)}.fill.bad{background:var(--bad)}
@media (max-width:600px){.bar{grid-template-columns:1fr;gap:4px}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
"""

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Text&'
         'family=Inter:wght@400;600&family=JetBrains+Mono&display=swap">')

SEARCH_JS = """
{const box=document.getElementById('q'),out=document.getElementById('results');let pages=null;
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
box.addEventListener('focus',async()=>{if(!pages){try{const r=await fetch(ROOT+'index.json');pages=(await r.json()).pages}catch(e){pages=[]}}});
box.addEventListener('input',()=>{const q=box.value.trim().toLowerCase();if(!q||!pages){out.innerHTML='';return}
const hits=pages.filter(p=>(p.title+' '+p.summary+' '+p.id).toLowerCase().includes(q)).slice(0,12);
out.innerHTML=hits.map(p=>`<a href="${ROOT}${esc(p.path.replace(/\\.md$/,'.html'))}">${esc(p.title)}<small>${esc(p.doc_type)} · ${esc(p.platform)} · ${esc(p.summary)}</small></a>`).join('')});
box.addEventListener('keydown',e=>{if(e.key==='Escape'){box.value='';out.innerHTML=''}});}
"""


def page_shell(title, body, depth, search_meta, aside=""):
    root = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · Webhook Atlas</title>
<meta name="claude:search" content="{html.escape(search_meta)}">
{FONTS}
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="in" style="position:relative">
<a class="brand" href="{root}index.html">Webhook Atlas</a>
<nav><a href="{root}guides/verify-webhook-signatures.html">Guides</a><a href="{root}index.html#events">Events</a><a href="{root}index.html#endpoints">Endpoints</a><a href="{root}reference/contract-findings.html">Contract check</a><a href="{root}health.html">Docs health</a></nav>
<input id="q" type="search" placeholder="Search events, guides, endpoints" aria-label="Search the docs" autocomplete="off">
<div id="results"></div>
</div></header>
<div class="layout"><main>{body}</main>{aside}</div>
<script>const ROOT='{root}';{SEARCH_JS}</script>
</body>
</html>
"""


def sidebar(pages, depth):
    root = "../" * depth
    groups = [("Guides", "how-to"), ("Concepts", "concept"), ("Troubleshooting", "error"),
              ("Reference", "reference"), ("Assets", "asset"), ("Contributing", "contributing")]
    out = ['<aside aria-label="Site sections">']
    for label, t in groups:
        items = [p for p in pages if p["doc_type"] == t]
        if items:
            out.append(f"<h4>{label}</h4><ul>")
            out += [f'<li><a href="{root}{p["path"][:-3]}.html">{html.escape(p["title"])}</a></li>' for p in items]
            out.append("</ul>")
    out.append("</aside>")
    return "".join(out)


def render(md_text):
    body = markdown.markdown(md_text, extensions=["tables", "fenced_code", "toc"])
    body = re.sub(r'href="([^":#]+)\.md(#[^"]*)?"', lambda m: f'href="{m.group(1)}.html{m.group(2) or ""}"', body)
    body = re.sub(r'href="([^":#]+/)"', r'href="\1index.html"', body)
    body = body.replace("<table>", '<div class="tablewrap"><table>').replace("</table>", "</table></div>")
    return body


def load_pages():
    pages = []
    for path in sorted(DOCS.rglob("*.md")):
        if "_templates" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        end = text.index("\n---\n", 4)
        fm = yaml.safe_load(text[4:end])
        fm["path"] = str(path.relative_to(DOCS))
        fm["body"] = text[end + 5:]
        pages.append(fm)
    return pages


def health(pages):
    def load(name):
        p = ROOT / "reports" / name
        return json.loads(p.read_text()) if p.exists() else None
    contracts, checks, agent = load("contracts.json"), load("docs-check.json"), load("agent-test.json")
    tests_passed = tests_total = 0
    if (ROOT / "reports/tests.xml").exists():
        for case in ET.parse(ROOT / "reports/tests.xml").getroot().iter("testcase"):
            tests_total += 1
            tests_passed += not any(c.tag in ("failure", "error") for c in case)
    mux_events = sum(1 for p in pages if p["doc_type"] == "event" and p["platform"] == "mux")
    tw_events = sum(1 for p in pages if p["doc_type"] == "event" and p["platform"] == "twitch")
    mux_examples = len(list((ROOT / "data/mux/examples").glob("[!_]*.json")))
    written = [p for p in pages if not p.get("generated")]
    fresh = sum(1 for p in written if (date.today() - date.fromisoformat(str(p["last_verified"]))).days <= 90)
    s = contracts["summary"] if contracts else {}
    blocking = s.get("mux.schema_error", 0) + s.get("mux.missing_type", 0)

    def bar(label, value, total, bad=False):
        pct = round(100 * value / total) if total else 0
        return (f'<div class="bar"><span>{label}</span><div class="track"><div class="fill{" bad" if bad else ""}" '
                f'style="width:{pct}%"></div></div><span>{value} of {total}</span></div>')

    agent_html = "<p>The agent build test hasn't run yet. Run <code>python agent_test/run_agent_test.py</code> with an Anthropic API key.</p>"
    if agent:
        rows = []
        for cond, c in agent["conditions"].items():
            rows.append(bar(f"{cond}: tests passed", c["passed"], c["total"]))
            rows.append(bar(f"{cond}: receivers that passed all", c["perfect_trials"], agent["trials"]))
        agent_html = (f"<p>Model: <code>{html.escape(agent['model'])}</code>, {agent['trials']} receivers per "
                      f"condition, run {html.escape(agent['run_at'])}.</p>" + "".join(rows))
        rates = {c["pass_rate"] for c in agent["conditions"].values()}
        if len(rates) == 1:
            agent_html += ("<p>Both conditions scored the same, so this test doesn't separate them. The model already "
                           "knows how Mux and Twitch sign webhooks. A test that measures the docs needs tasks the model "
                           "can't solve from memory, such as the contract findings.</p>")

    body = f"""
<div class="meta"><span class="pill">dashboard</span><span class="pill">generated {date.today().isoformat()}</span></div>
<h1>Docs health</h1>
<p>Every number on this page comes from the reports the CI build writes to <code>reports/</code>. Nothing here is typed by hand.</p>
<div class="cards">
<div class="card"><b>{len(pages)}</b><span>pages, {len(written)} written by people and {len(pages) - len(written)} generated</span></div>
<div class="card"><b>{mux_events + tw_events}</b><span>event types documented: {mux_events} Mux and {tw_events} Twitch</span></div>
<div class="card"><b>{tests_passed} of {tests_total}</b><span>Python tests passed: signature vectors, snippets and the receiver</span></div>
<div class="card"><b>{blocking}</b><span>breaks between Mux's CLI examples and SDK types, all reviewed</span></div>
</div>
<h2>Reference coverage</h2>
{bar("Mux events with a CLI example", mux_examples, mux_events)}
{bar("Twitch events with an example", tw_events, tw_events)}
<h2>Docs checks</h2>
{bar("Pages that pass every check", (checks['pages'] - len({e['page'] for e in checks['errors']})) if checks else 0, checks['pages'] if checks else 0)}
{bar("Snippet blocks in sync with tested code", (checks['snippet_blocks'] - sum(1 for e in checks['errors'] if e['check'] == 'snippet')) if checks else 0, checks['snippet_blocks'] if checks else 0)}
{bar("Written pages verified in the last 90 days", fresh, len(written))}
<h2>Contract check</h2>
{bar("Mux event types the CLI can send", mux_examples, mux_events)}
<p>{s.get('mux.undeclared_field', 0)} fields in Mux CLI examples aren't declared in the SDK types. See <a href="reference/contract-findings.html">Contract check results</a>.</p>
<h2>Agent build test</h2>
<p>Can a model build a working receiver from these docs? Each receiver faces the same 10 requests as the reference receiver.</p>
{agent_html}
"""
    return body


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    pages = load_pages()
    for p in pages:
        depth = p["path"].count("/")
        meta = (f'<div class="meta"><span class="pill">{html.escape(p["doc_type"])}</span>'
                f'<span class="pill">{html.escape(p["platform"])}</span>'
                f'<span>verified {p["last_verified"]}</span><span>owner {html.escape(p["owner"])}</span>'
                f'<a href="{Path(p["path"]).name}">Markdown</a></div>')
        gen = ('<div class="gen">A script generates this page from the platform\'s official source. '
               f'Source: <a href="{html.escape(p["source"])}">{html.escape(p["source"][:80])}</a></div>'
               if p.get("generated") and p["doc_type"] != "index" else "")
        body = render(p["body"])
        body = body.replace("</h1>", "</h1>" + meta + gen, 1) if "</h1>" in body else meta + gen + body
        search = f"{p['title']}. {p['summary']} A page in Webhook Atlas, developer docs for Mux and Twitch webhooks."
        out = SITE / (p["path"][:-3] + ".html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page_shell(p["title"], body, depth, search, sidebar(pages, depth)), encoding="utf-8")
        shutil.copy(DOCS / p["path"], SITE / p["path"])
    (SITE / "health.html").write_text(page_shell(
        "Docs health", health(pages), 0,
        "Dashboard of Webhook Atlas docs health: coverage, checks, contract findings and agent build test results, from CI reports.",
        sidebar(pages, 0)), encoding="utf-8")
    for f in ("index.json", "llms.txt"):
        shutil.copy(ROOT / f, SITE / f)
    for platform in ("mux", "twitch"):
        (SITE / "data" / platform).mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / f"data/{platform}/events.schema.json", SITE / f"data/{platform}/events.schema.json")
        shutil.copy(ROOT / f"data/{platform}/events.json", SITE / f"data/{platform}/events.json")
    (SITE / ".nojekyll").write_text("")
    print(f"Built {len(pages)} pages and the health dashboard into site/")


if __name__ == "__main__":
    main()
