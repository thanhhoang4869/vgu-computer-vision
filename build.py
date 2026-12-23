"""Build the static site using only Python's standard library."""
from pathlib import Path
import json
from html import escape as e
from urllib.parse import urlparse
ROOT = Path(__file__).parent
config = json.loads((ROOT / 'site.json').read_text())
out = ROOT / 'docs'
out.mkdir(exist_ok=True)

def shell(title, body, prefix=''):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="Computer Vision &amp; Perceptive AI assignment portfolio of Hoàng Như Thanh."><title>{e(title)} · CV &amp; Perceptive AI</title><link rel="stylesheet" href="{prefix}style.css"></head>
<body><a class="skip" href="#main">Skip to content</a><header class="top"><span>Vietnamese-German University</span><span>2026–27</span></header>{body}<footer><span>Hoàng Như Thanh · Vietnamese-German University</span><span>Computer Vision &amp; Perceptive AI · 2026–27</span></footer></body></html>'''

photo = config.get('profile_image', '')
portrait = (f'<img class="avatar profile-photo" src="{e(photo, quote=True)}" alt="Hoàng Như Thanh" width="144" height="144">'
            if photo and (out / photo).is_file() else '<div class="avatar" aria-hidden="true">HT</div>')
team_items = []
for i, member in enumerate(config.get('team', []), 1):
    name = member.get('name') or f'Team member {i}'
    landing_page = member.get('landing_page', '')
    parsed = urlparse(landing_page)
    if landing_page and (parsed.scheme != 'https' or not parsed.hostname or not parsed.hostname.endswith('.github.io')):
        raise ValueError('Team landing pages must use HTTPS GitHub Pages URLs')
    profile = (f'<a href="{e(landing_page, quote=True)}" aria-label="Visit {e(name, quote=True)}’s course page">Course page <span aria-hidden="true">↗</span></a>'
               if landing_page else '<span class="team-pending">Course page · To be added</span>')
    team_items.append(f'<li><strong>{e(name)}</strong><span>{e(parsed.hostname or "")}</span>{profile}</li>')
team = '<section id="team" class="team"><h2>Team members</h2><div class="team-head" aria-hidden="true"><span>Member</span><span>Website</span><span>Link</span></div><ul>' + ''.join(team_items) + '</ul></section>'
cards = []
group_cards = []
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
    is_group = ident == 'Group'
    title = a['summary'] if is_group else a['title']
    description = '' if is_group else f'<p class="description">{e(a["summary"])}</p>'
    status = 'Project site' if is_group and a['links'].get('results') else 'Not submitted'
    status_class = 'status available' if status == 'Project site' else 'status'
    row = f'''<article class="assignment"><div class="assignment-meta"><span class="number">{e(ident)}</span><p>{e(a['deadline'])}</p><p>{e(a['weight'])}</p><span class="{status_class}">{status}</span></div><div class="assignment-content"><h3>{e(title)}</h3>{description}<div class="resources">{''.join(links)}</div></div></article>'''
    (group_cards if is_group else cards).append(row)
    requirements = ''.join(f'<li>{e(r)}</li>' for r in a['requirements'])
    body = f'''<main id="main" class="detail"><a class="back" href="../index.html">← All assignments</a><p class="eyebrow">{ident} / Assignment workspace</p><h1>{e(a['title'])}</h1><p class="lede">{e(a['summary'])}</p><div class="notice"><strong>Draft — results not yet published.</strong> This page is a submission scaffold. No experiments or measurements are reported yet.</div><section><h2>Submission plan</h2><p>{e(a['deadline'])} · {e(a['weight'])}</p><ul>{requirements}</ul></section><section><h2>Results &amp; comparison</h2><p>To be added after running the experiments: dataset and splits, implementation details, measured results, figures, comparisons, and limitations.</p></section><section><h2>Reproducibility &amp; resources</h2><p>The code repository, short PDF report, and presentation video will be linked from the landing page when available.</p></section><section><h2>AI Disclosure Statement</h2><p>AI assistance was used to create this website scaffold and summarise the assignment brief. No assignment experiments, measurements, or results have been generated for this page. This statement must be updated to describe the tools and assistance actually used in the completed submission.</p></section></main>'''
    if not (folder / 'index.html').exists():
        (folder / 'index.html').write_text(shell(a['title'], body, '../'))
body = f'''<main id="main">
<section class="hero">
  <div class="hero-copy"><h1>Computer Vision<br>&amp; <span>Perceptive AI</span></h1>
    <nav class="section-nav" aria-label="Page sections"><a href="#assignments">Assignments</a><a href="#group">Group project</a><a href="#team">Team</a></nav>
  </div>
  <aside class="identity" aria-label="Student profile">
    <div class="profile-heading">{portrait}<h2>{e(config['name'])}</h2></div>
    <dl><div><dt>Student ID</dt><dd>{e(config['student_id'])}</dd></div><div><dt>University</dt><dd>Vietnamese-German University</dd></div></dl>
    <a class="profile-link" href="https://github.com/thanhhoang4869"><span>GitHub</span><span>@thanhhoang4869</span></a>
  </aside>
</section>
<section id="assignments" class="course-section"><h2>Individual assignments</h2><div class="assignment-list">{''.join(cards)}</div></section>
<section id="group" class="course-section"><h2>Group project</h2><div class="assignment-list">{''.join(group_cards)}</div></section>
{team}
</main>'''
(out / 'index.html').write_text(shell(config['name'], body))
(out / '.nojekyll').touch()
print('Built course index; existing result pages preserved.')
