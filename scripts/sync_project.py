#!/usr/bin/env python3
"""Populate only explicitly marked shared metadata; leave technical content alone."""
import argparse
import html
import json
from pathlib import Path
import re
from urllib.parse import urlsplit, quote

ROOT = Path(__file__).resolve().parents[1]
PAGES = ('index.html', 'about.html', 'system-design.html', 'hardware.html',
         'software.html', 'experiments.html', 'results.html', 'final-project.html')
TEXT_FIELDS = ('title', 'student', 'university', 'programme', 'country', 'supervisor',
               'summary', 'bio', 'status')
LIST_FIELDS = ('topics', 'hardware', 'software')
URL_FIELDS = ('repository', 'demo', 'video', 'thesis', 'resume', 'hero_image')

def safe_link(value, *, local=False):
    if not value:
        return ''
    if not isinstance(value, str) or re.search(r'[\s\x00-\x1f<>\\]', value):
        raise ValueError(f'Invalid link: {value!r}')
    parsed = urlsplit(value)
    if parsed.scheme == 'https' and parsed.hostname and not parsed.username and not parsed.password:
        return quote(value, safe=":/?#[]@!$&'()*+,;=%-._~")
    if local and not parsed.scheme and not parsed.netloc and not parsed.query and not parsed.fragment:
        if re.fullmatch(r'(?:docs|images)/[A-Za-z0-9_./-]+', value) and all(part not in ('', '.', '..') for part in value.split('/')):
            return value
    raise ValueError(f'Use an HTTPS URL or an allowed local docs/images path: {value!r}')

def load_project(root):
    d = json.loads((root / 'project.json').read_text(encoding='utf-8'))
    if not isinstance(d, dict):
        raise ValueError('project.json must contain one object')
    for key in TEXT_FIELDS:
        if not isinstance(d.get(key, ''), str):
            raise ValueError(f'{key} must be a string')
        d[key] = d.get(key, '').strip()
    if any(not d[key] for key in ('title','student','university','summary')):
        raise ValueError('title, student, university and summary are required')
    if type(d.get('year')) is not int or not 2000 <= d['year'] <= 2100:
        raise ValueError('year must be an integer from 2000 to 2100')
    for key in LIST_FIELDS:
        if not isinstance(d.get(key), list) or not all(isinstance(s, str) for s in d[key]):
            raise ValueError(f'{key} must be a list of strings')
        d[key] = [s.strip() for s in d[key] if s.strip()]
    for key in URL_FIELDS:
        d[key] = safe_link(d.get(key, ''), local=key in ('hero_image','resume'))
        if d[key] and not d[key].startswith('https://') and not (root / d[key]).is_file():
            raise ValueError(f'{key}: local file does not exist: {d[key]}')
    team = d.setdefault('teammates', [])
    if not isinstance(team, list) or len(team)>9:
        raise ValueError('Provide up to nine teammates')
    if team:
        def check(value, limit):
            if not isinstance(value, str) or not value.strip() or len(value)>limit or '@' in value:
                raise ValueError('Use public names and contributions without email addresses')
            return value.strip()
        d['lead_contribution'] = check(d.get('lead_contribution'), 240)
        check(d['student'], 100)
        for person in team:
            if not isinstance(person,dict) or set(person)!={'name','contribution'}:
                raise ValueError('Each teammate needs only name and contribution')
            check(person['name'],100)
            check(person['contribution'],240)
    return d

def esc(v): return html.escape(str(v), quote=True)

def md(v):
    # Escape arbitrary metadata for Markdown, including tables and raw HTML.
    value = str(v).replace('\n',' ').replace('\r',' ')
    return re.sub(r'([\\`*_{}\[\]()#+.!|~-])', r'\\\1', html.escape(value, quote=False))

def href(url, body, cls='btn'):
    return f'<a class="{cls}" href="{esc(url)}" target="_blank" rel="noopener noreferrer">{esc(body)}</a>' if url else ''

def tags(items):
    return '<div class="tag-cloud">'+''.join(f'<span>{esc(s)}</span>' for s in items)+'</div>' if items else '<p>Not specified.</p>'

def cell(name, value): return f'<div><span>{esc(name)}</span><strong>{esc(value)}</strong></div>'

def block(text, key, content):
    start, end = f'<!-- iotcircle:{key}:start -->', f'<!-- iotcircle:{key}:end -->'
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start)>text.index(end):
        raise ValueError(f'Missing or duplicate marker {key}')
    return text[:text.index(start)+len(start)] + content + text[text.index(end):]

def generated(root):
    d = load_project(root)
    overview = f'\n# {md(d["title"])}\n\n> {md(d["summary"])}\n'
    if d['hero_image']: overview += f'\n![Project hero image](<{d["hero_image"]}>)\n'
    overview += '\n## Project at a Glance\n\n| Item | Details |\n|---|---|\n'
    for label,key in [('Student','student'),('University','university'),('Programme','programme'),('Country','country'),('Year','year'),('Supervisor','supervisor'),('Topics','topics'),('Hardware','hardware'),('Software','software'),('Status','status')]:
        v = d[key]
        overview += f'| {label} | {md(", ".join(v) if isinstance(v,list) else v)} |\n'
    links = '\n## See it in action\n'
    for label,key in [('Repository','repository'),('Live application','demo'),('Recorded demonstration','video'),('Thesis / report','thesis'),('Resume / CV','resume')]:
        links += f'- **{label}:** '+(f'[{label}](<{d[key]}>)' if d[key] else 'Not provided')+'\n'
    mapping = {'README.md': {'readme-overview':overview,'readme-links':links}}
    nav = href(d['repository'],'GitHub ↗','repo-button') or '<span class="repo-button">Repository not configured</span>'
    for page in PAGES:
        mapping[page] = {'repository-nav':nav}
    mapping['index.html'].update({'title':f'<h1>{esc(d["title"])}</h1>', 'summary':f'<p class="lead">{esc(d["summary"])}</p>',
        'student':cell('Student',d['student']), 'university':cell('University',d['university']),
        'programme':cell('Programme',d['programme']), 'year':cell('Year',d['year']),
        'repository-home':href(d['repository'],'Repository ↗','btn secondary'),
        'hero':f'<img class="project-hero-img" src="{esc(d["hero_image"])}" alt="Project hero image">' if d['hero_image'] else '<div class="placeholder large">Project hero image</div>'})
    mapping['about.html'].update({'bio':f'<p>{esc(d["bio"] or "Introduce yourself in the bio field of project.json.")}</p>',
        'student':cell('Name',d['student']), 'university':cell('University',d['university']),
        'programme':cell('Programme',d['programme']), 'country':cell('Country',d['country']),
        'topics':tags(d['topics']), 'resume':href(d['resume'],'View Resume ↗') or '<p>Resume / CV not provided (optional).</p>'})
    if d['teammates']:
        members = [(d['student'], d['lead_contribution'])] + [(t['name'], t['contribution']) for t in d['teammates']]
        credits = ''.join(cell(name,work) for name,work in members)
        for page in ('index.html','about.html'):
            mapping[page]['student'] = cell('Project lead',d['student']) + credits
        mapping['README.md']['readme-overview'] += '\n## Team contributions\n\n' + ''.join(
            f'- **{md(name)}** — {md(work)}\n' for name,work in members)
    mapping['hardware.html']['hardware']=tags(d['hardware'])
    mapping['software.html']['software']=tags(d['software'])
    mapping['final-project.html']['demo']=' '.join(filter(None,[href(d['video'],'Watch demo video ↗'),href(d['demo'],'Open live demo ↗')])) or '<div class="video-placeholder">Add a recorded video (video) or interactive application (demo) in project.json</div>'
    result={}
    for filename,regions in mapping.items():
        p=root/filename
        text=p.read_text(encoding='utf-8')
        for key,content in regions.items(): text=block(text,key,content)
        result[p]=text
    # Preserve manually curated citation metadata.
    citation=root/'CITATION.cff'
    marker='# Generated from project.json. Remove this line to manage the citation manually.'
    if not citation.exists() or citation.read_text(encoding='utf-8').startswith(marker):
        names=[d['student']]+[m['name'] for m in d['teammates']]
        quote_text=lambda v: json.dumps(v,ensure_ascii=False)
        lines=[marker,'cff-version: 1.2.0','message: "Please cite this project when using its materials."',
               'title: '+quote_text(d['title']),'authors:']
        lines.extend('  - name: '+quote_text(n) for n in names)
        if d['repository']:
            lines.append('repository-code: '+quote_text(d['repository']))
        result[citation]='\n'.join(lines)+'\n'
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true',help='Report stale generated content without writing')
    args=parser.parse_args()
    try:
        result=generated(ROOT)
        changed=[p for p,t in result.items() if not p.exists() or p.read_text(encoding='utf-8')!=t]
        if args.check:
            if changed: parser.exit(1,'Out of sync: '+', '.join(p.name for p in changed)+'\nRun python scripts/sync_project.py and commit the updated files.\n')
        else:
            for p in changed: p.write_text(result[p],encoding='utf-8')
        print(f'{len(changed)} file(s) '+('need updates' if args.check else 'updated')+'.')
    except (OSError,ValueError,TypeError) as e:
        parser.exit(1,f'Project metadata error: {e}\n')

if __name__=='__main__': main()
