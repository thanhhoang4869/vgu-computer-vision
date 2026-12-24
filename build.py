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
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="Computer Vision &amp; Perceptive AI assignment portfolio of Hoàng Như Thanh."><title>{e(title)} · CV &amp; Perceptive AI</title><script src="{prefix}theme.js"></script><link rel="stylesheet" href="{prefix}style.css"></head>
<body><a class="skip" href="#main">Skip to content</a><header class="top"><a class="university" href="{prefix}index.html"><span class="brand-mark" aria-hidden="true"></span><span>Vietnamese-German<br>University</span></a><nav class="section-nav" aria-label="Page sections"><a href="{prefix}index.html#assignments">Assignments</a><a href="{prefix}index.html#group">Project</a><a href="{prefix}index.html#team">Team</a></nav><button class="theme-toggle" type="button" aria-pressed="false" hidden><span class="theme-icon" aria-hidden="true"></span>Dark mode</button></header>{body}<footer><span>Hoàng Như Thanh · Vietnamese-German University</span><span>Computer Vision &amp; Perceptive AI · 2026–27</span></footer></body></html>'''

team_items = []
for i, member in enumerate(config.get('team', []), 1):
    name = member.get('name') or f'Team member {i}'
    landing_page = member.get('landing_page', '')
    parsed = urlparse(landing_page)
    if landing_page and (parsed.scheme != 'https' or not parsed.hostname or not parsed.hostname.endswith('.github.io')):
        raise ValueError('Team landing pages must use HTTPS GitHub Pages URLs')
    profile = (f'<a href="{e(landing_page, quote=True)}" aria-label="Course page for {e(name, quote=True)}">Course page</a>'
               if landing_page else '<span class="team-pending">Course page · To be added</span>')
    team_items.append(f'<li><strong>{e(name)}</strong><span>{e(parsed.hostname or "")}</span>{profile}</li>')
team = '<section id="team" class="team" aria-labelledby="team-title"><h2 id="team-title">Team members</h2><ul>' + ''.join(team_items) + '</ul></section>'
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
            links.append(f'<a class="resource" href="{e(url, quote=True)}" aria-label="{label} for {e(a['title'], quote=True)}">{label}</a>')
        elif key == 'results':
            links.append(f'<a class="resource" href="{ident.lower()}/index.html" aria-label="Results draft for {e(a['title'], quote=True)}">Results <span class="draft">Draft</span></a>')
        else:
            links.append(f'<span class="resource unavailable">{label} <span class="draft">Soon</span></span>')
    is_group = ident == 'Group'
    title = a['summary'] if is_group else a['title']
    description = '' if is_group else f'<p class="description">{e(a["summary"])}</p>'
    status = 'Project site' if is_group and a['links'].get('results') else 'Not submitted'
    status_class = 'status available' if status == 'Project site' else 'status'
    row = f'''<article class="assignment" aria-labelledby="title-{ident.lower()}"><div class="assignment-meta"><span class="number">{e(ident)}</span><p>{e(a['deadline'])}</p><p>{e(a['weight'])}</p><span class="{status_class}">{status}</span></div><div class="assignment-content"><h3 id="title-{ident.lower()}">{e(title)}</h3>{description}<div class="resources">{''.join(links)}</div></div></article>'''
    (group_cards if is_group else cards).append(row)
    requirements = ''.join(f'<li>{e(r)}</li>' for r in a['requirements'])
    body = f'''<main id="main" tabindex="-1" class="detail"><a class="back" href="../index.html">← All assignments</a><p class="eyebrow">{ident} / Assignment workspace</p><h1>{e(a['title'])}</h1><p class="lede">{e(a['summary'])}</p><div class="notice"><strong>Draft — results not yet published.</strong> This page is a submission scaffold. No experiments or measurements are reported yet.</div><section><h2>Submission plan</h2><p>{e(a['deadline'])} · {e(a['weight'])}</p><ul>{requirements}</ul></section><section><h2>Results &amp; comparison</h2><p>To be added after running the experiments: dataset and splits, implementation details, measured results, figures, comparisons, and limitations.</p></section><section><h2>Reproducibility &amp; resources</h2><p>The code repository, short PDF report, and presentation video will be linked from the landing page when available.</p></section><section><h2>AI Disclosure Statement</h2><p>AI assistance was used to create this website scaffold and summarise the assignment brief. No assignment experiments, measurements, or results have been generated for this page. This statement must be updated to describe the tools and assistance actually used in the completed submission.</p></section></main>'''
    if not (folder / 'index.html').exists():
        (folder / 'index.html').write_text(shell(a['title'], body, '../'))
body = f'''<main id="main" tabindex="-1">
<section class="hero" aria-labelledby="course-title">
  <div class="hero-copy"><h1 id="course-title">Computer Vision<span>&amp; Perceptive AI</span></h1>
    <div class="identity" role="group" aria-label="Student profile"><h2>{e(config['name'])}</h2><p><span class="student-id">{e(config['student_id'])}</span> · Vietnamese-German University</p><a class="profile-link" href="https://github.com/thanhhoang4869">@thanhhoang4869 on GitHub</a></div>
    <div class="contour-art" aria-hidden="true"></div>
  </div>
  <section class="playground" aria-labelledby="playground-title">
    <h2 id="playground-title">Vision Playground</h2><p class="playground-subtitle">Explore how an image becomes information.</p>
    <fieldset class="mode-options" disabled><legend class="sr-only">Image processing mode</legend>
      <label><input type="radio" name="mode" value="original"><span>Original</span></label>
      <label><input type="radio" name="mode" value="grayscale"><span>Grayscale</span></label>
      <label><input type="radio" name="mode" value="edges" checked><span>Edges</span></label>
    </fieldset>
    <figure class="demo-figure"><div class="comparison" style="--split:50%">
      <img id="sample-image" src="assets/vision-sample.webp" alt="Still life of green leaves in an ivory vase, a wooden cube, a blue sphere and a stone arch." width="1536" height="1024" fetchpriority="high">
      <canvas id="processed-image" width="720" height="480" aria-hidden="true" hidden></canvas><span class="comparison-divider" aria-hidden="true" hidden></span>
    </div><figcaption id="comparison-caption">Sample image · AI-generated still life</figcaption></figure>
    <div class="comparison-control"><label for="comparison-range">Compare views</label><output id="comparison-value" for="comparison-range">50% original</output><input id="comparison-range" type="range" min="0" max="100" value="50" aria-describedby="comparison-caption" disabled></div>
    <div class="demo-footer"><button type="button" id="reset-demo" disabled>Reset view</button><span>Processed in your browser</span></div>
    <p id="demo-status" class="demo-status" role="status">Loading the interactive preview…</p>
    <noscript><style>#demo-status{{display:none}}</style><p>Enable JavaScript to compare grayscale and edge detection. The original sample is shown above.</p></noscript>
  </section>
</section>
<section id="assignments" class="course-section" aria-labelledby="assignments-title"><h2 id="assignments-title">Individual assignments</h2><div class="assignment-list">{''.join(cards)}</div></section>
<section id="group" class="course-section" aria-labelledby="group-title"><h2 id="group-title">Group project</h2><div class="assignment-list">{''.join(group_cards)}</div><div class="leaf-art" aria-hidden="true"></div></section>
{team}
</main><script src="playground.js" defer></script>'''
(out / 'index.html').write_text(shell(config['name'], body))
(out / '.nojekyll').touch()
print('Built course index; existing result pages preserved.')
