"""Generates the static Loopwise Labs site. Edit the content below, run `python3 build.py`, commit."""
import re
from html import escape
from pathlib import Path

DOMAIN = "loopwiselabs.app"
SITE = f"https://{DOMAIN}"
EMAIL = f"support@{DOMAIN}"
UPDATED = "26 November 2026"
ENTITY = ("Filip Ilić PR Agencija za računarsko programiranje Filip Code Kaona, "
          "registered in the Republic of Serbia, company ID (MB) 65422174, tax ID (PIB) 111454976")
SHORT_ENTITY = "Filip Code, Serbia · MB 65422174 · PIB 111454976"
KIT_URL = "https://filipster56.gumroad.com/l/vdkez"
KIT_PRICE = "$79"
CF_BEACON = "792daecac342490b94ee892968cf1024"    # Cloudflare Web Analytics token (public; cookieless)
GSC_VERIFY = None   # Google Search Console HTML-tag verification code (public)
MARKETPLACE = "https://marketplace.atlassian.com/search?query=Loopwise"  # per-app listing URLs once approved

ROOT = Path(__file__).parent
from guides import GUIDES as _GUIDES
import hashlib
CSS_V = hashlib.md5((ROOT / "style.css").read_bytes()).hexdigest()[:8]

# slug, name, product, one-liner, screenshot captions, Marketplace URL (None until approved)
APPS = [
    ("recurring-issues", "Recurring Issues", "Jira", "Create Jira issues on a schedule, in your time zone and your sprint, with no cron.",
     ["All recurring rules at a glance", "Plain schedules with a preview of the next runs", "New issues land in the active sprint"], None),
    ("epic-progress", "Epic Progress", "Jira", "See how far every epic really is: issues, story points and time, rolled up with sub-tasks.",
     ["Progress on every epic", "All epics of a project on one page", "Points and time, not just issue counts"], None),
    ("issue-templates", "Issue Templates", "Jira", "Create issues with all their sub-tasks from a template, with variables filled in.",
     ["One click, every sub-task", "Templates with variables", "Add sub-tasks to any issue"], None),
    ("sprint-capacity", "Sprint Capacity", "Jira", "See who is over or under capacity in a sprint, in hours or story points, with days off included.",
     ["Capacity vs. load for every person", "Hours or story points", "Spot overload before the sprint starts"], None),
    ("burndown", "Sprint Burndown & Burnup", "Jira", "Sprint burndown or burnup on your dashboard, by story points, issues or hours.",
     ["Burndown on your dashboard", "Per person or whole team", "Points, issues or hours"], None),
    ("cascading-select", "Cascading Select", "Jira", "A select field with up to six dependent levels, set up from a simple indented list.",
     ["Up to six dependent levels", "Options from an indented list", "Clean values everywhere"], None),
    ("qa-for-confluence", "Q&A", "Confluence", "Ask and answer questions inside Confluence, with search that finds answers, not just titles.",
     ["Search that finds answers", "Accepted answers and voting", "FAQ, tags and an Unanswered queue"], None),
    ("gantt", "Gantt Chart", "Jira", "A Gantt chart across projects: drag to reschedule, dependencies and milestones, and nothing ever gets deleted.",
     ["Your project on a timeline", "Drag to reschedule, saved at once", "Several projects in one plan"], None),
    ("capacity-planner", "Capacity Planner", "Jira", "See who has room and who is overloaded in the coming weeks, from Jira estimates, time off and holidays.",
     ["Load vs. capacity, week by week", "The issues behind every number", "Plan time for work not in Jira yet"], None),
    ("page-approval", "Page Approval", "Confluence", "Get pages approved by the right people, with approvals that expire when the page changes.",
     ["Approval status next to the author", "Approvals that expire when the page changes", "Every approval in a space, in one place"], None),
]
# Marketplace app IDs (from marketplace.atlassian.com/manage/apps/<id>). Add a slug to LIVE once that app
# is approved: its buttons then link straight to its listing instead of the Marketplace search.
MP_IDS = {"recurring-issues": 2150623549, "epic-progress": 2453250247, "issue-templates": 552040668,
          "sprint-capacity": 2833788023, "burndown": 3135809348, "cascading-select": 2817071446,
          "qa-for-confluence": 2222518940, "page-approval": 3569242819, "gantt": 582578591,
          "capacity-planner": 1453833724, "cost-tracker": 1075700653,
          "forums": 4182161342, "crm": 2705556149, "grid-field": 306477659, "roadmaps": 1162081715,
          "read-confirmations": 1782958018, "issue-export": 356714970, "confluence-export": 2336640684, "planning-poker": 3192212311, "markdown-confluence": 2336695363}
LIVE = {"qa-for-confluence", "epic-progress", "sprint-capacity", "burndown", "issue-templates", "page-approval", "cascading-select", "recurring-issues", "gantt", "capacity-planner", "cost-tracker",
        "forums", "crm", "grid-field", "roadmaps", "read-confirmations", "issue-export", "confluence-export", "planning-poker", "markdown-confluence"}
APPS = [a[:5] + (f"https://marketplace.atlassian.com/apps/{MP_IDS[a[0]]}" if a[0] in LIVE else a[5],) for a in APPS]
from new_apps import NEW_APPS
NEW_BY_SLUG = {n["slug"]: n for n in NEW_APPS}
APPS += [(n["slug"], n["short"], n["product"], n["tagline"] + ".", [h[2] for h in n["highlights"]], f"https://marketplace.atlassian.com/apps/{MP_IDS[n['slug']]}" if n["slug"] in LIVE else None) for n in NEW_APPS]
APP_BY_SLUG = {a[0]: a for a in APPS}
SOON = [a[0] for a in APPS if a[0] not in LIVE]   # not on the Marketplace yet: shown as "Coming soon"
OLD_NAMES = ["Recurring Issues for Jira", "Q&amp;A for Confluence", "Page Approval for Confluence", "Epic Progress for Jira",
             "Issue Templates for Jira", "Sprint Capacity for Jira", "Sprint Burndown &amp; Burnup for Jira", "Cascading Select for Jira",
             "Gantt Chart for Jira", "Capacity Planner for Jira"]
ALL_NAMES = OLD_NAMES + [escape(n["name"].replace("Loopwise ", "")) for n in NEW_APPS]
APP_LIST = ", ".join(f"<strong>{n}</strong>" for n in ALL_NAMES[:-1]) + f" and <strong>{ALL_NAMES[-1]}</strong>"

ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%23323ea8'/%3E"
        "%3Cpath d='M9 16a7 7 0 0 1 12-5' stroke='white' stroke-width='3' fill='none' stroke-linecap='round'/%3E"
        "%3Cpath d='M23 16a7 7 0 0 1-12 5' stroke='%23a5b4fc' stroke-width='3' fill='none' stroke-linecap='round'/%3E%3C/svg%3E")


def app_hero(slug, body):
    """App pages: logo, title, lead and buttons beside the first screenshot; more screenshots and the page text below."""
    _, name, product, short, captions, url = APP_BY_SLUG[slug]
    h1 = re.search(r"<h1>(.*?)</h1>", body, re.S).group(1)
    lead = re.search(r'<p class="lead">(.*?)</p>', body, re.S).group(1)
    rest = re.sub(r'^\s*<div class="pill">.*?</div>\s*<h1>.*?</h1>\s*<p class="lead">.*?</p>', "", body, count=1, flags=re.S)
    # Feature cards show the title on its own line, so drop the colon and capitalise the description.
    rest = re.sub(r'(<li><strong>[^<]*?):</strong>(\s*)([a-z])', lambda m: m.group(1) + '</strong>' + m.group(2) + m.group(3).upper(), rest)
    rest = re.sub(r'(<li><strong>[^<]*?):</strong>', r'\1</strong>', rest)
    soon = slug in SOON
    cta = (f'<span class="btn soon">Coming soon to the Marketplace</span><a class="btn ghost" href="mailto:{EMAIL}?subject={escape(name)}%20early%20access">Get early access</a>' if soon
           else f'<a class="btn" href="{url}">Get it on the Atlassian Marketplace</a><a class="btn ghost" href="/support/">Questions? Contact support</a>' if url
           else f'<a class="btn" href="{MARKETPLACE}">Find it on the Atlassian Marketplace</a><a class="btn ghost" href="/support/">Questions? Contact support</a>')
    shots = [(i, c) for i, c in enumerate(captions, 1) if (ROOT / f"assets/apps/{slug}/shot-{i}.jpg").exists()]
    first = (f'<div class="app-shot"><a href="/assets/apps/{slug}/shot-{shots[0][0]}.jpg"><img src="/assets/apps/{slug}/shot-{shots[0][0]}.jpg" alt="{escape(shots[0][1])}"></a></div>'
             if shots else "")
    gallery = "".join(
        f'<figure><a href="/assets/apps/{slug}/shot-{i}.jpg"><img src="/assets/apps/{slug}/shot-{i}.jpg" alt="{escape(c)}" loading="lazy"></a>'
        f'<figcaption>{escape(c)}</figcaption></figure>' for i, c in shots[1:])  # the first one is beside the title
    return f"""
<section class="app-hero">
  <div>
    <div class="head"><img class="app-logo" src="/assets/apps/{slug}/logo.png" alt="" width="64" height="64"><div><span class="pill">{product} Cloud app · Runs on Atlassian</span>{' <span class="pill soon">Coming soon</span>' if soon else ''}</div></div>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
    <div class="actions">{cta}</div>
  </div>
  {first}
</section>
{f'<div class="gallery two">{gallery}</div>' if len(shots) > 1 else ''}
<div class="prose">{rest}{guides_block(slug)}</div>
"""


def guides_block(slug):
    """Links from an app page to its how-to guides, so readers (and search engines) find them."""
    gs = [g for g in _GUIDES if (g["app"] == slug or slug in g.get("also", ())) and g["live"]]
    if not gs:
        return ""
    return "<h2>Guides</h2><ul>" + "".join(f'<li><a href="/blog/{g["slug"]}/">{escape(g["title"])}</a></li>' for g in gs) + "</ul>"


PAGES = []
TRACK_HEAD = ((f'<meta name="google-site-verification" content="{GSC_VERIFY}">\n' if GSC_VERIFY else "")
              + (f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\'{{"token": "{CF_BEACON}"}}\'></script>\n' if CF_BEACON else ""))


def page(path, title, description, body, extra_head=""):
    if path != "404.html":
        PAGES.append(path)
    slug = path.split("/")[0]
    wide = path in ("index.html", "services/index.html", "forge-starter-kit/index.html")
    if slug in APP_BY_SLUG:
        body = app_hero(slug, body)
        wide = True
    canonical = SITE + "/" + ("" if path in ("index.html", "404.html") else path.replace("index.html", ""))
    og_image = f"{SITE}/assets/apps/{slug}/shot-1.jpg" if slug in APP_BY_SLUG and (ROOT / f"assets/apps/{slug}/shot-1.jpg").exists() else f"{SITE}/assets/og.png"
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/style.css?v={CSS_V}">
<link rel="icon" href="{ICON}">
{extra_head}{TRACK_HEAD}</head>
<body>
<header><div class="wrap{' wide' if wide else ''}">
  <a class="logo" href="/"><img src="{ICON}" alt="" width="28" height="28">Loopwise Labs</a>
  <nav><a href="/#apps">Apps</a><a href="/services/">Custom apps</a><a href="/support/">Support</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a></nav>
</div></header>
<main><div class="wrap{' wide' if wide else ''}">
{body}
</div></main>
<footer><div class="wrap{' wide' if wide else ''}">
  <div class="foot-grid">
    <div><strong>Loopwise Labs</strong><p>Small, reliable apps for Jira and Confluence Cloud, built on Atlassian Forge.</p></div>
    <div><strong>Apps</strong><div class="foot-apps">{''.join(f'<a href="/{a[0]}/">{escape(a[1])}</a>' for a in APPS if a[0] in LIVE)}</div><a class="foot-all" href="/#apps">All {len(APPS)} apps →</a></div>
    <div><strong>Company</strong><a href="/services/">Custom apps</a><a href="/forge-starter-kit/">Forge Starter Kit</a><a href="/blog/">Blog</a><a href="/support/">Support</a><a href="/privacy/">Privacy policy</a><a href="/security/">Security</a><a href="/terms/">End user terms</a><a href="/dpa/">Data processing agreement</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
  </div>
  <p class="legal">© 2026 Loopwise Labs · {SHORT_ENTITY}</p>
</div></footer>
</body>
</html>
"""
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def shot(slug, n=1):
    return (ROOT / f"assets/apps/{slug}/shot-{n}.jpg").exists()


def live_cards():
    return "".join(f"""
  <a class="app-card" href="/{slug}/">
    {f'<div class="thumb"><img src="/assets/apps/{slug}/shot-1.jpg" alt="" loading="lazy"></div>' if shot(slug) else ''}
    <div class="body"><img src="/assets/apps/{slug}/logo.png" alt="" width="44" height="44" loading="lazy">
      <div><h3>{escape(name)}<span class="tag {prod.lower()}">{prod}</span></h3><p>{escape(short)}</p><span class="more">Learn more →</span></div></div>
  </a>""" for slug, name, prod, short, *_ in APPS if slug in LIVE)


def soon_cards():
    return "".join(f"""
  <a class="soon-card" href="/{slug}/"><img src="/assets/apps/{slug}/logo.png" alt="" width="40" height="40" loading="lazy">
    <div><strong>{escape(name)}<span class="tag {prod.lower()}">{prod}</span></strong><span>{escape(short)}</span></div></a>""" for slug, name, prod, short, *_ in APPS if slug in SOON)


COLLAGE = [s for s in ["gantt", "roadmaps", "capacity-planner", "cost-tracker"] if shot(s)][:3]
page("index.html", "Loopwise Labs | Apps for Jira and Confluence Cloud",
     "Small, reliable Atlassian Marketplace apps for Jira and Confluence Cloud: Gantt charts, capacity planning, cost tracking, Q&A, page approvals, PDF export and more.", f"""
<section class="home-hero">
  <div>
    <div class="pill">Built on Atlassian Forge · Runs on Atlassian</div>
    <h1>Small, reliable apps for Jira and Confluence.</h1>
    <p class="lead">Focused apps that take repetitive work off your team's plate. Each one does one job well, runs entirely on Atlassian's infrastructure and is free for up to 10 users.</p>
    <div class="actions"><a class="btn" href="#apps">Browse the apps</a><a class="btn ghost" href="/support/">Talk to us</a></div>
    <div class="hero-stats">
      <div><strong>{len(APPS)}</strong>apps</div>
      <div><strong>{len(LIVE)}</strong>on the Marketplace</div>
      <div><strong>Free</strong>up to 10 users</div>
    </div>
  </div>
  <div class="collage">{"".join(f'<img src="/assets/apps/{s}/shot-1.jpg" alt="">' for s in COLLAGE)}</div>
</section>

<section class="trust">
  <div><div class="ico">🛡️</div><strong>Runs on Atlassian</strong><span>Your data stays in your Atlassian site. No outside servers.</span></div>
  <div><div class="ico">🎁</div><strong>Free for small teams</strong><span>Every app is free for up to 10 users.</span></div>
  <div><div class="ico">🇪🇺</div><strong>GDPR ready</strong><span>Data processing agreement included, closed accounts removed automatically.</span></div>
  <div><div class="ico">💬</div><strong>Real support</strong><span>A developer answers, usually within 2 business days.</span></div>
</section>

<section id="apps">
  <h2>Available on the Marketplace</h2>
  <p class="section-lead">Install from the Atlassian Marketplace and try any app free for 30 days.</p>
  <div class="app-grid">{live_cards()}
  </div>
  <h2>Coming soon</h2>
  <p class="section-lead">In Atlassian's review now. Want one early? <a href="mailto:{EMAIL}">Email us</a> and we'll set you up.</p>
  <div class="soon-grid">{soon_cards()}
  </div>
</section>

<section class="cta-band">
  <h2>Need an app that doesn't exist yet?</h2>
  <p>We build custom Jira and Confluence apps on Atlassian Forge in one to two weeks, at a fixed price.</p>
  <div class="actions"><a class="btn" href="/services/">Custom apps</a><a class="btn ghost" href="mailto:{EMAIL}">Email {EMAIL}</a></div>
</section>
""")

page("cascading-select/index.html", "Jira Select List (Cascading) with More Than 2 Levels, up to 6 | Loopwise Labs",
     "Jira's Select List (cascading) custom field stops at two levels. Cascading Select for Jira adds a multi-level cascading select list with up to six dependent levels.", f"""
<div class="pill">Jira Cloud app</div>
<h1>Multi-level cascading select for Jira, up to six levels</h1>
<p class="lead">Jira's built-in <em>Select List (cascading)</em> custom field stops at two levels. <strong>Cascading Select for Jira</strong> adds a cascading select list that goes up to six, such as Region › Country › City.</p>
<ul class="features">
  <li><strong>Up to six dependent levels:</strong> each dropdown shows only the options under the one chosen above it, such as Region › Country › City or Product › Component › Area.</li>
  <li><strong>Set up in seconds:</strong> admins paste or type an indented list instead of clicking through option screens.</li>
  <li><strong>Named levels:</strong> label each dropdown, for example Region, Country and City.</li>
  <li><strong>Optional full path:</strong> require people to choose down to the last level.</li>
  <li><strong>Plain values:</strong> stored as text like <code>Europe › Germany › Berlin</code>, so they show up in exports, filters and dashboards.</li>
  <li><strong>Create, edit and transition screens</strong> in company-managed projects.</li>
</ul>
<h2 id="getting-started">Getting started</h2>
<ol>
  <li>Install the app from the Atlassian Marketplace.</li>
  <li>In <em>Settings → Work items → Fields</em>, create a field of type <em>Multi-level select (Loopwise)</em> and add it to your screens.</li>
  <li>Open the field's context and <em>Edit custom field config</em>, enter the option tree and save.</li>
</ol>
<h2>Why not the built-in cascading select?</h2>
<p>Jira's <em>Select List (cascading)</em> field has exactly two levels: a parent and a child. The usual workarounds for a third level are a second, separate select list (which doesn't depend on the first two, so "Germany › Paris" gets through) or combined options like "Europe – Germany" (the list grows with every pair). A multi-level field keeps every level dependent on the one above it, in one field.</p>
<h2>FAQ</h2>
<p><strong>How do I search?</strong> Use the full value, for example <code>Location = "Europe › Germany › Berlin"</code>, or several values with <code>in (…)</code>.</p>
<p><strong>Team-managed projects?</strong> Jira supports app fields in company-managed projects.</p>
<p><strong>What is stored?</strong> The option tree (the text you enter) and the chosen values. No personal data.</p>
<p>Questions? <a href="/support/">Contact support</a>.</p>
""")

page("sprint-capacity/index.html", "Sprint Capacity for Jira | Loopwise Labs",
     "Sprint capacity for Jira: hours or story points per person against their availability, with days off.", f"""
<div class="pill">Jira Cloud app</div>
<h1>Sprint Capacity for Jira</h1>
<p class="lead">Before the sprint starts, know who has too much and who has room.</p>
<ul class="features">
  <li><strong>Per person:</strong> capacity from the working days left in the sprint, minus days off, times hours (or points) per day.</li>
  <li><strong>Real load:</strong> each person's unfinished sprint work, by remaining estimate or story points.</li>
  <li><strong>Clear status:</strong> Has room, Good, Full or Over capacity, plus team totals and unassigned work.</li>
  <li><strong>Days off and part-timers:</strong> set days off per sprint and a different daily rate per person.</li>
  <li><strong>Plan ahead:</strong> works for the active sprint and future sprints, and you can add people who have no work yet.</li>
</ul>
<h2 id="getting-started">Getting started</h2>
<ol>
  <li>Install the app from the Atlassian Marketplace.</li>
  <li>Open a Scrum project and the <em>Sprint capacity</em> tab.</li>
  <li>Choose the board and sprint, enter days off, and click <em>Save and recalculate</em>.</li>
</ol>
<h2>FAQ</h2>
<p><strong>Which days count?</strong> Monday to Friday between today (or the sprint start) and the sprint end.</p>
<p><strong>What is stored?</strong> Daily rates and days off per person, with their Atlassian account ID. Closed accounts are removed automatically every week.</p>
<p>Questions? <a href="/support/">Contact support</a>.</p>
""")

page("burndown/index.html", "Jira Sprint Burndown & Burnup Chart Gadget for Dashboards | Loopwise Labs",
     "Put a sprint burndown or burnup chart on any Jira Cloud dashboard: story points, issue count or hours, for the whole team or per person, with an on-track or behind status.", f"""
<div class="pill">Jira Cloud app</div>
<h1>Sprint burndown and burnup chart for your Jira dashboard</h1>
<p class="lead"><strong>Sprint Burndown &amp; Burnup for Jira</strong> puts the sprint chart your team actually looks at right on the Jira dashboard, next to your other gadgets.</p>
<ul class="features">
  <li><strong>Burndown or burnup</strong> for the active sprint (follows the board) or any chosen sprint.</li>
  <li><strong>Your measure:</strong> story points, issue count or original estimate in hours.</li>
  <li><strong>Burndown per person:</strong> chart one person's work (or the unassigned work), or list done and remaining work for every assignee under the chart.</li>
  <li><strong>On track or behind:</strong> compares completed work with the guideline and shows days left.</li>
  <li><strong>Weekends skipped</strong> by default, so the guideline is realistic.</li>
  <li><strong>Stores nothing:</strong> the gadget reads Jira and shows totals; names come from Jira itself.</li>
</ul>
<h2 id="getting-started">Getting started</h2>
<ol>
  <li>Install the app from the Atlassian Marketplace.</li>
  <li>On a Jira dashboard click <em>Edit → Add gadget → Sprint Burndown &amp; Burnup</em>.</li>
  <li>Choose the board, measure, chart type and whose work to show, and save.</li>
</ol>
<h2>FAQ</h2>
<p><strong>Can I see the sprint burndown per person?</strong> Yes. In the gadget settings set <em>Whose work</em> to one person to chart only their work, or to <em>Unassigned work</em>. With <em>Everyone in the sprint</em>, a <em>Work per person</em> table under the chart shows done and remaining work and open issues for each assignee, by points, issues or original estimate hours. It uses each issue's current assignee.</p>
<p><strong>Jira already has a Sprint burndown gadget. Why this one?</strong> Use the built-in gadget if it covers you. This one adds burnup, a per-person view, a choice of story points, issue count or hours for each gadget, and an on-track or behind status.</p>
<p><strong>Issues added mid-sprint?</strong> The chart uses the sprint's current issues for the whole sprint.</p>
<p><strong>How is this different from the board's Burndown report?</strong> Jira's own report lives under <em>Board → Reports</em> and follows the board's estimation setting. This gadget sits on a dashboard, lets each gadget choose its own measure (points, issues or hours), shows burnup as well as burndown, and says whether the sprint is on track.</p>
<p><strong>Does it show an epic burndown?</strong> No, it charts sprints. For an epic, Jira's Scrum boards have an <em>Epic burndown</em> report, and <a href="/epic-progress/">Epic Progress</a> shows % complete for every epic at once. See <a href="/blog/jira-epic-burndown-burnup/">epic burndown and burnup in Jira</a>.</p>
<p>Questions? <a href="/support/">Contact support</a>.</p>
""")

page("gantt/index.html", "Gantt Chart for Jira | Loopwise Labs",
     "Gantt chart for Jira across projects: drag to reschedule with instant save and undo, dependency arrows, release milestones. Never deletes anything.", f"""
<div class="pill">Jira Cloud app</div>
<h1>Gantt Chart for Jira</h1>
<p class="lead">See every project, or several at once, on one timeline. Drag to reschedule. Nothing you didn't touch ever changes.</p>
<ul class="features">
  <li><strong>Hierarchy on the left:</strong> epics, stories and sub-tasks with expand and collapse, assignee, start and due.</li>
  <li><strong>Drag to move or resize:</strong> the new dates are saved to Jira at once, as you, with your permissions. Ctrl+Z undoes it. No save button to forget.</li>
  <li><strong>Dependencies:</strong> Blocks links drawn as arrows; a successor that starts before its predecessor ends turns red.</li>
  <li><strong>Milestones:</strong> release dates of your versions, a today line and weekend shading. Zoom by day, week, month or quarter.</li>
  <li><strong>Plans across projects:</strong> combine projects or any JQL into a saved plan, private or shared.</li>
  <li><strong>Safe by design:</strong> the app only ever changes the start and due date of an issue you drag. It never deletes issues, links or anything else, and stores no issue data.</li>
</ul>
<h2 id="getting-started">Getting started</h2>
<ol>
  <li>Install the app from the Atlassian Marketplace.</li>
  <li>Open a project and choose <em>Gantt</em> in the project navigation, or open <em>Apps → Gantt plans</em> to combine several projects.</li>
  <li>Drag bars to reschedule. Issues without dates are listed too: click on their row in the chart to schedule them.</li>
</ol>
<h2>FAQ</h2>
<p><strong>Which dates are used?</strong> Jira's <em>Start date</em> and <em>Due date</em> by default. You can pick any date fields in Settings. Issues without dates can use their sprint's dates.</p>
<p><strong>Why can't I move a bar?</strong> You need permission to edit the issue, and the date fields must be on the issue type's edit screen.</p>
<p><strong>How many issues?</strong> Up to 5,000 per chart; they load page by page, so the first rows appear right away.</p>
<p>Questions? <a href="/support/">Contact support</a>.</p>
""")

page("capacity-planner/index.html", "Capacity Planner for Jira | Loopwise Labs",
     "Team capacity planner for Jira: load vs. capacity per person and week from Jira estimates, time off and holidays. Read-only, no time tracking app needed.", f"""
<div class="pill">Jira Cloud app</div>
<h1>Capacity Planner for Jira</h1>
<p class="lead">See who has room and who is overloaded in the coming weeks, straight from your Jira estimates. No timesheets, no other app needed.</p>
<ul class="features">
  <li><strong>Week-by-week heat map:</strong> one row per person, one column per week, load against capacity, colored from "has room" to "over capacity". Team totals and unassigned work underneath.</li>
  <li><strong>The issues behind every number:</strong> click a cell to see which issues and planned time make up that week.</li>
  <li><strong>Real capacity:</strong> focus hours or story points per day, working weekdays, time off and public holidays.</li>
  <li><strong>Plan time:</strong> reserve part of someone's week for work that is not in Jira yet, such as "50% on discovery in March".</li>
  <li><strong>Teams across projects:</strong> all of a team's work, only some projects, or any JQL. Every project also gets a Capacity page that needs no setup.</li>
  <li><strong>Read-only:</strong> the app never changes your issues. It stores no issue data.</li>
</ul>
<h2 id="getting-started">Getting started</h2>
<ol>
  <li>Install the app from the Atlassian Marketplace.</li>
  <li>Open a project and choose <em>Capacity</em> in the project navigation, or open <em>Apps → Capacity planner</em> and create a team.</li>
  <li>Click a person to set their hours per day, working days and time off.</li>
</ol>
<h2>How load is calculated</h2>
<p>Each open issue's remaining estimate (or story points) is spread evenly over the person's working days between its start date and due date. When those are missing, the sprint's start and end are used. Only work from today on counts, so overdue work shows up as load this week. Issues with an estimate but no dates or sprint are listed under <em>No dates</em>.</p>
<h2>FAQ</h2>
<p><strong>Do I need Tempo or another time tracking app?</strong> No. Everything comes from Jira fields: remaining estimate, story points, start date, due date and sprints.</p>
<p><strong>Who can change capacity?</strong> Each person can change their own. The person who created a team can change it for its members.</p>
<p><strong>How many issues?</strong> Up to 5,000 per team view.</p>
<p>Questions? <a href="/support/">Contact support</a>.</p>
""")

page("issue-templates/index.html", "Issue Templates for Jira | Loopwise Labs",
     "Issue templates for Jira: create issues with sub-tasks or child issues from templates, with variables.", f"""
<div class="pill">Jira Cloud app</div>
<h1>Issue Templates for Jira</h1>
<p class="lead">Onboarding, releases, offboarding, audits: create the issue and every sub-task in one click, the same way every time.</p>
<ul class="features">
  <li><strong>Templates with sub-tasks:</strong> summary, description, issue type, priority, labels and a list of sub-tasks.</li>
  <li><strong>Variables:</strong> write <code>{{{{customer}}}}</code> or <code>{{{{contact}}}}</code> and people fill them in when they create the issue. <code>{{{{date}}}}</code>, <code>{{{{week}}}}</code>, <code>{{{{month}}}}</code> and <code>{{{{year}}}}</code> fill themselves in.</li>
  <li><strong>Add to an existing issue:</strong> "Add from template" in an issue's menu adds the template's sub-tasks, or child issues when it's an epic.</li>
  <li><strong>Per project or everywhere:</strong> make a template available in one project or in all of them.</li>
  <li><strong>Your permissions:</strong> issues are created as the person using the template, with their Jira permissions, and they are the reporter.</li>
  <li><strong>Admin control:</strong> optionally let only Jira admins create and edit templates.</li>
  <li><strong>No personal data stored:</strong> templates contain only the text you write.</li>
</ul>
<h2 id="getting-started">Getting started</h2>
<ol>
  <li>Install the app from the Atlassian Marketplace.</li>
  <li>Open <em>Apps → Issue templates</em>, go to <em>Templates</em> and click <em>New template</em>.</li>
  <li>Use it under <em>Create issue</em>, or from <em>••• → Add from template</em> on any issue.</li>
</ol>
<h2>FAQ</h2>
<p><strong>A field from my template was not set.</strong> If priority or labels are not on the project's create screen, the issue is created without them instead of failing.</p>
<p><strong>What happens if my subscription ends?</strong> Templates are kept, but new issues can't be created from them until the license is active again.</p>
<p>Questions? <a href="/support/">Contact support</a>.</p>
""")

page("epic-progress/index.html", "Jira Epic Progress: % Complete by Story Points and Time | Loopwise Labs",
     "See epic progress in Jira Cloud: % complete by issues, story points and time, rolled up from child issues and sub-tasks, for one epic or every epic in a project.", f"""
<div class="pill">Jira Cloud app</div>
<h1>Epic progress in Jira: % complete by issues, story points and time</h1>
<p class="lead">How far along is this epic, really? <strong>Epic Progress for Jira</strong> shows issues, story points and time in one place, without building a dashboard.</p>
<ul class="features">
  <li><strong>On every epic:</strong> a Progress panel with done, in progress and to do, story points done, and time logged, remaining and estimated.</li>
  <li><strong>Sub-tasks included:</strong> time tracking uses Jira's aggregate fields, so work logged on sub-tasks counts.</li>
  <li><strong>What needs attention:</strong> overdue, unassigned and unestimated issues are flagged.</li>
  <li><strong>Epic progress report for the whole project:</strong> all epics on one page with progress bars, points, time left and warnings, sorted by least progress or most work left.</li>
  <li><strong>Works for stories too:</strong> any issue with sub-tasks gets the same roll-up.</li>
  <li><strong>Stores nothing:</strong> the app only reads Jira, as the person viewing it, so everyone sees only what they already may see.</li>
</ul>
<h2 id="getting-started">Getting started</h2>
<ol>
  <li>Install the app from the Atlassian Marketplace.</li>
  <li>Open an epic and expand <em>Progress</em> on the right.</li>
  <li>For a project overview, open the <em>Epic progress</em> tab in the project.</li>
</ol>
<h2>FAQ</h2>
<p><strong>Isn't Jira's progress bar enough?</strong> The bar on an epic counts child issues, so nine tiny tasks done and one big story left looks 90% finished. This app also weighs progress by story points and time, includes sub-tasks, and lists every epic of a project on one page. More in <a href="/blog/jira-epic-progress-percentage/">epic % complete in Jira Cloud</a>.</p>
<p><strong>Is this an epic burndown chart?</strong> No. It shows where each epic stands now. For a chart over sprints, see <a href="/blog/jira-epic-burndown-burnup/">epic burndown and burnup in Jira</a>.</p>
<p><strong>Which story points field is used?</strong> The app finds "Story Points" and "Story point estimate" automatically, in company-managed and team-managed projects.</p>
<p><strong>How is time shown?</strong> In Jira's format with 8-hour days and 5-day weeks.</p>
<p><strong>What happens if my subscription ends?</strong> The panel and page show a notice until the license is active again. Nothing is stored, so there is nothing to clean up.</p>
<p>Questions? <a href="/support/">Contact support</a>.</p>
""")

page("page-approval/index.html", "Confluence Page Approval Workflow with Sign-off and Audit Trail | Loopwise Labs",
     "Page approval for Confluence Cloud: request approval, pick approvers, all or any rule, due dates, an audit trail per version, and approvals that expire when the page changes.", f"""
<div class="pill">Confluence Cloud app</div>
<h1>Confluence page approval with version-locked sign-off</h1>
<p class="lead"><strong>Page Approval for Confluence</strong>: know which version of a page was approved, by whom and when, and see at a glance when it changed afterwards.</p>
<ul class="features">
  <li><strong>Status next to the author:</strong> every page shows <em>Approval pending 1/2</em>, <em>Approved v5</em>, <em>Changes requested</em> or <em>Approval outdated</em> at the top.</li>
  <li><strong>Approvals that expire:</strong> when an approved page gets a new version it is marked <em>outdated</em>. If the page changes during review, earlier decisions are reset so nobody approves text they haven't seen.</li>
  <li><strong>Your rules:</strong> everyone must approve, or one approval is enough. Optional due dates with overdue markers.</li>
  <li><strong>Notifications without setup:</strong> approvers are @mentioned in a page comment, so Confluence notifies them as usual.</li>
  <li><strong>Audit trail:</strong> every request, decision and comment is kept with the page version it applied to.</li>
  <li><strong>Approvals page per space:</strong> Waiting for me, Pending, Approved, Changes requested and Outdated.</li>
  <li><strong>Space defaults:</strong> default approvers, default rule and approval managers who can cancel requests.</li>
  <li><strong>Native filtering:</strong> status labels such as <code>approval-approved</code> work in Confluence search, CQL and page lists.</li>
</ul>
<h2 id="getting-started">Getting started</h2>
<ol>
  <li>Install the app from the Atlassian Marketplace.</li>
  <li>Open a page and click <em>Request approval</em> next to the page author.</li>
  <li>Pick approvers and a rule, optionally a due date and a note, and send.</li>
  <li>Optional: space admins can set default approvers and managers under <em>Space settings → Page Approval</em>.</li>
  <li>Optional: add the <em>Approval status</em> macro to a page body.</li>
</ol>
<h2>FAQ</h2>
<p><strong>Doesn't Confluence have approvals built in?</strong> Confluence's page status (such as <em>Verified</em>) and comments can act as a lightweight approval, but nothing resets when the page changes, so you can't tell whether the approved text is still the current text. Here every decision is tied to a page version. See <a href="/blog/confluence-page-approval-workflow/">how to set up a Confluence approval workflow</a>.</p>
<p><strong>Is there a page approval macro?</strong> Yes. Add the <em>Approval status</em> macro to a page body to show its current approval status and version there, in addition to the status next to the author.</p>
<p><strong>Can it be used for formal sign-off?</strong> Yes. Each approval records who signed off, when, and on which page version, and the audit trail keeps every request and decision.</p>
<p><strong>Do approvers need edit permission?</strong> No. Anyone who can view the page and is named as approver can decide.</p>
<p><strong>What counts as a change?</strong> A new published version of the page. Comments, labels and the app's own updates do not count.</p>
<p><strong>What happens if my subscription ends?</strong> Statuses and history stay visible. New requests and decisions pause until the license is active again.</p>
<p>Questions? <a href="/support/">Contact support</a>.</p>
""")

page("qa-for-confluence/index.html", "Confluence Q&A: Questions and Answers Inside Confluence Cloud | Loopwise Labs",
     "Questions and answers in Confluence Cloud, built on real pages: a Questions for Confluence alternative with native search, permissions, accepted answers and voting.", f"""
<div class="pill">Confluence Cloud app</div>
<h1>Questions and answers inside Confluence</h1>
<p class="lead"><strong>Q&amp;A for Confluence</strong> keeps your team's questions and answers inside Confluence, where the knowledge already lives.</p>
<ul class="features">
  <li><strong>Search that finds answers:</strong> questions are real Confluence pages and answers are comments, so Confluence search covers both, not just titles.</li>
  <li><strong>Permissions you already have:</strong> each space's permissions decide who can see, ask and answer.</li>
  <li><strong>Notifications for free:</strong> watch a question and Confluence tells you about new answers.</li>
  <li><strong>Accepted answers and voting:</strong> the asker, or a space moderator, can accept the best answer.</li>
  <li><strong>FAQ view:</strong> solved questions in an order your moderators choose. No points or leaderboards.</li>
  <li><strong>Tags and an Unanswered queue</strong> so nothing gets lost.</li>
  <li><strong>Embed anywhere:</strong> add the Questions macro to any page, with an Ask button.</li>
  <li><strong>Your content stays yours:</strong> everything is ordinary Confluence content, so it stays if you uninstall.</li>
</ul>
<h2 id="getting-started">Getting started</h2>
<ol>
  <li>Install the app from the Atlassian Marketplace.</li>
  <li>In a space, open <em>Space apps → Questions</em> in the sidebar and click <em>Ask a question</em>.</li>
  <li>Optional: space admins can pick moderators under <em>Space settings → Q&amp;A</em>.</li>
  <li>Optional: add the <em>Questions (Q&amp;A)</em> macro to any page.</li>
</ol>
<h2>FAQ</h2>
<p><strong>Is this an alternative to Questions for Confluence?</strong> Yes. The difference is that questions and answers here are ordinary Confluence pages and comments, so Confluence search, permissions and notifications work on them as usual. See <a href="/blog/questions-for-confluence-alternative/">looking for a Questions for Confluence alternative?</a></p>
<p><strong>Can I build a Confluence FAQ with it?</strong> Yes. Solved questions appear in an FAQ view in the order your moderators choose, so the FAQ grows from real questions instead of being written once and forgotten. The Questions macro adds an Ask button to any page.</p>
<p><strong>Where are questions stored?</strong> As pages under a "Questions" page in the space, with answers as comments. Votes and the accepted answer are stored as page properties.</p>
<p><strong>A new question doesn't show in the FAQ yet.</strong> Confluence search can take a few seconds to index changes.</p>
<p><strong>What happens if my subscription ends?</strong> Everything stays readable in Confluence. Asking, answering and voting through the app pause until the license is active again.</p>
<p>Questions? <a href="/support/">Contact support</a>.</p>
""")

page("recurring-issues/index.html", "Recurring Issues for Jira | Loopwise Labs",
     "Create recurring Jira issues on a schedule, in each team's time zone.", f"""
<div class="pill">Jira Cloud app</div>
<h1>Recurring Issues for Jira</h1>
<p class="lead">Daily standups, weekly reports, monthly reviews. The issues appear on time, where your team works.</p>
<ul class="features">
  <li><strong>Plain schedules:</strong> every day, every weekday, chosen weekdays, every N weeks, or monthly (including the last day). No cron.</li>
  <li><strong>Correct time zones:</strong> each rule keeps its local time across daylight saving changes.</li>
  <li><strong>Sprint-aware:</strong> new issues go straight into the active sprint, on Scrum and team-managed boards.</li>
  <li><strong>Tidy:</strong> optionally close the previous unfinished copy when a new one is created.</li>
  <li><strong>Templates:</strong> <code>{{{{date}}}}</code>, <code>{{{{weekday}}}}</code>, <code>{{{{week}}}}</code>, <code>{{{{month}}}}</code>, <code>{{{{year}}}}</code> in titles and descriptions.</li>
  <li><strong>Safe:</strong> one catch-up issue after downtime, never a flood. Runs on Atlassian, so no data leaves Atlassian.</li>
</ul>
<h2 id="getting-started">Getting started</h2>
<ol>
  <li>Install the app from the Atlassian Marketplace.</li>
  <li>In Jira, open <em>Apps → Recurring issues</em> and click <em>New recurring issue</em>.</li>
  <li>Pick the project, issue type and schedule. The preview shows the next five runs. Save.</li>
  <li>Use <em>Run now</em> to create one immediately and check the result.</li>
</ol>
<h2>FAQ</h2>
<p><strong>Who is the reporter?</strong> The user who created the rule. If Jira doesn't allow setting the reporter, the issue is created without it instead of failing.</p>
<p><strong>The issue wasn't added to the sprint.</strong> The project needs a started sprint on a Scrum or team-managed board. The rule shows a warning when no active sprint is found.</p>
<p><strong>What happens if my subscription ends?</strong> Your rules are kept but no new issues are created until the license is active again.</p>
<p>Questions? <a href="/support/">Contact support</a>.</p>
""")

MAILTO = ("mailto:" + EMAIL + "?subject=Custom%20Atlassian%20app&body="
          "Hi%20Loopwise%20Labs%2C%0A%0AProduct%20(Jira%20or%20Confluence)%3A%20%0AWhat%20the%20app%20should%20do%3A%20%0A"
          "Who%20will%20use%20it%3A%20%0AWhen%20you%20need%20it%3A%20%0A%0AThanks!")

page("services/index.html", "Custom Jira and Confluence apps, built fast | Loopwise Labs",
     "Custom Atlassian Forge apps for Jira and Confluence Cloud: fixed price, delivered in one to two weeks, running entirely on Atlassian.", f"""
<section class="hero">
  <div class="pill">Custom apps · Jira &amp; Confluence Cloud · Atlassian Forge</div>
  <h1>The Jira or Confluence app your team needs, built in a week or two.</h1>
  <p class="lead">Can't find the right app on the Marketplace, or need something only your team does? We design, build and install a custom Forge app for you, at a fixed price agreed up front.</p>
  <div class="actions"><a class="btn" href="{MAILTO}">Describe your idea</a><a class="btn ghost" href="/#apps">See our apps</a></div>
</section>

<section class="trust">
  <div><strong>Fixed price</strong><span>A clear quote within one business day. No hourly surprises.</span></div>
  <div><strong>Fast</strong><span>Most apps are ready in one to two weeks.</span></div>
  <div><strong>Runs on Atlassian</strong><span>Built on Forge, so your data never leaves your Atlassian site.</span></div>
  <div><strong>Proven</strong><span>We build and maintain eight apps for Jira and Confluence.</span></div>
</section>

<h2>What we build</h2>
<div class="svc-grid">
  <div class="svc"><h3>Custom fields and screens</h3><p>Fields Jira doesn't have, such as multi-level selects, calculated values, validations and panels on the issue view.</p></div>
  <div class="svc"><h3>Reports and dashboard gadgets</h3><p>The numbers your team actually tracks: capacity, SLAs, budgets, progress across projects, as a page or a gadget.</p></div>
  <div class="svc"><h3>Automations and scheduled jobs</h3><p>Recurring work, clean-ups, escalations and sync between projects that Jira Automation can't handle or makes too costly.</p></div>
  <div class="svc"><h3>Confluence workflows</h3><p>Approvals, reviews, Q&amp;A, templates, macros and space pages that fit how your team writes and decides.</p></div>
  <div class="svc"><h3>Integrations</h3><p>Connect Jira or Confluence to your CRM, ERP, HR or monitoring tools, through Forge and your APIs.</p></div>
  <div class="svc"><h3>Moving to Cloud</h3><p>Rebuild Data Center scripts and plugins as Cloud apps so you can finish your migration.</p></div>
</div>

<h2>How it works</h2>
<ol class="steps">
  <li><strong>Tell us what you need.</strong> A short email or a 30-minute call is enough.</li>
  <li><strong>Get a fixed quote</strong> with scope, price and delivery date within one business day.</li>
  <li><strong>We build it</strong> and show you progress on your test site, so you can try it early.</li>
  <li><strong>We install it</strong> on your site, hand over the documentation and fix anything that comes up in the first 30 days.</li>
</ol>

<h2>Pricing</h2>
<div class="price-grid">
  <div class="price"><h3>Small app</h3><div class="amount">from $1,500</div><p>One focused feature: a field, a report, a gadget, a scheduled job or a Confluence macro.</p></div>
  <div class="price featured"><h3>Team app</h3><div class="amount">from $3,000</div><p>A complete tool with its own pages, settings and permissions, like the apps we publish.</p></div>
  <div class="price"><h3>Care plan</h3><div class="amount">$150 / month</div><p>Updates when Atlassian changes the platform, small changes and priority support.</p></div>
</div>
<p class="note">Prices in USD, excluding taxes. 50% when we start, 50% on delivery. Your final price is in the quote.</p>

<h2>FAQ</h2>
<div class="prose">
<p><strong>Who owns the app?</strong> You do. You get the source code, and the app can run under your own Atlassian developer account.</p>
<p><strong>Where is our data stored?</strong> Forge apps run on Atlassian's infrastructure. Unless an integration needs it, no data leaves your Atlassian site.</p>
<p><strong>Can you change one of your Marketplace apps for us?</strong> Yes. Tell us what you need and we'll tell you whether it fits the public app or needs a custom version.</p>
<p><strong>Which time zone are you in?</strong> Central European Time. We answer email within one business day.</p>
</div>

<section class="cta-band">
  <h2>Tell us what slows your team down</h2>
  <p>Describe the app in a few sentences. You'll get a fixed quote within one business day.</p>
  <a class="btn" href="{MAILTO}">Email {EMAIL}</a>
</section>
""")

KIT_CTA = (f'<a class="btn" href="{KIT_URL}">Get the kit for {KIT_PRICE}</a>' if KIT_URL else
           f'<a class="btn" href="mailto:{EMAIL}?subject=Forge%20Starter%20Kit">Get the kit for {KIT_PRICE}</a>')

page("forge-starter-kit/index.html", "Forge Starter Kit: from idea to Atlassian Marketplace in 7 days | Loopwise Labs",
     "Templates, tools and a step-by-step guide to build Jira and Confluence Forge apps and publish them on the Atlassian Marketplace in a week.", f"""
<section class="hero">
  <div class="pill">For developers · Atlassian Forge · Jira &amp; Confluence</div>
  <h1>Ship your first Atlassian Marketplace app in 7 days.</h1>
  <p class="lead">The templates, tools and playbook we used to publish eight Forge apps for Jira and Confluence. Skip the weeks of trial and error: licensing, GDPR reporting, the "Allow access" trap, listing forms, pricing and the reasons apps get rejected are all solved for you.</p>
  <div class="actions">{KIT_CTA}<a class="btn ghost" href="#inside">What's inside</a></div>
  <p class="note">One-time payment · Use it for unlimited apps · Free updates</p>
</section>

<section class="trust">
  <div><strong>Proven</strong><span>The exact process behind our eight Marketplace apps.</span></div>
  <div><strong>Ready to deploy</strong><span>Jira and Confluence templates that pass Forge lint and ship with tests.</span></div>
  <div><strong>Marketplace-ready</strong><span>Every listing field, privacy answer and keyword, in order.</span></div>
  <div><strong>Yours to keep</strong><span>Use the code in any number of your own apps.</span></div>
</section>

<h2 id="inside">What's inside</h2>
<div class="svc-grid">
  <div class="svc"><h3>12-page playbook (PDF)</h3><p>From Idea to Atlassian Marketplace in 7 Days: picking an idea that sells, building, testing, licensing, privacy, listing and launch.</p></div>
  <div class="svc"><h3>Jira app template</h3><p>Global page and issue panel with storage, license checks, a weekly GDPR report, an error boundary and unit tests.</p></div>
  <div class="svc"><h3>Confluence app template</h3><p>Space page and macro with the same patterns, ready to rename and extend.</p></div>
  <div class="svc"><h3>Opportunity finder</h3><p>Scans the Marketplace for "weak leaders": paid apps with many installs but low ratings or no recent releases.</p></div>
  <div class="svc"><h3>Listing kit</h3><p>Every form field in the order you meet it, with limits, the fixed category and keyword lists, and Privacy &amp; Security answers.</p></div>
  <div class="svc"><h3>Pricing and screenshot tools</h3><p>Set tiered prices for many apps through the API and crop screenshots to the 1840 x 900 highlight size.</p></div>
</div>

<h2>Traps this kit saves you from</h2>
<div class="prose">
<ul class="features">
  <li><strong>"Authentication Required" for every new customer:</strong> catching Forge's auth error hides the Allow access button. You never see it in development.</li>
  <li><strong>Blank screens:</strong> UI Kit renders between state updates. One missing value and the whole page is empty with nothing in the logs.</li>
  <li><strong>Custom fields that disappear:</strong> one invalid manifest change hides the field type and every field using it.</li>
  <li><strong>Scope surprises:</strong> the extra permissions Jira Agile and Confluence v2 really need, and which ones force a major version upgrade on every customer.</li>
  <li><strong>Marketplace rejections:</strong> empty support links, unsaved pricing, non-unique names, keywords that must come from a fixed list.</li>
</ul>
</div>

<h2>Who it's for</h2>
<div class="prose">
<p>Developers and small teams who know JavaScript and want a second income from the Atlassian Marketplace, consultants who build Forge apps for clients, and companies moving Data Center plugins to Cloud.</p>
</div>

<h2>FAQ</h2>
<div class="prose">
<p><strong>Do I need Forge experience?</strong> No. You need JavaScript and a free Atlassian developer site. The guide covers setup step by step.</p>
<p><strong>Can I use the code in commercial apps?</strong> Yes, in as many of your own apps as you like. You just can't resell the kit itself.</p>
<p><strong>What format is it?</strong> A ZIP with the PDF guide, two Forge projects, Python tools and Markdown docs. Works on macOS, Linux and Windows (the screenshot cropper is macOS only).</p>
<p><strong>What if Atlassian changes something?</strong> Updates are free. Download the latest version from your purchase link.</p>
<p><strong>Refunds?</strong> If the kit isn't useful to you, email us within 14 days for a full refund.</p>
</div>

<section class="cta-band">
  <h2>Start building today</h2>
  <p>{KIT_PRICE} once. Templates, tools and the full playbook.</p>
  {KIT_CTA}
</section>
""")

page("support/index.html", "Support | Loopwise Labs", "Get help with Loopwise Labs apps.", f"""
<h1>Support</h1>
<p class="lead">Email us and a developer will answer, usually within 2 business days.</p>
<div class="card">
  <h3><a href="mailto:{EMAIL}">{EMAIL}</a></h3>
  <p>To help us help you, please include your Atlassian site URL (e.g. <code>yourteam.atlassian.net</code>), the app name, what you expected, and what happened. A screenshot helps a lot.</p>
</div>
<p><strong>Support hours:</strong> Monday to Friday, 09:00 to 17:00 CET (UTC+1), except public holidays.</p>
<p>Security issue? Write to the same address with "SECURITY" in the subject.</p>
""")

page("security/index.html", "Security Policy | Loopwise Labs", "How Loopwise Labs keeps its Atlassian Marketplace apps secure, and how to report a vulnerability.", f"""
<div class="prose">
<h1>Security Policy</h1>
<p class="meta">Last updated: {UPDATED}</p>
<p>This policy describes how Loopwise Labs ({SHORT_ENTITY}) protects customers who use our Atlassian Marketplace apps, and how to report a security issue.</p>

<h2>Where our apps run</h2>
<ul>
  <li>All our apps are built on <strong>Atlassian Forge</strong> and run entirely on Atlassian's infrastructure ("Runs on Atlassian"). We operate no servers of our own.</li>
  <li>The apps make no calls to external services (no egress) and use no third-party integrations, API keys or secrets.</li>
  <li>Any data an app stores (for example settings or saved plans) is kept in Atlassian Forge storage, encrypted at rest by Atlassian, and is deleted by Atlassian when the app is uninstalled.</li>
  <li>Apps request only the Jira or Confluence permissions (scopes) they need. Where an app reads or changes content on a user's behalf, it does so as that user, so the product's own permissions apply.</li>
</ul>

<h2>Development practices</h2>
<ul>
  <li>Multi-factor authentication on all accounts used to build, deploy and publish the apps (Atlassian, source control, email).</li>
  <li>Workstations with full-disk encryption, automatic operating system updates, built-in malware protection and a password manager with unique passwords.</li>
  <li>Dependency (SCA) scanning with <code>npm audit</code> and <code>forge lint</code> before every production deploy; we follow the OWASP Top 10.</li>
  <li>We do not log credentials, tokens or unnecessary personal data. App logs stay within Atlassian.</li>
</ul>

<h2>Reporting a vulnerability</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> with the app name, a description and steps to reproduce. We acknowledge reports within 2 business days. Please give us reasonable time to fix the issue before disclosing it publicly.</p>

<h2>Fixing vulnerabilities</h2>
<p>We triage reports using CVSS and fix confirmed vulnerabilities within the timeframes of the <a href="https://developer.atlassian.com/platform/marketplace/security-bugfix-policy/">Atlassian Marketplace security bug-fix policy</a> for cloud apps: Critical within 10 days, High within 4 weeks, Medium within 12 weeks and Low within 25 weeks. Fixes reach customers automatically, because the apps are hosted by Atlassian.</p>

<h2>Security incidents</h2>
<p>We keep a written incident response plan based on Atlassian's guidelines: detect, triage within 24 hours, contain (for example by rolling back to the last safe version), notify Atlassian and affected customers without undue delay, fix, and review. Customers are informed through Atlassian's vulnerability notification process.</p>

<h2>Contact</h2>
<p>Security contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div>
""")

for n in NEW_APPS:
    title = n["name"].replace("Loopwise ", "")
    feats = "".join(f"\n  <li><strong>{f[0][0].upper() + f[0][1:]}:</strong> {f[1]}</li>" for f in n["features"])
    steps = "".join(f"\n  <li>{st}</li>" for st in n["steps"])
    faq = "".join(f"\n<p><strong>{escape(q)}</strong> {escape(a_)}</p>" for q, a_ in n["faq"])
    page(f"{n['slug']}/index.html", f"{escape(title)} | Loopwise Labs", escape(n["summary"]), f"""
<div class="pill">{n['product']} Cloud app</div>
<h1>{escape(title)}</h1>
<p class="lead">{escape(n['lead'])}</p>
<ul class="features">{feats}
</ul>
<h2 id="getting-started">Getting started</h2>
<ol>
  <li>Install the app from the Atlassian Marketplace (coming soon).</li>{steps}
</ol>
<h2>FAQ</h2>{faq}
<p>Questions, or want early access? <a href="/support/">Contact support</a>.</p>
""")

page("privacy/index.html", "Privacy Policy | Loopwise Labs", "How Loopwise Labs apps handle data.", f"""
<h1>Privacy Policy</h1>
<p class="meta">Last updated: {UPDATED}</p>
<p>This policy explains how {ENTITY}, operating under the brand Loopwise Labs ("Loopwise Labs", "we"), handles data in the Atlassian Marketplace apps {APP_LIST} (each an "App").</p>
<h2>1. Where the App runs</h2>
<p>The App is built on Atlassian Forge and runs entirely on Atlassian's infrastructure. It does not send data to servers operated by us or by any third party.</p>
<h2>2. What the Apps store</h2>
<p><strong>Recurring Issues for Jira</strong> stores in Atlassian Forge storage, for each recurring rule your users create:</p>
<ul>
  <li>summary and description templates;</li>
  <li>project ID, issue type ID, labels and schedule (time, time zone, dates);</li>
  <li>the Atlassian account ID of the user who created the rule and, if set, of the assignee;</li>
  <li>run status: the last created issue key, timestamps and the last error message.</li>
</ul>
<p><strong>Q&amp;A for Confluence</strong> creates ordinary Confluence content on behalf of your users (questions as pages, answers as comments, labels for tags and status). In addition it stores:</p>
<ul>
  <li>in page properties: the account IDs of users who voted and of the user who accepted an answer;</li>
  <li>in Atlassian Forge storage: per space, the account IDs of moderators and the FAQ order.</li>
</ul>
<p><strong>Page Approval for Confluence</strong> stores in page properties the approval status and history of each page: the account IDs of the requester and approvers, their decisions and comments, page versions, dates and an optional note. In Atlassian Forge storage it keeps per space the account IDs of default approvers and approval managers. It also adds status labels and posts comments that @mention approvers and requesters.</p>
<p><strong>Epic Progress for Jira</strong> stores no data. It reads issues as the viewing user to show progress and keeps nothing afterwards.</p>
<p><strong>Issue Templates for Jira</strong> stores in Atlassian Forge storage the templates your users write (names, texts, issue type, priority and label names, sub-task texts) and one setting. It stores no account IDs.</p>
<p><strong>Sprint Capacity for Jira</strong> stores in Atlassian Forge storage, per board and sprint, daily rates and days off per person together with their Atlassian account ID. It reads sprint issues to calculate totals and does not store issue content.</p>
<p><strong>Cascading Select for Jira</strong> stores the option tree an admin enters (in the field configuration and in Forge storage) and the chosen values as ordinary Jira field values. It stores no personal data.</p>
<p><strong>Sprint Burndown &amp; Burnup for Jira</strong> stores no data apart from the gadget settings Jira keeps for the dashboard (board, sprint, measure).</p>
<p><strong>Gantt Chart for Jira</strong> stores in Atlassian Forge storage the plans users save (name, chosen projects or JQL, display settings, and the Atlassian account ID of the plan's creator) and per-user view settings (zoom and collapsed rows) keyed by Atlassian account ID. Issue data is read from Jira in the user's browser when the chart is shown and is never stored. The only change the App makes in Jira is to the start and due dates of issues the user drags.</p>
<p><strong>Capacity Planner for Jira</strong> stores in Atlassian Forge storage the teams users create (name, the Atlassian account IDs of the creator and members, chosen projects or JQL, unit and public holidays), each person's capacity settings keyed by Atlassian account ID (hours or story points per day, working weekdays and time-off dates with an optional note), and planned allocations (person, label, dates and percentage). Issue data is read from Jira in the user's browser when the grid is shown and is never stored. The App does not change anything in Jira.</p>
{''.join(f'<p><strong>{escape(n["name"].replace("Loopwise ", ""))}</strong> {escape(n["privacy"])}</p>' if n["privacy"] else f'<p><strong>{escape(n["name"].replace("Loopwise ", ""))}</strong> stores no data. It reads content as the current user, in the browser, and keeps nothing afterwards.</p>' for n in NEW_APPS)}
<p>Apart from CRM for Jira, the Apps do not store names or email addresses. Apart from Atlassian account IDs, the only personal data is free text your users choose to enter (such as approval notes, comments and notes). CRM for Jira stores the contact details of the Customer's own customers that users enter (name, email, phone, job title and notes); the Customer decides what to enter and is responsible for having a lawful basis for it.</p>
<h2>3. What we can access</h2>
<p>We do not have access to your Jira or Confluence content or the Apps' stored data. The exception is function logs that Atlassian provides to app developers. These contain technical information (IDs, issue keys, error messages) and are used only to diagnose problems.</p>
<h2>4. Purpose and legal basis</h2>
<p>The data is processed only to provide the Apps' functionality, such as creating issues on the schedule you configure running questions and answers or approvals in your spaces (performance of a contract).</p>
<h2>5. Retention and deletion</h2>
<p>App data stays until it is deleted by your users or the App is uninstalled. After uninstall, Atlassian deletes the App's Forge storage under its own retention rules. Questions, answers and approval comments created by the Apps are your Confluence content and remain in your spaces until you delete them. Once a week each App asks Atlassian which stored accounts have been closed and removes those account IDs from its data.</p>
<h2>6. Sub-processors</h2>
<p>Atlassian (hosting via Forge). See the <a href="https://www.atlassian.com/legal/privacy-policy">Atlassian Privacy Policy</a>.</p>
<h2>7. Your rights</h2>
<p>Depending on your location (for example under the GDPR), you may have rights of access, correction, deletion and objection. Because the Apps store data only inside your Atlassian site, most requests can be fulfilled by deleting the relevant rules or content. Otherwise, contact us.</p>
<h2>8. Data Processing Agreement</h2>
<p>For customers subject to the GDPR, our <a href="/dpa/">Data Processing Agreement</a> applies automatically to the processing described above.</p>
<h2>9. This website</h2>
<p>loopwiselabs.app uses Cloudflare Web Analytics to count page views. It sets no cookies, does not track you across sites and does not collect personal data; it records only aggregate data such as the page, referring site, country and browser type. Purchases of the Forge Starter Kit are handled by Gumroad under its own privacy policy.</p>
<h2>10. Contact</h2>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
""")

page("dpa/index.html", "Data Processing Agreement | Loopwise Labs",
     "Data Processing Agreement for Loopwise Labs apps (GDPR Art. 28).", f"""
<h1>Data Processing Agreement</h1>
<p class="meta">Last updated: {UPDATED}</p>
<p>This Data Processing Agreement ("DPA") forms part of the <a href="/terms/">End User Terms</a> between the customer that installs the Atlassian Marketplace apps {APP_LIST} (each an "App") ("Customer", acting as controller) and {ENTITY}, operating under the brand Loopwise Labs ("Loopwise Labs", acting as processor). It applies automatically when the Customer installs the App and Loopwise Labs processes Customer Personal Data on the Customer's behalf. No signature is required.</p>

<h2>1. Definitions</h2>
<p>"GDPR" means Regulation (EU) 2016/679, and, where applicable, the UK GDPR and the Serbian Law on Personal Data Protection. "Customer Personal Data" means personal data processed by the App on behalf of the Customer. Terms such as "controller", "processor", "data subject", "personal data breach" and "processing" have the meanings given in the GDPR.</p>

<h2>2. Details of processing</h2>
<ul>
  <li><strong>Subject matter and purpose:</strong> Recurring Issues for Jira: creating Jira issues on schedules configured by the Customer's users. Q&amp;A for Confluence: creating and organising questions and answers as Confluence content. Page Approval for Confluence: recording approval requests and decisions on Confluence pages and notifying the people involved. The other Apps: providing the functions described on each App's page and in the <a href="/privacy/">Privacy Policy</a>.</li>
  <li><strong>Duration:</strong> while the App is installed, plus the deletion period in section 9.</li>
  <li><strong>Nature of processing:</strong> storage of configuration and metadata, and use of it to create, assign and transition Jira issues or to create Confluence pages, comments, labels and page properties.</li>
  <li><strong>Categories of data subjects:</strong> the Customer's Atlassian users who create rules, are set as assignees, vote, accept answers, are named moderators, request or decide approvals, are named default approvers or approval managers, or have days off and daily rates entered in Sprint Capacity or Capacity Planner, hourly rates entered in Cost &amp; Budget Tracker, confirm pages in Read Confirmations, like or moderate forum topics, vote in Planning Poker, or own records in CRM for Jira; and, for CRM for Jira, the people at the Customer's own customers whose contact details users enter.</li>
  <li><strong>Types of personal data:</strong> Atlassian account IDs, plus free-text notes and comments users enter (for example in Page Approval for Confluence and CRM for Jira), hourly rates in Cost &amp; Budget Tracker, and, for CRM for Jira only, the names, email addresses, phone numbers and job titles of customer contacts that users enter. No special categories of data are stored.</li>
</ul>

<h2>3. Processing on instructions</h2>
<p>Loopwise Labs processes Customer Personal Data only on the Customer's documented instructions, which are given through the App's configuration and these terms, unless required otherwise by law. Loopwise Labs will inform the Customer if it believes an instruction infringes data protection law.</p>

<h2>4. Confidentiality</h2>
<p>Anyone authorised by Loopwise Labs to process Customer Personal Data is bound by confidentiality.</p>

<h2>5. Security</h2>
<p>The App is built on Atlassian Forge and runs entirely on Atlassian's infrastructure. Data is stored in Atlassian-managed Forge storage, protected by Atlassian's security controls, and is not transferred to systems operated by Loopwise Labs or third parties. Loopwise Labs keeps access to production limited to what Atlassian exposes to developers (function logs, which contain no personal data beyond technical identifiers) and uses multi-factor authentication for its accounts.</p>

<h2>6. Sub-processors</h2>
<p>The Customer authorises Atlassian (Atlassian Pty Ltd and its affiliates) as sub-processor for hosting via Forge. Loopwise Labs will notify the Customer of any new sub-processor by updating this page at least 30 days in advance, giving the Customer the opportunity to object. Loopwise Labs remains responsible for its sub-processors' compliance.</p>

<h2>7. International transfers</h2>
<p>Customer Personal Data is stored by Atlassian under Atlassian's own data transfer mechanisms (including the EU Standard Contractual Clauses where applicable). Where Loopwise Labs itself accesses Customer Personal Data from the Republic of Serbia, the parties agree that the EU Standard Contractual Clauses (Module 2, controller to processor) are incorporated by reference.</p>

<h2>8. Assistance and data subject requests</h2>
<p>Loopwise Labs will assist the Customer, taking into account the nature of processing, with data subject requests, security, breach notification, data protection impact assessments and prior consultation. Because the Apps store data only inside the Customer's site, most requests can be fulfilled by the Customer deleting the relevant rules or content. Each week each App also removes account IDs of accounts that Atlassian reports as closed.</p>

<h2>9. Deletion</h2>
<p>When an App is uninstalled, its Forge storage is deleted by Atlassian under Atlassian's retention rules. Confluence content created through the Apps is the Customer's content and stays under the Customer's control. On request, Loopwise Labs will confirm deletion of any Customer Personal Data under its control.</p>

<h2>10. Personal data breaches</h2>
<p>Loopwise Labs will notify the Customer without undue delay, and in any case within 72 hours, after becoming aware of a personal data breach affecting Customer Personal Data, with the information reasonably available to it.</p>

<h2>11. Audits</h2>
<p>Loopwise Labs will make available the information necessary to demonstrate compliance with this DPA and will respond to reasonable written audit questionnaires once per year, or after a personal data breach.</p>

<h2>12. Order of precedence</h2>
<p>If this DPA conflicts with the End User Terms regarding the processing of Customer Personal Data, this DPA prevails.</p>

<h2>Contact</h2>
<p>Privacy and DPA questions: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
""")

page("terms/index.html", "End User Terms | Loopwise Labs", "Terms for using Loopwise Labs apps.", f"""
<h1>End User Terms</h1>
<p class="meta">Last updated: {UPDATED}</p>
<p>These terms are between {ENTITY}, operating under the brand Loopwise Labs ("Loopwise Labs", "we"), and the customer that installs the Atlassian Marketplace apps {APP_LIST} (each an "App") through the Atlassian Marketplace ("you").</p>
<ol>
  <li><strong>License.</strong> While your subscription is active, we grant you a non-exclusive, non-transferable right to use the App on the Atlassian sites for which you purchased it.</li>
  <li><strong>Purchases and billing.</strong> Purchases, trials, renewals and refunds are handled by Atlassian under the Atlassian Marketplace terms.</li>
  <li><strong>Acceptable use.</strong> You may not reverse-engineer the App, resell it, or use it to break the law or Atlassian's terms.</li>
  <li><strong>Your data.</strong> You keep all rights to your data. We process it only as described in our <a href="/privacy/">Privacy Policy</a>.</li>
  <li><strong>Support.</strong> We provide support by email at <a href="mailto:{EMAIL}">{EMAIL}</a> on a reasonable-effort basis, normally within 2 business days.</li>
  <li><strong>Changes.</strong> We may update the App. We will not materially reduce its core functionality during a paid subscription term without notice.</li>
  <li><strong>Warranty disclaimer.</strong> The App is provided "as is". We do not guarantee that it is error-free or uninterrupted. It runs on Atlassian infrastructure, which we do not control.</li>
  <li><strong>Limitation of liability.</strong> To the maximum extent permitted by law, our total liability is limited to the amount you paid for the App in the 12 months before the claim. We are not liable for indirect or consequential damages.</li>
  <li><strong>Termination.</strong> These terms end when your subscription ends or you uninstall the App. Sections 4, 7, 8 and 10 survive.</li>
  <li><strong>Governing law.</strong> These terms are governed by the laws of the Republic of Serbia, and the competent court in the Republic of Serbia has jurisdiction, unless mandatory consumer law says otherwise.</li>
</ol>
""")

# ---------- Blog ----------
POSTS = [
    ("forge-traps", "5 Forge traps the docs don't mention", "11 November 2026", "2026-11-11",
     "Five problems we hit while publishing eight Atlassian Forge apps, why they happen, and the exact fix for each."),
]


def kit_box():
    return f"""
<section class="cta-band">
  <h2>Skip the trial and error</h2>
  <p>The <strong>Forge Starter Kit</strong> has these fixes built in: Jira and Confluence templates, licensing, GDPR reporting, a Marketplace listing kit and a 12-page playbook. One payment, unlimited apps.</p>
  <div class="actions">{KIT_CTA}<a class="btn ghost" href="/forge-starter-kit/">See what's inside</a></div>
</section>"""


def post_head(slug, title, iso, desc):
    return ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"BlogPosting",'
            f'"headline":"{title}","datePublished":"{iso}","dateModified":"{iso}","description":"{desc}",'
            '"author":{"@type":"Organization","name":"Loopwise Labs"},'
            f'"mainEntityOfPage":"{SITE}/blog/{slug}/"' + '}</script>\n')


slug, title, date, iso, desc = POSTS[0]
page(f"blog/{slug}/index.html", f"{title} | Loopwise Labs", desc, f"""
<article class="prose post">
<p class="meta"><a href="/blog/">Blog</a> · {date} · 6 min read</p>
<h1>{escape(title)}</h1>
<p class="lead">We published eight Forge apps for Jira and Confluence this year. Most of the work went as the documentation describes. These five things did not, and each one cost us hours. None of them shows up in development, which is what makes them dangerous.</p>

<h2>1. Every new customer sees "Authentication Required"</h2>
<p>Most Forge resolvers are wrapped in a helper that catches errors and returns them to the UI as a friendly message. That is good practice, until a new user opens your app and it calls Jira with <code>asUser()</code>. Forge needs that user's consent, so the call throws <code>NEEDS_AUTHENTICATION_ERR</code>. If your helper catches it, the user gets an error message and <strong>no way to grant access</strong>.</p>
<p>You will never see this yourself: you granted access the first time you ran the app. Every customer will.</p>
<p><strong>Fix:</strong> re-throw that one error so Forge can show its own "Allow access" button.</p>
<pre><code>const handle = (fn) =&gt; async (req) =&gt; {{
  try {{
    return {{ ok: true, data: await fn(req) }};
  }} catch (e) {{
    if (e?.name === 'NEEDS_AUTHENTICATION_ERR') throw e; // let Forge ask for consent
    console.error(e);
    return {{ ok: false, error: e.message }};
  }}
}};</code></pre>
<p>Then test with a second browser profile or a colleague's account before you submit.</p>

<h2>2. A page that appears for a second and goes blank</h2>
<p>UI Kit (<code>render: native</code>) can render your component <em>between</em> two state updates. Code like this looks safe:</p>
<pre><code>setData(await invoke('getData'));
setSettings(await invoke('getSettings'));
// ...
return &lt;Text&gt;{{settings.mode}}&lt;/Text&gt;;</code></pre>
<p>But there is a render where <code>data</code> is set and <code>settings</code> is still <code>null</code>. <code>settings.mode</code> throws and the whole page disappears. There is nothing in <code>forge logs</code>, because the crash happened in the browser.</p>
<p><strong>Fix:</strong> render nothing until <em>every</em> piece of data for the screen has arrived, and wrap each screen in an error boundary so a bug shows a message instead of an empty page.</p>
<pre><code>if (!data || !settings) return &lt;Spinner /&gt;;</code></pre>

<h2>3. One manifest change hides your custom field, and every field of that type</h2>
<p>We added a <code>resolver</code> inside the <code>contextConfig</code> of a <code>jira:customFieldType</code>. <code>forge lint</code> passed and the deploy succeeded. Jira silently decided the module was invalid and <strong>hid the field type and every existing field created from it</strong>. No error anywhere: the fields were simply gone from issues and settings.</p>
<p>Removing the nested resolver and deploying again brought everything back.</p>
<p><strong>Fix:</strong> after any manifest change to a custom field type, open an existing field of that type and check it is still there. Two related surprises: the field's context configuration does not reliably reach the edit view (keep your own copy in Forge storage), and custom field types only work in <em>company-managed</em> projects.</p>

<h2>4. 401 "scope does not match" with the right scope</h2>
<p>Listing Jira Software boards with <code>read:board-scope:jira-software</code> returned 401. The missing piece was <code>read:project:jira</code>, which the boards endpoint also needs and the error never mentions. Fetching sprint issues through the Agile API wanted further granular scopes; a JQL search was simpler:</p>
<pre><code>await api.asApp().requestJira(route`/rest/api/3/search/jql`, {{
  method: 'POST',
  headers: {{ 'Content-Type': 'application/json' }},
  body: JSON.stringify({{ jql: `sprint = ${{sprintId}}`, fields: ['status'] }}),
}});</code></pre>
<p>Remember that adding a scope is a <strong>major version</strong>: every existing install has to approve the upgrade. Settle your scopes before you go public.</p>
<p>Bonus: if a screen shows only aggregates (counts, progress, totals) that reveal no content, <code>asApp()</code> avoids the consent screen entirely.</p>

<h2>5. "Automatic Rejection – Invalid Links"</h2>
<p>All our links loaded fine, and the app was still rejected within minutes. The cause was an <strong>empty "Support ticketing system" field</strong> in the listing: the automatic check counts an empty support link as an invalid one. A second one that cost us a day: pricing entered through the API still shows "pricing has not yet been set" until you open the pricing page and click <strong>Save</strong> once.</p>
<p><strong>Fix:</strong> fill every link field (support, documentation, terms), check that each returns HTTP 200, and save pricing in the UI before you submit.</p>

<h2>Bonus: the blank page right after a deploy</h2>
<p>Sometimes a page is blank right after <code>forge deploy</code>, with 404s in the browser console and no resolver calls in the logs. That is Forge still serving the new bundle, not your code. Deploy again or wait a few minutes before you start debugging.</p>

<h2>Summary</h2>
<ol>
  <li>Re-throw <code>NEEDS_AUTHENTICATION_ERR</code>.</li>
  <li>Render only when all data has arrived, and use an error boundary.</li>
  <li>Check that custom field types still exist after manifest changes.</li>
  <li>Add <code>read:project:jira</code> for boards, use JQL for sprint issues, and settle scopes before launch.</li>
  <li>Fill every listing link, including the support field, and save pricing in the UI.</li>
</ol>
</article>
{kit_box()}
""", post_head(slug, title, iso, desc))

# ---------- How-to guides (SEO) ----------
# Each guide is written for a search people already make. Set "live": True to publish it
# (it then appears on /blog/ and in the sitemap). Drafts are only built with PREVIEW_DRAFTS=1.
import os
from guides import GUIDES

PREVIEW = os.environ.get("PREVIEW_DRAFTS") == "1"


def app_cta(slug):
    _, name, product, short, _, url = APP_BY_SLUG[slug]
    href = url or MARKETPLACE
    return f"""
<section class="cta-band">
  <h2>{escape(name)} for {product}</h2>
  <p>{escape(short)} Free for up to 10 users, and it runs entirely on Atlassian.</p>
  <div class="actions">{f'<a class="btn" href="/{slug}/">Coming soon: see how it works</a><a class="btn ghost" href="mailto:{EMAIL}?subject={escape(name)}%20early%20access">Get early access</a>' if slug in SOON else f'<a class="btn" href="{href}">Get it on the Atlassian Marketplace</a><a class="btn ghost" href="/{slug}/">How it works</a>'}</div>
</section>"""


for g in GUIDES:
    if not (g["live"] or PREVIEW):
        continue
    page(f"blog/{g['slug']}/index.html", f"{g['title']} | Loopwise Labs", g["desc"], f"""
<article class="prose post">
<p class="meta"><a href="/blog/">Blog</a> · {g['date']} · {g['minutes']} min read</p>
<h1>{escape(g['title'])}</h1>
{g['body']}
</article>
{app_cta(g['app'])}
""", post_head(g["slug"], g["title"], g["iso"], g["desc"]))
    if g["live"]:
        POSTS.append((g["slug"], g["title"], g["date"], g["iso"], g["desc"]))

page("blog/index.html", "Blog | Loopwise Labs",
     "Notes from building and selling Atlassian Forge apps for Jira and Confluence.", f"""
<h1>Blog</h1>
<p class="lead">Notes from building and selling Atlassian Forge apps.</p>
{''.join(f'<div class="card"><p class="meta" style="margin:0 0 6px">{d}</p><h3 style="margin:0 0 6px"><a href="/blog/{sl}/">{escape(t)}</a></h3><p style="margin:0;color:var(--muted)">{escape(ds)}</p></div>' for sl, t, d, _, ds in POSTS)}
""")

# ---------- SEO files ----------
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}/{'' if x == 'index.html' else x.replace('index.html', '')}</loc></url>\n" for x in PAGES)
    + "</urlset>\n")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")

(ROOT / "CNAME").write_text(DOMAIN + "\n")
(ROOT / "404.html").write_text((ROOT / "index.html").read_text(encoding="utf-8"), encoding="utf-8")
print("built")
