"""Build a static research website from site.json and Markdown notes."""
from pathlib import Path
from datetime import date
from html import escape
import json
import shutil
import re
import mistune

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'docs'
SITE = json.loads((ROOT / 'site.json').read_text(encoding='utf-8'))
md = mistune.create_markdown(escape=True, plugins=['math', 'table', 'strikethrough', 'footnotes'])
E = lambda value: escape(str(value), quote=True)
SHOW_PROJECTS = SITE.get('show_projects', False)
NAV = [('Home','index.html'),('Research','research.html')]+([('Projects','projects.html')] if SHOW_PROJECTS else [])+[('Notes','notes.html'),('CV','cv.html')]
MATH = r'''<script>window.MathJax = {tex:{inlineMath:[['\\(','\\)'],['$','$']],displayMath:[['$$','$$'],['\\[','\\]']],processEscapes:true},options:{skipHtmlTags:['script','noscript','style','textarea','pre','code']},chtml:{displayOverflow:'scroll'}};</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>'''

def link(url, label, **attrs):
    extra = ''.join(f' {key.rstrip("_").replace("_","-")}="{E(val)}"' for key,val in attrs.items())
    return f'<a href="{E(url)}"{extra}>{E(label)}</a>'

def links(items):
    return '<span class="links">'+' <span aria-hidden="true">/</span> '.join(link(i['url'],i['label']) for i in items)+'</span>'

def page(title, body, active, path, math=False):
    prefix = '../' * (len(Path(path).parts)-1)
    nav = ''.join(link(prefix+dest, name, **({'aria_current':'page'} if name==active else {})) for name,dest in NAV)
    doc = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{E(SITE['tagline'])}"><title>{E(title)} | {E(SITE['name'])}</title><link rel="stylesheet" href="{prefix}assets/style.css">{MATH if math else ''}</head>
<body><div class="wrap"><a class="skip" href="#main">Skip to content</a><header class="site-header">{'' if path=='index.html' else link(prefix+'index.html',SITE['name'],class_='brand')}<nav aria-label="Main navigation">{nav}</nav></header><main id="main">{body}</main></div></body></html>'''
    dest = OUT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(doc, encoding='utf-8')

def entries(items):
    if not items: return '<p class="empty">Coming soon.</p>'
    return ''.join(f'''<article class="entry"><h3>{link(item['url'],item['title']) if item.get('url') else E(item['title'])}</h3>{f'<div class="meta">{E(item["meta"])}</div>' if item.get('meta') else ''}<p>{E(item['description'])}</p>{links(item.get('links',[]))}</article>''' for item in items)

def section(title, body):
    return f'<section class="section"><h2>{E(title)}</h2>{body}</section>'

def note_list(notes, short=False):
    if not notes: return '<p class="empty">No notes yet.</p>'
    return '<ul class="note-list">'+''.join(f'<li>{link("notes/"+n["slug"]+".html",n["title"])}<time datetime="{n["date"].isoformat()}">{n["date"].strftime("%b %d" if short else "%b %d, %Y")}</time></li>' for n in notes)+'</ul>'

def read_notes():
    notes=[]
    for f in sorted((ROOT/'content'/'notes').glob('*.md'), reverse=True):
        match=re.fullmatch(r'(\d{4}-\d{2}-\d{2})-([a-z0-9-]+)',f.stem)
        if not match: raise ValueError(f'Use YYYY-MM-DD-slug.md: {f.name}')
        lines=f.read_text(encoding='utf-8').splitlines()
        if not lines or not lines[0].startswith('# '): raise ValueError(f'First line must be # Title: {f.name}')
        notes.append({'date':date.fromisoformat(match[1]),'slug':f.stem,'title':lines[0][2:].strip(),'body':'\n'.join(lines[1:])})
    return notes

def build():
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT/'assets',OUT/'assets')
    (OUT/'.nojekyll').touch()
    if not (OUT/'assets'/SITE['photo']).is_file(): raise FileNotFoundError('Profile photo not found in assets/')
    notes=read_notes()
    profile_links=SITE['links']+[{'url':'cv.html','label':'CV'}]
    hero=f'''<section class="hero"><div><h1>{E(SITE['name'])}</h1><p class="tagline">{E(SITE['tagline'])}</p><p class="bio">{E(SITE['bio'])}</p>{links(profile_links)}</div><img class="photo" src="assets/{E(SITE['photo'])}" alt="Profile photo of {E(SITE['name'])}" width="220" height="247"></section>'''
    R=SITE['research']
    home=hero+section('Research',entries(R['papers'][:3]))+(section('Selected Projects',entries(SITE['projects'][:3])) if SHOW_PROJECTS else '')+section('Notes',note_list(notes[:5],True)+'<p class="all">'+link('notes.html','All notes →')+'</p>')
    page('Home',home,'Home','index.html')
    page('Research','<h1 class="page-title">Research</h1><div class="article research-intro">'+md(R['intro'])+'</div>'+section('Papers',entries(R['papers']))+section('Talks',entries(R['talks'])),'Research','research.html',True)
    if SHOW_PROJECTS:
        page('Projects','<h1 class="page-title">Projects</h1>'+entries(SITE['projects']),'Projects','projects.html')
    page('Notes','<h1 class="page-title">Notes</h1><p class="page-intro">Ideas, mathematical derivations, paper readings, and experimental findings.</p>'+note_list(notes),'Notes','notes.html')
    for n in notes:
        article=f'''{link('../notes.html','← All notes',class_='back')}<article class="article"><h1 class="page-title">{E(n['title'])}</h1><div class="date"><time datetime="{n['date'].isoformat()}">{n['date'].strftime('%B %d, %Y')}</time></div>{md(n['body'])}</article>'''
        page(n['title'],article,'Notes','notes/'+n['slug']+'.html',True)
    pdf=OUT/'assets'/'cv.pdf'
    cv='<h1 class="page-title">Curriculum Vitae</h1>'
    if pdf.is_file():
        cv+='<p>'+link('assets/cv.pdf','Download CV (PDF)')+'</p><object class="cv-pdf" data="assets/cv.pdf" type="application/pdf"><p>'+link('assets/cv.pdf','Open CV (PDF)')+'</p></object>'
    else:
        cv+='<article class="article">'+md((ROOT/'content'/'cv.md').read_text(encoding='utf-8'))+'</article>'
    page('CV',cv,'CV','cv.html',True)
    print(f'Built {len(notes)+4+SHOW_PROJECTS} pages in {OUT}')

if __name__=='__main__': build()
