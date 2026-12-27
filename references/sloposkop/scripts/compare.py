"""Read-only comparison of visible text candidates and source structure."""
import argparse,difflib,json,re,zipfile,posixpath
from collections import Counter
from pathlib import Path
import xml.etree.ElementTree as ET

def local(e):return e.tag.rsplit('}',1)[-1]
def xml(data):
    if re.search(br'<!ENTITY',data,re.I):raise ValueError('XML entities are not supported')
    return ET.fromstring(data)
def snap(file):
    ext=file.suffix.lower()
    result={}
    if ext=='.svg':
        doc=xml(file.read_bytes())
        result['canvas']=[doc.get(k) for k in ('viewBox','width','height')]
        for n,e in enumerate(doc.iter()):
            tag=local(e)
            if tag in ('svg','g','defs','tspan'):continue
            result[f'{n}/{tag}#{e.get("id","")}']=[dict(e.attrib),''.join(e.itertext())]
    elif ext=='.pptx':
        with zipfile.ZipFile(file) as z:
            if sum(v.file_size for v in z.infolist())>512*1024**2:raise ValueError('Too large to inspect')
            rel={e.get('Id'):e.get('Target') for e in xml(z.read('ppt/_rels/presentation.xml.rels'))}
            doc=xml(z.read('ppt/presentation.xml'))
            order=[rel[e.attrib['{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id']] for e in doc.iter() if local(e)=='sldId']
            result['order']=order
            for n,p in enumerate(order,1):
                name=posixpath.normpath(posixpath.join('ppt',p)).lstrip('/')
                slide=xml(z.read(name))
                result[f'{n}/objects']=[local(e) for e in slide.iter() if local(e) in ('pic','sp','graphicFrame','chart','tbl')]
                for j,shape in enumerate(e for e in slide.iter() if local(e) in ('sp','pic','graphicFrame')):
                    result[f'{n}/{j}']=[''.join(t.text or '' for t in a.iter() if local(t)=='t') for a in shape.iter() if local(a)=='p']
                    result[f'{n}/{j}/bounds']=[e.attrib for e in shape.iter() if local(e) in ('off','ext') and ('cx' in e.attrib or 'x' in e.attrib)]
            for p in z.namelist():
                if re.fullmatch(r'ppt/charts/chart\d+.xml',p):
                    result[p]=[t.text for t in xml(z.read(p)).iter() if local(t) in ('v','f')]
    elif ext=='.pdf':
        import fitz
        with fitz.open(file) as doc:
            for n,page in enumerate(doc,1):
                result[f'{n}/size']=list(page.rect)
                result[f'{n}/text']=page.get_text().splitlines()
    else:raise ValueError('Expected .svg, .pptx or .pdf')
    return result

def compare(a,b):
    if a.suffix.lower()!=b.suffix.lower():raise ValueError('Compare the same format')
    one,two=snap(a),snap(b)
    return [{'where':k,'before':one.get(k),'after':two.get(k)} for k in sorted(one.keys()|two.keys()) if one.get(k)!=two.get(k)]
if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('before',type=Path)
    cli.add_argument('after',type=Path)
    args=cli.parse_args()
    changes=compare(args.before,args.after)
    print(json.dumps(dict(differences=changes,limit='Source-level hints only. Render and verify task, visual output and interactions separately.'),ensure_ascii=False,indent=2))
