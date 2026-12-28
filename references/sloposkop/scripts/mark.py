"""Write a compact PNG or a self-contained HTML review of a PNG/JPEG. Original stays intact."""
import argparse,base64,html,json,math
from pathlib import Path
from string import Template

def check_notes(notes):
    if not isinstance(notes,list) or not 1<=len(notes)<=12:
        raise ValueError('Expected 1 to 12 annotations.')
    for n in notes:
        if not isinstance(n,dict):raise ValueError('Expected a note object.')
        for key in ('title','why','keep','test'):
            if not isinstance(n.get(key),str) or not n[key].strip():
                raise ValueError('Missing field '+key)
        if n.get('kind') not in ('issue','keep','question'):raise ValueError('Unknown kind')
        extra=n.get('also',[])
        if not isinstance(extra,list) or len(extra)>11: raise ValueError('Expected up to 11 related areas')
        for box in [n.get('box'),*extra]:
            if not isinstance(box,list) or len(box)!=4 or not all(type(v) in (float,int) and math.isfinite(v) and 0<=v<=100 for v in box):
                raise ValueError('Use x,y,width,height in percent')
            x,y,w,h=box
            if w==0 or h==0 or x+w>100 or y+h>100:raise ValueError('Box outside the image')
        if n.get('anchor','auto') not in ('auto','top','bottom','left','right','inside'):
            raise ValueError('Unknown marker position')

def badge(n,i):
    x,y,w,h=n['box']
    gaps={'top':y, 'bottom':100-y-h, 'left':x, 'right':100-x-w}
    side=n.get('anchor','auto')
    if side=='auto':
        # Move the label out of narrow text bands. Prefer vertical clearance.
        side='top' if y>=24 else 'bottom' if gaps['bottom']>=24 else max(gaps,key=gaps.get)
        if gaps[side]<15:side='inside'
    if side!='inside' and gaps[side]<1:raise ValueError('No space for marker on this side')
    style=('left:0;' if x+w/2<=50 else 'right:0;')+('top:0;' if y+h/2<=50 else 'bottom:0;')
    if side in ('top','bottom'):style=style.split(';')[0]+';'+('bottom' if side=='top' else 'top')+':calc(100% + 3px)'
    if side in ('left','right'):style=style.split(';')[1]+';'+('right' if side=='left' else 'left')+':calc(100% + 3px)'
    return f'<b style="{style}">{i}</b>'

def render(data,notes,lang='ru'):
    check_notes(notes)
    mime='png' if data.startswith(b'\x89PNG\r\n\x1a\n') else 'jpeg' if data.startswith(b'\xff\xd8\xff') else None
    if not mime:raise ValueError('PNG/JPEG input required')
    words=('Разбор','Проверить','Сохранить','Уточнить','Проверка','Скрыть метки','Исходный макет','К макету') if lang=='ru' else ('Review','Fix','Keep','Check','Test','Hide annotations','Original design','Back to design')
    pins=[];cards=[]
    for i,n in enumerate(notes,1):
        x,y,w,h=n['box']
        k=n['kind'];tag=words[1+('issue','keep','question').index(k)]
        title,why,keep,test=[html.escape(n[key],quote=True) for key in ('title','why','keep','test')]
        for j,(x,y,w,h) in enumerate([n['box'],*n.get('also',[])]):
            marker=badge(n,i) if j==0 else ''
            pins.append(f'<a href="#n{i}" aria-label="{i}. {title}" class="pin {k}" style="left:{x}%;top:{y}%;width:{w}%;height:{h}%">{marker}</a>')
        cards.append(f'<article class="{k}" id="n{i}" tabindex="-1"><small>{i:02} / {tag}</small><h2>{title}</h2><p>{why}</p><p><strong>{words[2]}</strong> · {keep}</p><p><strong>{words[4]}</strong> · {test}</p><a href="#top">{words[7]} ↑</a></article>')
    return Template('''<!doctype html><html lang="$lang"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>$name · Sloposkop</title>
<style>
*{box-sizing:border-box}body{margin:auto;max-width:1640px;padding:clamp(12px,3vw,48px);background:#f4f3ef;color:#202936;font:17px/1.5 system-ui,sans-serif}
main{display:grid;grid-template-columns:minmax(0,2fr) minmax(290px,1fr);gap:26px;align-items:start}
header{display:flex;align-items:center;justify-content:space-between;margin-bottom:20px;flex-wrap:wrap}
h1,h2,p{margin:0 0 .6em}h1{font-size:20px;margin:0}h2{font-size:1.16em}small{font-weight:750;color:var(--tone)}
label{display:flex;align-items:center;gap:8px;cursor:pointer;min-height:44px}input{width:20px;height:20px}
figure{margin:0;position:relative;box-shadow:0 2px 9px #10283412}img{width:100%;display:block}
article{overflow-wrap:anywhere;scroll-margin:20px;padding:20px;border-radius:12px;background:white;margin-bottom:12px;border-left:4px solid var(--tone)}
article:target,article:focus-visible,.pin:focus-visible{outline:3px solid #1854aa;outline-offset:3px}
a{color:#154698}.issue{--tone:#ab301b}.keep{--tone:#006444}.question{--tone:#5c4099}
.pin{position:absolute;box-shadow:inset 0 0 0 2px var(--tone),0 0 0 1px white;border-radius:3px}
.pin b{display:grid;place-items:center;position:absolute;color:white;border:2px solid white;min-width:28px;height:28px;border-radius:50%;background:var(--tone);font-size:14px}
body:has(#hide:checked) .pin{display:none}.pin:hover,.pin:focus-visible{background:#ffdf502f;z-index:2}
@media(min-width:861px){figure{max-width:100%}}
@media(max-width:860px){main{grid-template-columns:minmax(0,1fr);gap:16px}article{padding:15px}}
@media print{figure{position:relative;top:auto}main{display:block}article{break-inside:avoid}header label,article a{display:none}}
</style>
<header id="top"><h1>Sloposkop / $name</h1><label><input id="hide" type="checkbox">$hide</label></header>
<main><figure><img alt="$alt" src="data:image/$mime;base64,$image">$pins</figure><section>$cards</section></main></html>''').substitute(lang=lang,name=words[0],hide=words[5],alt=words[6],image=base64.b64encode(data).decode('ascii'),mime=mime,pins=''.join(pins),cards=''.join(cards))
def postcard(page,notes):
    """Optional offline output. Use an installed Playwright Chromium only."""
    from playwright.sync_api import sync_playwright
    import os
    with sync_playwright() as pw:
        from playwright.sync_api import Error
        chrome=os.environ.get("CHROME") or None
        try:
            browser=pw.chromium.launch(executable_path=chrome)
        except Error as exc:
            if chrome or 'Executable doesn' not in str(exc):raise
            cache=Path.home()/'.cache/ms-playwright'
            shells=sorted(cache.glob('chromium_headless_shell-*/chrome-headless-shell-linux*/chrome-headless-shell'))
            available=[p for p in shells if p.is_file() and os.access(p,os.X_OK)]
            if not available:raise SystemExit('Set CHROME to an installed Chromium executable or choose HTML.')
            browser=pw.chromium.launch(executable_path=str(available[-1]))
        try:
            tab=browser.new_page(viewport={'width':960,'height':768})
            tab.set_content(page)
            width=tab.evaluate('document.images[0].naturalWidth')
            if not width:raise ValueError('Unreadable image')
            tab.set_viewport_size({'width':min(1600,max(560,width)),'height':768})
            tab.add_style_tag(content="""
                body{padding:0;background:white;font-size:18px}
                main{display:block}header,article a,article p:not(:first-of-type){display:none}
                article{display:grid;grid-template-columns:auto 1fr;gap:4px 14px;
                border-radius:0;border-left:none;border-top:2px solid var(--tone);
                padding:16px 3%;margin:0;background:#f6f7fa}
                article h2,article p{margin:0;line-height:1.35}
                article p{grid-column:2}small{padding-top:3px}
            """)
            for idx,n in enumerate(notes):
                if 'short' in n:
                    label=n['short']
                    if not isinstance(label,str) or not label.strip():raise ValueError('Invalid short caption')
                    tab.locator('article').nth(idx).locator('p').first.evaluate('(el,s)=>el.textContent=s',label)
            if tab.evaluate('document.documentElement.scrollWidth>innerWidth'):raise ValueError('Move the marker inside the page')
            return tab.locator('main').screenshot(type='png')
        finally:
            browser.close()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('image','notes','output'):p.add_argument(key,type=Path)
    p.add_argument('--lang',choices=['ru','en'],default='ru')
    a=p.parse_args()
    fmt=a.output.suffix.lower()
    if fmt not in ('.html','.png'):p.error('Use a new .html or .png file')
    if a.output.exists():p.error('File exists')
    notes=json.loads(a.notes.read_text(encoding='utf8'))
    page=render(a.image.read_bytes(),notes,a.lang)
    if fmt=='.png':
        try: data=postcard(page,notes)
        except ImportError:p.error('PNG requires local Playwright and Chromium. HTML uses only Python.')
    else:data=page.encode('utf8')
    with a.output.open('xb') as out:out.write(data)
if __name__=='__main__':main()
