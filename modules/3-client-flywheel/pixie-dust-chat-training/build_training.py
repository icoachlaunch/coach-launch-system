"""Builds the Pixie Dust Chat(TM) client training site from the Markdown chapters.

    python build_training.py              -> site/        (a local preview, no access code)
    python build_training.py --publish    -> <repo>/pixie-dust-chat-training/   (the live copy, behind its own code)

Same build pattern and the same Guidebook styling as the Sniper Close(TM) training
(modules/2-money-magnet/sniper-close-system-training/build_training.py), which this copies and never edits.

Reads  chapters/*.md                     one file per chapter: "# Chapter N · Title", then "## " sections
       ../pixie-dust-chat/pixie-*-prompt.md   the six builder prompts (member editions), embedded in the Launch Kit
Writes index.html, one page per chapter, launch-kit.html and assets/ (Guidebook CSS, logo, codex, icons, chapters.js)

Chapter Markdown: "## This chapter in one minute" (a "- " list) becomes the minute box, "## Your action" becomes the
tick box, "- ✕ ..." followed by "- ✓ ..." becomes a right/wrong pair, "> **Title.** text" becomes a callout,
"1. " lines become numbered steps, and | tables | become tables. The "> Status" block at the top and every
`[MATTHEW: ...]`, `[PARKED ...]` and `[VERIFY ...]` note are stripped.

Access: the published copy sits behind its OWN code (assets/gate.js in the published folder, stamped separately and
never overwritten here). A code only hides the page; the content is still in the page source. When the Guidebook's
HighLevel sign-in host is ready, this folder moves behind it as is (suggested tag: pixie_vip).
"""
import html, json, os, re, shutil, sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path(os.environ["CL_REPO"]) if os.environ.get("CL_REPO") else HERE.parents[2]   # cl-engine-builder-prompts
GUIDE = REPO / "guidebook" / "assets"
ICONS = REPO / "assets" / "icons"
SRC = HERE / "chapters"
# The six builder prompts live with the Guidebook's Pixie Dust Chat(TM) chapter, so there is one copy of each.
KIT = Path(os.environ["PDC_KIT"]) if os.environ.get("PDC_KIT") else HERE.parent / "pixie-dust-chat"
PUBLISH = "--publish" in sys.argv
OUT = REPO / "pixie-dust-chat-training" if PUBLISH else HERE / "site"
GATE_HEAD = '<style id="cl-gate-css">body>*:not(#cl-gate){display:none!important}</style>\n<script src="assets/gate.js"></script>\n' if PUBLISH else ""
TITLE = "Pixie Dust Chat™"
ICON = "pixie-dust-chat.svg"
# Paid ads and the whole Engine point to the Academy (Matthew, 2026-12-04/05).
CTA_URL = "https://sniper.coachlaunch.com/academy"
CTA = f"""
    <div class="cta">
      <div>
        <p class="eb">The $100K Day Academy™</p>
        <h2>Every Piece of the Engine, <span class="hl">Connected</span></h2>
        <p class="cta-sub">Pixie Dust Chat™ is one of nine steps. The Academy has all nine, built and connected, so every conversation fills an event that sells.</p>
      </div>
      <div class="cta-act"><a class="btn" href="{CTA_URL}" target="_blank" rel="noopener">JOIN THE ACADEMY</a></div>
    </div>
"""

PARTS = [
    (1, "The System", range(0, 2)),
    (2, "Value Bomb", range(2, 4)),
    (3, "Content", range(4, 7)),
    (4, "Setup", range(7, 10)),
    (5, "Pixie Dust Ads", range(10, 14)),
    (6, "Optimise", range(14, 16)),
]
SOON = {}
INTERNAL = re.compile(r"`\[(MATTHEW|PARKED|VERIFY)[^`]*`")

# The six builders, in run order: (embed key, prompt file, chip, name, what it does, steps, you're done when)
TOOLS = [
    ("vb", "pixie-value-bomb-prompt.md", "Part 1 · Your constraints tool", "The Pixie Value Bomb™ Builder",
     "It helps you pick approach A (one step) or B (your whole Magic Formula™), designs your three constraints, scoring and quick wins, then builds the working tool as one page you can share, with a Copy my result button.",
     ["<strong>Press Copy the prompt</strong> and open a new chat.",
      "<strong>Paste it and send.</strong> It explains the value bomb and asks which approach fits. It asks one question, then waits.",
      "<strong>Answer one question at a time</strong> and approve each piece before it moves on.",
      "<strong>Save both files:</strong> value-bomb-spec.md and value-bomb.html. Open the page on your phone, run it once and tap Copy my result."],
     "your value bomb opens on your phone and Copy my result works.", "Chapters 2 and 3"),
    ("dm", "pixie-dm-script-prompt.md", "Part 2A · Your content", "The Pixie DM Script Builder",
     "It reads your Value Bomb Spec and writes every message on C·H·A·T: the public replies, Message 1 with your four buckets, Messages 2 and 3, the three paths, follow-ups and objections. Then it writes your nurture emails: seven for people who finish but don't book, and three for people who book.",
     ["<strong>Press Copy the prompt</strong> and open a new chat.",
      "<strong>Paste it and send.</strong> It reads your Spec back to you, then builds one stage at a time.",
      "<strong>Answer one question at a time</strong> and approve each piece before it moves on.",
      "<strong>Save both files</strong> after it passes the Script Check: pixie-dm-script.md and pixie-emails.md."],
     "you have every message from the comment to the close, and your two email sequences.", "Chapters 4, 5 and 6"),
    ("co", "pixie-call-out-prompt.md", "Part 2B · Your content", "The Pixie Call-Out Builder",
     "It picks your keyword and writes three comment ads (script, caption, pinned comment, filming note), two Send Message ads with their Conversation Form, and three Open Door posts for your page, group and stories.",
     ["<strong>Press Copy the prompt</strong> and open a new chat.",
      "<strong>Paste it and send.</strong> It reads your Spec and DM Script, then asks about your keyword.",
      "<strong>Answer one question at a time</strong> and approve each piece before it moves on.",
      "<strong>Save it</strong> after it passes the Call-Out Check: pixie-call-outs.md."],
     "you have three comment videos to film, two Send Message ads and three posts.", "Chapter 6"),
    ("hl", "pixie-highlevel-prompt.md", "Part 3 · Setup", "The Pixie HighLevel Builder",
     "It walks you through the same HighLevel setup we build for our done-for-you clients, one click at a time: the email box and webhook on your value bomb, your tags and custom fields, Workflows 1, 2 and 3, your nurture emails, the comment auto-replies for Instagram and Facebook, and a full test from a personal account.",
     ["<strong>Have HighLevel open in another tab.</strong> Press Copy the prompt and open a new chat.",
      "<strong>Paste it and send.</strong> It reads your Spec, DM Script and emails, then checks what you have set up already.",
      "<strong>Build one step at a time</strong> and tell it what you see. Nothing is switched on until you've tested it.",
      "<strong>Save it:</strong> pixie-build-sheet.md, with every workflow, tag and test ticked."],
     "every workflow is built, tested from a personal account and ticked on your build sheet.", "Chapters 7, 8 and 9"),
    ("ads", "pixie-ads-prompt.md", "Part 4 · Dragon Fire Ads™", "The Pixie Ads Builder",
     "It builds your ads with you inside Dragon Fire Ads™, click by click: three cold comment ads from your own posts, your warm Send Message ads with your four buckets, and your Hot 7 retargeting. Then it shows you how to find your winners and keep swapping in new hooks. It only works in Dragon Fire Ads™.",
     ["<strong>Open <a href=\"https://ads.coachlaunch.com\" target=\"_blank\" rel=\"noopener\">ads.coachlaunch.com</a></strong> and log in, or sign up if you're new.",
      "<strong>Press Copy the prompt</strong>, open a new chat, paste it and send. It reads your call-outs and build sheet, then asks for your budget and your posts.",
      "<strong>Save each campaign as a Draft,</strong> check it, then launch and test the live ad from a personal account.",
      "<strong>Save it:</strong> pixie-ad-register.csv and the ads part of your build sheet."],
     "your three cold ads are live, named, tracked with UTMs and tested.", "Chapters 10 to 13"),
    ("rv", "pixie-review-prompt.md", "Part 5 · Review and optimise", "The Pixie Review Builder",
     "Run it once a week with your numbers. It judges each ad, finds the first place people drop out of your funnel, checks your DMs against the rules, and turns what your value bomb results say into next week's hooks, content and offer. You leave with at most three changes, one at a time.",
     ["<strong>Wait until your ads have run 3 days</strong> and spent at least $30 each.",
      "<strong>Press Copy the prompt</strong>, open a new chat and paste it. Then give it your ad numbers, your HighLevel tag counts and your results sheet.",
      "<strong>Answer one question at a time.</strong> It won't guess a number you haven't given it.",
      "<strong>Save it:</strong> reviews/[date]-review.md, and add its row to results-log.csv."],
     "you have no more than three changes for next week, and you know which one comes first.", "Chapters 14 and 15"),
]

SVG_CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
SVG_PEN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20h4L19 9l-4-4L4 16z"/><path d="m13.5 6.5 4 4"/></svg>'
SVG_DOC = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5"/></svg>'
SVG_STAR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/></svg>'
SVG_COPY = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/></svg>'
SVG_DOWN = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>'
SVG_BACK = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'
SVG_NEXT = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


# ---------- small helpers ----------
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\*\w])\*(?!\s)(.+?)(?<!\s)\*(?![\*\w])", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}"' +
               (' target="_blank" rel="noopener"' if m.group(2).startswith("http") else "") + f">{m.group(1)}</a>", s)
    return s


def plain(s):
    return re.sub(r"[*`]", "", s).strip()


def hl(title):
    """Highlight the last word or two of a heading, like the Guidebook does."""
    t = html.escape(title, quote=False)
    words = t.split(" ")
    if len(words) < 2:
        return f'<span class="hl">{t}</span>'
    k = 2 if len(words) >= 4 else 1
    if words[-k] in ("·", "&amp;"):
        k = 1
    return " ".join(words[:-k]) + ' <span class="hl">' + " ".join(words[-k:]) + "</span>"


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", plain(s).lower()).strip("-")


def part_of(n):
    for num, name, rng in PARTS:
        if n in rng:
            return num, name
    return 0, ""


# ---------- markdown -> blocks ----------
def clean_lines(text):
    out, started = [], False
    for ln in text.splitlines():
        if not started and (ln.startswith(">") or not ln.strip() or ln.startswith("# ")):
            if ln.startswith("# "):
                out.append(ln)
            continue                       # drops the internal "> Status / Built from" block
        started = True
        if ln.strip() == "---":
            out.append("")
            continue
        if ln.startswith("*Next:"):
            continue
        ln2 = INTERNAL.sub("", ln).rstrip()
        if ln.strip() and not ln2.strip():
            continue
        out.append(ln2)
    return out


def split_row(ln):
    cells = re.split(r"(?<!\\)\|", ln.strip().strip("|"))
    return [c.strip().replace("\\|", "|") for c in cells]


def blocks(lines):
    h, i, n = [], 0, len(lines)
    while i < n:
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        if ln.strip() == "@@CALCULATOR@@":   # the live Example Calculator, embedded in the page
            h.append('<div class="lcc-frame"><div class="tool-bar"><i></i><i></i><i></i><span>Example Calculator · Launch Constraint Calculator</span></div>\n'
                     + (EXAMPLES / "launch-constraint-calculator-embed.html").read_text(encoding="utf-8") + "\n</div>")
            i += 1
            continue
        if ln.startswith("```"):
            i += 1
            code = []
            while i < n and not lines[i].startswith("```"):
                code.append(lines[i])
                i += 1
            i += 1
            h.append('<pre class="dmcopy">' + html.escape("\n".join(code)) + "</pre>")
            continue
        if ln.startswith("### "):
            h.append(f"<h3>{inline(ln[4:])}</h3>")
            i += 1
            continue
        if ln.startswith("=> "):              # a flow: => A → B → C
            steps = [x.strip() for x in ln[3:].split("→")]
            h.append('<div class="flow">' + '<i class="flow-arr">→</i>'.join(f'<span class="flow-st"><em>{k}</em>{inline(x)}</span>' for k, x in enumerate(steps, 1)) + "</div>")
            i += 1
            continue
        if ln.startswith(":: "):              # cards: :: Small | Title | text   (one line per card)
            cards = []
            while i < n and lines[i].startswith(":: "):
                parts = [x.strip() for x in lines[i][3:].split(" | ")]
                parts = ([""] * (3 - len(parts))) + parts
                cards.append(f'<div class="vcard"><small>{inline(parts[0])}</small><b>{inline(parts[1])}</b><p>{inline(parts[2])}</p></div>')
                i += 1
            h.append(f'<div class="cards3{" cards2" if len(cards) in (2, 4) else ""}">' + "".join(cards) + "</div>")
            continue
        if ln.startswith("> "):
            txt = []
            while i < n and lines[i].startswith(">"):
                txt.append(lines[i][1:].strip())
                i += 1
            body = " ".join(txt)
            m = re.match(r"\*\*(.+?)\*\*\s*(.*)", body)
            title, rest = (m.group(1).rstrip("."), m.group(2)) if m else ("Remember", body)
            h.append(f'<div class="watch"><small>{inline(title)}</small><p>{inline(rest)}</p></div>')
            continue
        if ln.lstrip().startswith("|") and i + 1 < n and re.match(r"^\s*\|[\s:\-|]+\|\s*$", lines[i + 1]):
            head = split_row(ln)
            rows, i = [], i + 2
            while i < n and lines[i].lstrip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            t = '<div class="tbl-scroll"><table class="rows"><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            for r in rows:
                t += "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
            h.append(t + "</tbody></table></div>")
            continue
        if re.match(r"^- ", ln):
            items = []
            while i < n and re.match(r"^- ", lines[i]):
                items.append(lines[i][2:].strip())
                i += 1
            if len(items) == 2 and items[0].startswith("✕") and items[1].startswith("✓"):
                h.append('<div class="pair"><div class="no"><small>✕ Not that</small><p>' + inline(items[0][1:].strip()) +
                         '</p></div><div class="yes"><small>✓ Do this</small><p>' + inline(items[1][1:].strip()) + "</p></div></div>")
            else:
                h.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
            continue
        if re.match(r"^\d+\. ", ln):
            items = []
            while i < n and re.match(r"^\d+\. ", lines[i]):
                items.append(re.sub(r"^\d+\. ", "", lines[i]).strip())
                i += 1
            h.append('<ol class="steps">' + "".join(f"<li><span>{inline(x)}</span></li>" for x in items) + "</ol>")
            continue
        para = [ln.strip()]
        i += 1
        while i < n and lines[i].strip() and not re.match(r"^(#|- |\d+\. |\||> |=> |:: )", lines[i]):
            para.append(lines[i].strip())
            i += 1
        h.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n      ".join(h)


def parse(path):
    lines = clean_lines(path.read_text(encoding="utf-8"))
    m = re.match(r"# Chapter (\d+) · (.+)", lines[0])
    ch = {"n": int(m.group(1)), "title": m.group(2).strip(), "slug": path.stem, "secs": [], "minute": [], "action": ""}
    cur = None
    for ln in lines[1:]:
        if ln.startswith("## "):
            cur = {"title": ln[3:].strip(), "lines": []}
            ch["secs"].append(cur)
        elif cur is not None:
            cur["lines"].append(ln)
    keep = []
    for s in ch["secs"]:
        body = [x for x in s["lines"] if x.strip()]
        low = s["title"].lower()
        if "in one minute" in low:
            ch["minute"] = [x[2:].strip() for x in body if x.startswith("- ")]
        elif low.startswith("your action"):
            ch["action"] = " ".join(body)
        elif body:
            keep.append(s)
    ch["secs"] = keep
    return ch


# ---------- page shell ----------
def shell(slug, title, crumb, main, extra="", home=False):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)} · {TITLE} Training · Coach Launch</title>
<link rel="stylesheet" href="assets/coach-launch.css">
<link rel="stylesheet" href="assets/guidebook.css">
<link rel="stylesheet" href="assets/pixie.css">
{GATE_HEAD}</head>
<body data-slug="{slug}">

<header class="topbar">
  <div class="topbar-in">
    <button class="menu-btn" type="button" aria-label="Open the contents" aria-expanded="false"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
    <a class="brand" href="index.html"><img src="assets/coach-launch-logo.png" alt="Coach Launch"><span class="brand-txt"><b>{TITLE}</b><span>{html.escape(crumb)}</span></span></a>
    <span class="topbar-sp"></span>
    <button class="srch" type="button" data-search aria-label="Search the training"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><span class="srch-txt">Search the training</span><kbd>Ctrl K</kbd></button>
    <a class="btn btn--sm" href="{CTA_URL}" target="_blank" rel="noopener">JOIN THE ACADEMY</a>
  </div>
  <i class="readbar"></i>
</header>

<div class="shell{' shell--home' if home else ''}">
  <div class="toc-wrap"><nav class="toc" id="toc" aria-label="Contents"></nav></div>

  <main class="page" id="top">
{main}
{CTA}
    <p class="updated">Last updated {date.today().isoformat()} · © Coach Launch. For your own business only. Not for resale or sharing.</p>
  </main>
{'' if home else '  <aside class="otp-wrap"><nav class="otp" id="otp" aria-label="On this page"></nav></aside>'}
</div>
{extra}
<script src="assets/chapters.js"></script>
<script src="assets/guidebook.js"></script>
</body>
</html>
"""


def hero(eyebrow, title_html, sub=""):
    return f"""
    <div class="hero">
      <div>
        <p class="eyebrow">{eyebrow}</p>
        <h1>{title_html}</h1>{f'''
        <p class="sub">{sub}</p>''' if sub else ''}
      </div>
      <div class="hero-art"><img src="assets/icons/{ICON}" alt="Pixie Dust Chat™ icon"></div>
    </div>"""


def endnav(prev, nxt):
    if prev:
        a = f'<a href="{prev["slug"]}.html"><span class="arr">{SVG_BACK}</span><span><small>{prev.get("label") or "Chapter " + str(prev["n"])}</small><b>{html.escape(prev["title"])}</b></span></a>'
    else:
        a = f'<a href="index.html"><span class="arr">{SVG_BACK}</span><span><small>Contents</small><b>Training home</b></span></a>'
    if nxt:
        b = f'<a class="nx" href="{nxt["slug"]}.html"><span><small>{nxt.get("label") or "Chapter " + str(nxt["n"])}</small><b>{html.escape(nxt["title"])}</b></span><span class="arr">{SVG_NEXT}</span></a>'
    else:
        b = f'<a class="nx" href="launch-kit.html"><span><small>Start building</small><b>Pixie Launch Kit</b></span><span class="arr">{SVG_NEXT}</span></a>'
    return f'<nav class="endnav" aria-label="Previous and next chapter">\n      {a}\n      {b}\n    </nav>'


def chapter_page(ch, prev, nxt):
    pn, pname = part_of(ch["n"])
    m = [hero(f"Part {pn} · {pname} · Chapter {ch['n']}", hl(ch["title"]))]
    then = nxt["title"] if nxt else "Pixie Launch Kit"
    m.append(f"""
    <div class="facts">
      <div class="fact"><span class="fact-ic">{SVG_CLOCK}</span><small>Read</small><b data-read-time>~5 min</b></div>
      <div class="fact"><span class="fact-ic">{SVG_PEN}</span><small>Do</small><b>{'One action' if ch['action'] else 'Just read'}</b></div>
      <div class="fact"><span class="fact-ic">{SVG_STAR}</span><small>Part</small><b>{pn} · {html.escape(pname)}</b></div>
      <div class="fact"><span class="fact-ic">{SVG_DOC}</span><small>Then</small><b>{html.escape(then)}</b></div>
    </div>""")
    if ch["minute"]:
        lis = "".join(f"\n        <li><span>{inline(x)}</span></li>" for x in ch["minute"])
        m.append(f"""
    <div class="minute">
      <div class="minute-hd">{SVG_CLOCK.replace('<svg ', '<svg width="15" height="15" ')}This chapter in one minute</div>
      <ol>{lis}
      </ol>
    </div>""")
    m.append('\n    <div class="prose">')
    k = 0
    for s in ch["secs"]:
        k += 1
        num = f"{k:02d}"
        m.append(f"""
    <section class="sec" id="{slugify(s['title'])}" data-toc="{num} · {html.escape(plain(s['title']), quote=True)}">
      <p class="sec-num">{num}</p>
      <h2>{hl(plain(s['title']))}</h2>
      {blocks(s['lines'])}
    </section>""")
    if ch["action"]:
        k += 1
        m.append(f"""
    <section class="sec" id="your-action" data-toc="{k:02d} · Your action">
      <p class="sec-num">{k:02d}</p>
      <h2>Your <span class="hl">Action</span></h2>
      <p>Tick it off when it's done. Your tick stays in this browser, and the contents marks this chapter complete.</p>
      <ul class="actions" data-key="{ch['slug']}">
        <li><label><input type="checkbox"><span>{inline(ch['action'])}</span></label></li>
      </ul>
    </section>""")
    m.append("\n    </div><!-- /prose -->\n\n    " + endnav(prev, nxt))
    return shell(ch["slug"], ch["title"], f"Part {pn} · {pname}", "\n".join(m))


def embed(key, path):
    data = json.dumps(path.read_text(encoding="utf-8")).replace("</", "<\\/")
    return f'<script type="application/json" class="embed" data-key="{key}" data-file="{path.name}">{data}</script>'


def tool(key, chip, name, desc, steps, done, read):
    lis = "".join(f"<li><span>{x}</span></li>" for x in steps)
    return f"""
      <div class="tool">
        <div class="tool-bar"><i></i><i></i><i></i><span>Claude or ChatGPT · a new chat</span></div>
        <div class="tool-in">
          <div class="tool-hd"><span class="chip">{chip}</span><h3>{name}</h3></div>
          <p class="tool-desc">{desc}</p>
          <div class="tool-btns">
            <button class="btn" type="button" data-copy="{key}">{SVG_COPY}Copy the prompt</button>
            <button class="btn btn--ghost" type="button" data-download="{key}">{SVG_DOWN}Download .md</button>
          </div>
          <p class="micro">Paste the whole prompt as it is. The length is instructions for the AI, not work for you. Read first: {read}.</p>
          <ol class="steps">{lis}</ol>
          <p class="trap"><b>You're done when:</b> {done}</p>
        </div>
      </div>"""


def kit_page():
    secs = ""
    for i, (key, f, chip, name, desc, steps, done, read) in enumerate(TOOLS, 1):
        label = chip.split(" · ")[0]
        secs += f"""
    <section class="sec" id="{slugify(label)}" data-toc="{label} · {html.escape(name.replace('The ', '', 1).replace('Pixie ', ''))}">
      <p class="sec-num">{label}</p>
      <h2>{hl(name.replace('The ', '', 1))}</h2>
      {tool(key, chip, name, desc, steps, done, read)}
    </section>
"""
    main = hero("Start building · Six builders, five parts", 'Pixie <span class="hl">Launch Kit</span>',
                "Every builder you need to build and run your Pixie Dust Chat™, in the order you run them. Each one reads the files the last one made.") + f"""

    <div class="leave">
      <span class="ck"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 5 5 9-10"/></svg></span>
      <p><strong>You'll leave with</strong> your Pixie Value Bomb™ (a working constraints tool you can share), your DM script and nurture emails, your video scripts, ad copy and posts, your HighLevel automations, your ads in Dragon Fire Ads™, and a weekly review.</p>
    </div>

    <div class="prose">

    <section class="sec" id="start-here" data-toc="Start here">
      <p class="sec-num">Start here</p>
      <h2>Five Parts, <span class="hl">In Order</span></h2>
      <p class="lead">You don't need to be technical. If you can copy, paste and answer questions, you can do this.</p>
      <p>Each builder asks one question at a time and waits for your answer. Finish one part before you open the next. In Claude, start each one inside your $100K Day AI Workspace project so it can read your assets. ChatGPT works too.</p>
      <div class="howto howto--5">
        <div><em>1</em><b>Value bomb</b><p>Your constraints tool, built from your Magic Formula™.</p></div>
        <div><em>2</em><b>Content</b><p>Your DMs, emails, videos, ad copy and posts.</p></div>
        <div><em>3</em><b>HighLevel</b><p>Your automations, tags and email sequences.</p></div>
        <div><em>4</em><b>Ads</b><p>Your cold, warm and Hot 7 campaigns in Dragon Fire Ads™.</p></div>
        <div><em>5</em><b>Review</b><p>Every week: what to fix, what to keep, what to market next.</p></div>
      </div>
      <h3>What you need</h3>
      <ul class="checklist">
        <li>Your $Million Promise™, Golden Avatar™, Magic Formula™, SCORE™ Card and Money Model, plus your Goliath Content™ Map if you've built it.</li>
        <li>An account with Claude (claude.ai) or ChatGPT (chatgpt.com).</li>
        <li>HighLevel for Part 3. No HighLevel? You can run every step by hand to start.</li>
        <li>A Dragon Fire Ads™ login for Part 4, at <a href="https://ads.coachlaunch.com" target="_blank" rel="noopener">ads.coachlaunch.com</a>.</li>
      </ul>
      <div class="watch">
        <small>Save as you go</small>
        <p>Save everything in your AI Workspace at Client Engine › Client Flywheel › pixie-dust-chat, one copy of each file.</p>
      </div>
    </section>
{secs}
    </div><!-- /prose -->

    <nav class="endnav" aria-label="Back to the training">
      <a href="index.html"><span class="arr">{SVG_BACK}</span><span><small>Contents</small><b>Training home</b></span></a>
      <a class="nx" href="00-introduction.html"><span><small>Chapter 0</small><b>Introduction</b></span><span class="arr">{SVG_NEXT}</span></a>
    </nav>
"""
    extra = "\n".join(embed(key, KIT / f) for key, f, *_ in TOOLS)
    return shell("launch-kit", "Pixie Launch Kit", "Start building", main, extra)


EXAMPLE_ITEM = {"slug": "example-calculator", "label": "Example", "title": "Example Calculator", "num": "◆", "status": "live", "tool": "none"}
EXAMPLES = HERE / "examples"     # our own Launch Constraint Calculator (v2.4) and a picture of its diagnosis


def example_page():
    sample = ("My Launch Constraint diagnosis\nYour event is leaking in two places: Skill and System.\n"
              "Launch readiness: 5 of 14 checks passed. Gap to goal: $78,000.\n\nVolume: Worth a look\nSkill: Leaking\nSystem: Leaking\n\n"
              "Last event: $22,000 from 400 registrants, 120 live (30%), 10 buyers. Goal: $100,000.")
    main = hero("Part 2 · Your Pixie Value Bomb™ · Example", 'Example <span class="hl">Calculator</span>',
                "A working Pixie Value Bomb™: the Launch Constraint Calculator. Try it right here on this page and see exactly what your people will see.") + f"""

    <div class="prose">

    <section class="sec" id="see-it" data-toc="See it working">
      <p class="sec-num">The example</p>
      <h2>See It <span class="hl">Working</span></h2>
      <p>Coaches enter their last virtual event (a masterclass, workshop or challenge) and answer a few questions about it. The calculator names where the event is leaking, shows what each fix would have been worth in dollars, and ends with two buttons: <strong>Book my Launch Diagnosis</strong> and <strong>Copy my diagnosis</strong>.</p>
      <p>Try it right here. Press <strong>Fill in an example</strong>, then <strong>Show my diagnosis</strong>. The example numbers are made up, so you can see the whole result without your own. The booking button isn't connected in this copy.</p>
      <div class="lcc-frame">
        <div class="tool-bar"><i></i><i></i><i></i><span>coachlaunch.com · Launch Constraint Calculator</span></div>
@@LCC@@
      </div>
    </section>

    <section class="sec" id="why-it-works" data-toc="Why it's a good one">
      <p class="sec-num">Why</p>
      <h2>Why It's a <span class="hl">Good One</span></h2>
      <p>It is an Approach B tool (Chapter 3): one tool across a whole system that names which of three constraints is the gap. And it passes all three rules from Chapter 2.</p>
      <div class="tbl-scroll"><table class="rows"><thead><tr><th>The rule</th><th>How the example calculator does it</th></tr></thead><tbody>
        <tr><td><strong>Built backward from the offer</strong></td><td>Its three constraints are the three things Coach Launch fixes, and every constraint card ends with how we fix it.</td></tr>
        <tr><td><strong>Diagnostic</strong></td><td>It works from their own event: their goal, their numbers and their answers. Nothing on the result is generic.</td></tr>
        <tr><td><strong>It sends something back</strong></td><td>Copy my diagnosis puts their whole result on their clipboard, ready to paste into the DM.</td></tr>
      </tbody></table></div>
      <p>And it does all three jobs:</p>
      <div class="cards3">
        <div class="vcard"><small>Job 1</small><b>Shows the constraint</b><p>"Your event is leaking in two places: Skill and System. Fix System first."</p></div>
        <div class="vcard"><small>Job 2</small><b>Picks the path</b><p>No event yet goes to our event. A big gap goes to a call. One specific leak can close in the DM.</p></div>
        <div class="vcard"><small>Job 3</small><b>Collects research</b><p>Every diagnosis that comes back tells us which constraint our market is stuck on most.</p></div>
      </div>
    </section>

    <section class="sec" id="how-its-built" data-toc="How it's built">
      <p class="sec-num">Inside</p>
      <h2>How It's <span class="hl">Built</span></h2>
      <p>Three constraints, each with a plain name, and a group of questions for each one.</p>
      <div class="tbl-scroll"><table class="rows"><thead><tr><th>Constraint</th><th>In plain words</th><th>What it asks about</th></tr></thead><tbody>
        <tr><td><strong>Volume</strong></td><td>Getting people in</td><td>Where registrations came from, the size of their list, and whether registrants were their ideal clients</td></tr>
        <tr><td><strong>Skill</strong></td><td>Getting them to buy</td><td>Whether attendees stayed for the offer, the objection they heard most, and how making the offer felt</td></tr>
        <tr><td><strong>System</strong></td><td>Keeping them on the path</td><td>Reminders, the replay, follow-up, whether anything broke, and how they track people</td></tr>
      </tbody></table></div>
      <p>Each answer that points to a problem adds a finding worth 1 or 2 points to one constraint. The constraint with the most points is the one to fix first.</p>
      <div class="tbl-scroll"><table class="rows"><thead><tr><th>Points</th><th>What they see</th></tr></thead><tbody>
        <tr><td>3 or more</td><td>Leaking</td></tr><tr><td>1 to 2</td><td>Worth a look</td></tr><tr><td>0</td><td>Looks solid</td></tr>
      </tbody></table></div>
      <p>Every finding comes with <strong>a quick win</strong> they can do this week. That's where Message 3's small win comes from.</p>
    </section>

    <section class="sec" id="what-comes-back" data-toc="What comes back into the DM">
      <p class="sec-num">The DM</p>
      <h2>What Comes Back <span class="hl">Into the DM</span></h2>
      <p>This is what lands in the DM when someone taps Copy my diagnosis (from the built-in example):</p>
      <pre class="dmcopy">{html.escape(sample)}</pre>
      <p>Now the conversation has something real in it. Message 3 names their result in their terms, gives them one quick win, and asks the path question.</p>
    </section>

    <section class="sec" id="make-yours" data-toc="Make your own">
      <p class="sec-num">Your turn</p>
      <h2>Make Your <span class="hl">Own</span></h2>
      <p>Yours won't be about launches. It comes from your own Magic Formula™: one step, or all nine scored by your three phases (Chapter 3). Borrow the shape, not the questions:</p>
      <ul class="checklist">
        <li>Three constraints, each with a plain name your people already use.</li>
        <li>A result that names one constraint to fix first, in a sentence they'd say themselves.</li>
        <li>One quick win for each finding.</li>
        <li>A Copy my result button, so the result comes back into the DM.</li>
      </ul>
      <div class="watch"><small>Start small</small><p>This example goes deep because launches have a lot of moving parts. Your first version keeps to 4 to 6 inputs. You can add more once you see where people stop.</p></div>
      <p><a class="btn" href="launch-kit.html#part-1">BUILD YOURS WITH THE VALUE BOMB BUILDER</a></p>
    </section>

    </div><!-- /prose -->

    <nav class="endnav" aria-label="Back to the training">
      <a href="03-build-it-from-your-magic-formula.html"><span class="arr">{SVG_BACK}</span><span><small>Chapter 3</small><b>Build It From Your Magic Formula™</b></span></a>
      <a class="nx" href="04-your-dm-script.html"><span><small>Chapter 4</small><b>Your DM Script</b></span><span class="arr">{SVG_NEXT}</span></a>
    </nav>
"""
    lcc = (EXAMPLES / "launch-constraint-calculator-embed.html").read_text(encoding="utf-8")
    main = main.replace("@@LCC@@", lcc)
    return shell("example-calculator", "Example Calculator", "Part 2 · Your Pixie Value Bomb™", main)


def home_page(chs):
    by = {c["n"]: c for c in chs}
    cards = ""
    for pn, pname, rng in PARTS:
        cards += f'<div class="grp"><div class="grp-hd"><div><h3>Part {pn} · {html.escape(pname)}</h3></div></div><div class="chs">'
        for n in rng:
            if n in by:
                c = by[n]
                cards += f'<a class="ch" href="{c["slug"]}.html"><small>Chapter {n}</small><b>{html.escape(c["title"])}</b><span class="ch-ft"><span class="st st--live">Ready</span><span class="kind">{"Read + do" if c["action"] else "Read"}</span></span></a>'
            else:
                cards += f'<div class="ch is-soon"><small>Chapter {n}</small><b>{html.escape(SOON.get(n, ""))}</b><span class="ch-ft"><span class="st st--soon">Coming soon</span><span class="kind">Read</span></span></div>'
        cards += "</div></div>"
    main = hero("Coach Launch · Training", 'Pixie Dust <span class="hl">Chat™</span>',
                "Turn one comment into a real conversation, and a real conversation into a seat at your event, a booked call or a sale. Built on a constraints tool that shows them their gap.") + f"""

    <div class="leave">
      <span class="ck"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 5 5 9-10"/></svg></span>
      <p><strong>You'll leave with</strong> your Pixie Value Bomb™, your DM script and nurture emails, your video scripts, ad copy and posts, your HighLevel automations, your ads in Dragon Fire Ads™, and a weekly review.</p>
    </div>

    <section class="sec" id="where-you-are" data-toc="Where you are in the system">
      <p class="sec-num">You are here</p>
      <h2>Where You Are in <span class="hl">the System</span></h2>
      <p>Pixie Dust Chat™ is one step of a bigger system: The $100K Day Engine™. It has three pillars and nine steps, all built to sell one to many through a virtual event. This training is Step 8.</p>
      <div data-codex data-here="8" data-note="You are at Step 8, Pixie Dust Chat™. Its job: turn strangers into buyers with conversations, and fill your event."></div>
    </section>

    <section class="sec" id="how-to-use" data-toc="How to use this training">
      <p class="sec-num">Start here</p>
      <h2>How to Use <span class="hl">This Training</span></h2>
      <p>Go in order. The first three parts teach the system and build your assets. Part 4 sets it up, Part 5 runs your ads in Dragon Fire Ads™, and Part 6 is what you do every week once it's live.</p>
      <div class="howto">
        <div><em>1</em><b>Read the chapter</b><p>Why it works, how it works, the right and wrong versions, and the mistakes to avoid.</p></div>
        <div><em>2</em><b>Do the one action</b><p>Most chapters end with one. Tick it off and the contents marks the chapter done.</p></div>
        <div><em>3</em><b>Build with the kit</b><p>The <a href="launch-kit.html">Pixie Launch Kit</a> has all six builders, in the order you run them.</p></div>
      </div>
    </section>

    <section class="sec" id="chapters" data-toc="Every chapter">
      <p class="sec-num">The chapters</p>
      <h2>Every <span class="hl">Chapter</span></h2>
      <p>Six parts. Setup, your cold lane, your warm lane and Hot 7 each have their own chapter, so you always know which piece you're working on.</p>
      {cards}
    </section>
"""
    return shell("home", "Training home", "Training", main, home=True)


PIXIE_CSS = """/* Pixie Dust Chat(TM) training: small additions on top of the Guidebook styles. Built by build_training.py. */
.howto--5{grid-template-columns:repeat(5,minmax(0,1fr))}
@media (max-width:900px){.howto--5{grid-template-columns:1fr 1fr}}
@media (max-width:560px){.howto--5{grid-template-columns:1fr}}
.cta .cta-sub{margin:.5rem 0 0;max-width:46ch;opacity:.85}
.tool .trap{margin-top:1rem}
.lcc-frame{margin:1.25rem 0;border:1px solid var(--line);border-radius:14px;overflow:hidden;background:#f7f7f5}
.lcc-frame .tool-bar{border-bottom:1px solid var(--line)}
.lcc-frame #lcc .wrap{padding:24px 16px 40px}
.shot{margin:1.25rem 0;border:1px solid var(--line);border-radius:14px;overflow:hidden;background:var(--surface)}
.shot img{display:block;width:100%;height:auto}
.shot figcaption{padding:.7rem 1rem;font-size:.88rem;color:var(--ink-muted);border-top:1px solid var(--line)}
.dmcopy{white-space:pre-wrap;overflow-wrap:anywhere;background:var(--surface-alt);border:1px solid var(--line);border-left:4px solid var(--green);border-radius:12px;padding:1rem 1.1rem;font-size:.9rem;line-height:1.55}
.cards3.cards2{grid-template-columns:repeat(2,minmax(0,1fr))}
@media (max-width:640px){.cards3.cards2{grid-template-columns:1fr}}
.flow{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem;margin:1.25rem 0 1.5rem}
.flow-st{display:inline-flex;align-items:center;gap:.5rem;padding:.55rem .85rem;border:1px solid var(--line);border-radius:999px;background:var(--surface);font-weight:600;font-size:.92rem;line-height:1.25}
.flow-st em{font-style:normal;display:inline-grid;place-items:center;width:1.5rem;height:1.5rem;border-radius:50%;background:var(--green);color:#fff;font-size:.75rem;flex:none}
.flow-arr{font-style:normal;opacity:.5;font-weight:700}
@media (max-width:640px){.flow{flex-direction:column;align-items:stretch}.flow-arr{text-align:center;transform:rotate(90deg)}}
"""


def assets(chs):
    a = OUT / "assets"
    (a / "icons").mkdir(parents=True, exist_ok=True)
    (a / "codex").mkdir(parents=True, exist_ok=True)
    for f in ("coach-launch.css", "guidebook.css", "coach-launch-logo.png"):
        shutil.copyfile(GUIDE / f, a / f)
    # The latest Engine design (Pixie Dust Chat(TM), updated Dragon Fire Ads(TM)) is kept beside this script in codex/,
    # copied from Client Engine/Offer Matrix/magic-formula-visual/ (Matthew, 2026-12-05). It wins over the Guidebook's copy.
    for f in ("engine-codex.png", "engine-codex-full.png"):
        src = HERE / "codex" / f if (HERE / "codex" / f).exists() else GUIDE / "codex" / f
        if src.exists():
            shutil.copyfile(src, a / "codex" / f)
    for f in (ICON, "100kday-engine.svg"):
        shutil.copyfile(ICONS / f, a / "icons" / f)
    (a / "pixie.css").write_text(PIXIE_CSS, encoding="utf-8")
    js = (GUIDE / "guidebook.js").read_text(encoding="utf-8")
    for old, new in (("var ICONS = '../assets/icons/';", "var ICONS = 'assets/icons/';"),
                     ("'clg:", "'pdc:"),
                     ("Guidebook home", "Training home"),
                     ("else if (s.href) marks", "else if (false) marks"),
                     ("Search the guidebook", "Search the training")):
        assert old in js, old
        js = js.replace(old, new)
    (a / "guidebook.js").write_text(js, encoding="utf-8")
    by = {c["n"]: c for c in chs}
    groups = [{"name": "Start Building", "items": [
        {"slug": "launch-kit", "label": "The kit", "title": "Pixie Launch Kit", "num": "★", "status": "live"}]}]
    for pn, pname, rng in PARTS:
        items = []
        for n in rng:
            if n in by:
                items.append({"slug": by[n]["slug"], "label": f"Chapter {n}", "title": by[n]["title"], "num": str(n), "status": "live", "tool": "none"})
            else:
                items.append({"slug": f"soon-{n}", "label": f"Chapter {n}", "title": SOON.get(n, ""), "num": str(n), "status": "soon", "tool": "none"})
        groups.append({"name": f"Part {pn} · {pname}", "items": items})

    (a / "chapters.js").write_text("/* Built by build_training.py - never hand-edit. */\nwindow.CL_GUIDE = " +
                                   json.dumps({"title": TITLE, "groups": groups}, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")


def main():
    chs = sorted((parse(p) for p in SRC.glob("*.md")), key=lambda c: c["n"])
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.html"):
        old.unlink()
    assets(chs)
    for i, c in enumerate(chs):
        prev = chs[i - 1] if i else None
        nxt = chs[i + 1] if i + 1 < len(chs) else None
        (OUT / f"{c['slug']}.html").write_text(chapter_page(c, prev, nxt), encoding="utf-8")
    (OUT / "index.html").write_text(home_page(chs), encoding="utf-8")
    (OUT / "launch-kit.html").write_text(kit_page(), encoding="utf-8")

    leaks = [p.name for p in OUT.glob("*.html") if re.search(r"\[(MATTHEW|PARKED|VERIFY)", p.read_text(encoding="utf-8"))]
    print(f"Built {len(chs)} chapters + home + kit into {OUT}")
    print("Internal notes on a page:", leaks or "none")


if __name__ == "__main__":
    main()
