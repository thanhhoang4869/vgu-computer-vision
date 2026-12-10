"""Build the static site using only Python's standard library."""
from pathlib import Path
import json
from html import escape as e
ROOT = Path(__file__).parent
config = json.loads((ROOT / 'site.json').read_text())
out = ROOT / 'docs'
out.mkdir(exist_ok=True)

def shell(title, body, prefix=''):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="Computer Vision &amp; Perceptive AI assignment portfolio of Hoang Nhu Thanh."><title>{e(title)} · CV &amp; Perceptive AI</title><link rel="stylesheet" href="{prefix}style.css"></head>
<body><a class="skip" href="#main">Skip to content</a><header class="top"><a href="https://github.com/thanhhoang4869">GitHub ↗</a></header>{body}<footer><span>Hoang Nhu Thanh · Vietnamese-German University</span><span>Computer Vision &amp; Perceptive AI · 2026–27</span></footer></body></html>'''

photo = config.get('profile_image', '')
portrait = (f'<img class="avatar profile-photo" src="{e(photo, quote=True)}" alt="Hoang Nhu Thanh" width="144" height="144">'
            if photo and (out / photo).is_file() else '<div class="avatar" aria-hidden="true">HT</div>')
team_items = []
for i, member in enumerate(config.get('team', []), 1):
    name = member.get('name') or f'Team member {i}'
    github = member.get('github', '')
    if github and not github.startswith('https://github.com/'):
        raise ValueError('Team links must be GitHub profile URLs')
    profile = (f'<a href="{e(github, quote=True)}">{e(github.removeprefix("https://github.com/"))}</a>'
               if github else '<span class="team-pending">GitHub · To be added</span>')
    team_items.append(f'<li><span class="team-number">0{i}</span><div><strong>{e(name)}</strong>{profile}</div></li>')
team = '<section class="team"><h4>Team members</h4><ul>' + ''.join(team_items) + '</ul></section>'
cards = []
for a in config['assignments']:
    ident = a['id']
    folder = out / ident.lower()
    folder.mkdir(exist_ok=True)
    links = []
    for label, key in [('Results', 'results'), ('PDF report', 'pdf'), ('Code', 'code'), ('Video', 'video')]:
        url = a['links'].get(key)
        if url:
            if not (url.startswith('https://') or (not ':' in url and not url.startswith('//'))):
                raise ValueError('Use HTTPS or relative URLs')
            links.append(f'<a class="resource" href="{e(url, quote=True)}">{label} <span aria-hidden="true">↗</span></a>')
        elif key == 'results':
            links.append(f'<a class="resource" href="{ident.lower()}/index.html">Results <span class="draft">Draft</span></a>')
        else:
            links.append(f'<span class="resource unavailable">{label} <span class="draft">Soon</span></span>')
    description = f'<p class="description">{e(a["summary"])}</p>' if a["summary"] else ""
    team_section = team if ident == "Group" else ""
    cards.append(f'''<article class="card"><div class="card-top"><span class="number">{ident}</span><span class="status">Not submitted</span></div><h3>{e(a['title'])}</h3>{description}<div class="meta"><span>{e(a['deadline'])}</span><span>{e(a['weight'])}</span></div><div class="resources">{''.join(links)}</div>{team_section}</article>''')
    requirements = ''.join(f'<li>{e(r)}</li>' for r in a['requirements'])
    body = f'''<main id="main" class="detail"><a class="back" href="../index.html">← All assignments</a><p class="eyebrow">{ident} / Assignment workspace</p><h1>{e(a['title'])}</h1><p class="lede">{e(a['summary'])}</p><div class="notice"><strong>Draft — results not yet published.</strong> This page is a submission scaffold. No experiments or measurements are reported yet.</div><section><h2>Submission plan</h2><p>{e(a['deadline'])} · {e(a['weight'])}</p><ul>{requirements}</ul></section><section><h2>Results &amp; comparison</h2><p>To be added after running the experiments: dataset and splits, implementation details, measured results, figures, comparisons, and limitations.</p></section><section><h2>Reproducibility &amp; resources</h2><p>The code repository, short PDF report, and presentation video will be linked from the landing page when available.</p></section><section><h2>AI Disclosure Statement</h2><p>AI assistance was used to create this website scaffold and summarise the assignment brief. No assignment experiments, measurements, or results have been generated for this page. This statement must be updated to describe the tools and assistance actually used in the completed submission.</p></section></main>'''
    if not (folder / 'index.html').exists():
        (folder / 'index.html').write_text(shell(a['title'], body, '../'))
body = f'''<main id="main"><section class="hero"><div><p class="eyebrow"><span class="dot"></span> 2026–27</p><h1>Computer Vision<br>&amp; <span>Perceptive AI.</span></h1><a class="primary" href="#assignments">Explore assignments <span aria-hidden="true">↓</span></a></div><aside class="identity">{portrait}<h2>{e(config['name'])}</h2><dl><div><dt>Student ID</dt><dd>{e(config['student_id'])}</dd></div><div><dt>University</dt><dd>Vietnamese-German University</dd></div></dl></aside></section><section id="assignments"><div class="section-heading"><div><h2>Assignments<span class="count">05</span></h2></div></div><div class="deadline-note"><span aria-hidden="true">◷</span> All individual deadlines are at <strong>23:59 Vietnam time (UTC+7)</strong>.</div><div class="grid">{''.join(cards)}</div></section></main>'''
(out / 'index.html').write_text(shell('Hoang Nhu Thanh', body))
(out / '.nojekyll').touch()
print('Built landing page and five assignment scaffolds in docs/')
