import os, json, re, sys, pathlib, collections
OUT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from src_generics import GEN
from src_bashir import BASHIR
from src_mono import MONO
import glob as _glob, importlib as _il
_HERE = pathlib.Path(__file__).resolve().parent
_BATCH = sorted(_glob.glob(str(_HERE/'mono_b*.py')))
for _f in _BATCH: MONO += '\n' + _il.import_module(pathlib.Path(_f).stem).EN
# extra data packs: src_x*.py may define GEN, PROD, VAR, PAIRS, PAIRS_AR, CLS_AR
_XM = [_il.import_module(pathlib.Path(_f).stem) for _f in sorted(_glob.glob(str(_HERE/'src_x*.py')))]
def _ext(name): return ''.join('\n' + getattr(m, name).strip('\n') for m in _XM if hasattr(m, name))
GEN += _ext('GEN')
from src_products import PROD, PAIRS
PROD += _ext('PROD'); PAIRS += _ext('PAIRS')

def rows(txt):
    return [l for l in txt.strip().split('\n') if l.strip()]

errs = []
G = {}
order = []
for l in rows(GEN):
    p = l.split('|')
    if len(p) != 10:
        errs.append(('gen cols', len(p), l)); continue
    gid, name, ar, cls, sys_, forms, legal, flags, aka, parts = p
    if gid in G: errs.append(('dup id', gid))
    G[gid] = dict(id=gid, n=name, ar=ar, c=cls,
                  s=[x for x in sys_.split(',') if x],
                  f=[x for x in forms.split(',') if x],
                  l=legal,
                  fl=[x for x in flags.split(',') if x],
                  aka=[x.strip() for x in aka.split(',') if x.strip()],
                  parts=[x for x in parts.split(',') if x])
    order.append(gid)

for g in G.values():
    for p in g['parts']:
        if p not in G: errs.append(('part missing', g['id'], p))
# combos inherit flags of their parts
for g in G.values():
    fl = set(g['fl'])
    for p in g['parts']:
        if p in G: fl |= set(G[p]['fl'])
    g['fl'] = sorted(fl)

B = []
for l in rows(BASHIR):
    p = l.split('|')
    if len(p) != 5: errs.append(('bashir cols', l)); continue
    sec, label, gid, form, note = p
    if gid not in G: errs.append(('bashir id', gid, label)); continue
    B.append(dict(dep='im', sec=sec, n=label, id=gid, f=form, note=note))
    if form not in G[gid]['f']:
        G[gid]['f'].append(form)
# other Al-Bashir departments (ICU, ER, gynaecology, paediatrics, IM clinics); "-" = not a medicine / unidentified
from src_bashir_deps import DEPS, BASHIR2
B2 = []
for l in rows(BASHIR2):
    p = l.split('|')
    if len(p) != 6: errs.append(('bashir2 cols', l)); continue
    dep, sec, label, gid, form, note = p
    if dep not in {d[0] for d in DEPS} or sec not in ('tab', 'inj', 'misc'): errs.append(('bashir2 dep/sec', l)); continue
    if gid != '-' and gid not in G: errs.append(('bashir2 id', gid, label)); continue
    e = dict(dep=dep, sec=sec, n=label, id=None if gid == '-' else gid, f=form, note='')
    if note:
        en_, _, ar_ = note.partition('§')
        if not ar_: errs.append(('bashir2 note needs EN§AR', l)); continue
        e.update(note=en_, na=ar_, nk='w' if 'high-alert' in en_ or 'hypotonic' in en_ else 'q')
    B2.append(e)
    if e['id'] and form not in G[gid]['f'] and form != 'other':
        G[gid]['f'].append(form)

M = {}
for block in MONO.strip().split('\n@'):
    block = block.lstrip('@')
    lines = block.split('\n')
    gid = lines[0].strip()
    if gid not in G: errs.append(('mono id', gid)); continue
    d = {}
    for ln in lines[1:]:
        if not ln.strip(): continue
        k, _, v = ln.partition(': ')
        if not _: errs.append(('mono line', gid, ln[:40])); continue
        v = v.strip()
        if k in ('ind', 'ade', 'sade', 'ci', 'prec', 'ix'):
            v = [x.strip() for x in v.split('; ') if x.strip()]
        elif k == 'dose':
            segs = []
            for s in v.split(' | '):
                lab, sep, txt = s.partition(': ')
                segs.append([lab, txt] if sep else ['', s])
            v = segs
        d[k] = v
    if gid in M:  # later batch adds or overrides fields of an existing monograph
        M[gid].update(d); continue
    need = ['frm','moa','ind','dose','max','tox','anti','ade','sade','ci','prec','preg','mon','ix']
    for k in need:
        if k not in d: errs.append(('mono missing', gid, k))
    M[gid] = d

def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

P = []
seen = set()
for l in rows(PROD):
    p = l.split('|')
    if len(p) != 5: errs.append(('prod cols', l)); continue
    name, gid, comp, forms, co = p
    if gid not in G: errs.append(('prod id', gid, name)); continue
    pid = slug(name)
    if pid in seen: errs.append(('dup prod', pid))
    seen.add(pid)
    P.append(dict(id=pid, n=name, g=gid, comp=comp, f=[x for x in forms.split(',') if x], co=co))

X = []
for l in rows(PAIRS):
    p = l.split('|')
    if len(p) != 5: errs.append(('pair cols', l)); continue
    a, b, sev, eff, man = p
    for z in (a, b):
        if z not in G: errs.append(('pair id', z))
    if sev not in ('ci', 'major', 'moderate', 'minor'): errs.append(('sev', sev))
    X.append([a, b, sev, eff, man])

if errs:
    for e in errs: print('ERR', e)
    sys.exit(1)

gens = []
for gid in order:
    g = G[gid]
    if gid in M: g['m'] = M[gid]
    if not g['parts']: del g['parts']
    if not g['aka']: del g['aka']
    gens.append(g)

data = dict(v='2026-12-15', g=gens, p=P, b=B, x=X)
out = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
open(OUT/'data.json', 'w', encoding='utf-8').write(out)
print('generics', len(gens), 'monographs', len(M), 'products', len(P), 'bashir', len(B),
      'pairs', len(X), 'bytes', len(out.encode()))
from collections import Counter
print(Counter(b['sec'] for b in B))

# ---------- variants (one row per strength/form) ----------
from src_variants import VAR, BASHIR_BRANDS
VAR += _ext('VAR')
import csv
def idslug(x):
    x = x.split('(')[0].strip().lower().replace('%','pct').replace('/','-').replace('.','_')
    x = re.sub(r'\s+','',x); x = re.sub(r'[^a-z0-9_\-]','',x)
    return x or 'na'
def fcode(form):
    f=form.lower()
    for k,c in [('nasal','nas'),('mouthwash','top'),('patch','top'),('chewing gum','tab'),('oral gel','top'),('vaginal','top'),('suppositor','supp'),('sachet','sach'),('granules','sach'),('inhal','inh'),('nebul','inh'),('inhaler','inh'),('cream','top'),('gel','top'),('ointment','top'),('emulgel','top'),
                ('suspension for injection','inj'),('oral suspension','syr'),('oral solution','syr'),('syrup','syr'),('oral','syr'),('infusion','inj'),('injection','inj'),('pen','inj'),('syringe','inj'),('vial','inj'),
                ('capsule','cap'),('tablet','tab')]:
        if k in f: return c
    return 'other'
def fileform(form):
    f=form.lower()
    for k,c in [('iv fluid','IVFluid'),('spray','Spray'),('oral gel','OralGel'),('emulgel','Gel'),('gel','Gel'),('cream','Cream'),('ointment','Ointment'),('suppositor','Suppositories'),('granules','Sachets'),('nebuliser suspension','Nebules'),('nebuliser solution','Nebules'),('nebules','Nebules'),
                ('inhalation capsules','InhalationCapsules'),('inhalation powder','Inhaler'),('inhaler','Inhaler'),('oral suspension','Suspension'),('oral solution','Syrup'),('syrup','Syrup'),('pen','Pen'),('syringe','Syringe'),('vial','Vial'),
                ('infusion','Infusion'),('injection','Injection'),('capsule','Capsules'),('tablet','Tablets'),('oral','Oral')]:
        if k in f: return c
    return 'Other'
def fstr(s):
    s=s.split('(')[0].strip() if not s.startswith('(') else s
    s=s.replace(' ','').replace('/','-')
    return re.sub(r'[^A-Za-z0-9.\-%]','',s).replace('%','pct')
def fname(s):
    s=re.sub(r'\s*/\s*','-',s.strip()); s=re.sub(r'\s+','-',s)
    return re.sub(r'[^A-Za-z0-9\-]','',s)[:60] or 'Unknown'
FORMLAB={'tab':'Tablets','cap':'Capsules','inj':'Injection','fluid':'IV fluid','syr':'Oral liquid','inh':'Inhalation','top':'Topical','supp':'Suppositories','sach':'Sachets'}

PV={}
for l in rows(VAR):
    pid, _, rest = l.partition(': ')
    pid=pid.strip()
    if pid not in seen: errs.append(('variant pid', pid)); continue
    vs=[]
    for chunk in rest.split('; '):
        parts=chunk.split('|')
        st=parts[0].strip(); fo=parts[1].strip(); ai=parts[2].strip() if len(parts)>2 else ''
        vs.append([st,fo,ai])
    PV[pid]=vs
for p in P:
    if p['id'] not in PV: errs.append(('no variants', p['id']))
if errs:
    for e in errs: print('ERR', e)
    sys.exit(1)

rows_out=[]; ids=set()
GN={g['id']:g for g in gens}
for p in P:
    g=GN[p['g']]; out=[]
    for st,fo,ai in PV[p['id']]:
        vid=f"{p['id']}-{idslug(st) if st else 'std'}-{fcode(fo)}"
        n=2
        base=vid
        while vid in ids: vid=f"{base}-{n}"; n+=1
        ids.add(vid)
        if not ai: ai=f"{g['n'].split(' (')[0]} {st}".strip()
        img=f"Medicines/{fname(p['n'])}/{fname(p['n'])}_{fstr(st) or 'Std'}_{fileform(fo)}.webp"
        out.append(dict(id=vid,s=st,f=fo,a=ai,img=img))
        rows_out.append([vid,g['id'],'Brand product',p['n'],g['n'],ai,st,fo,'',p['co'],'International / originator brand (Jordan availability to be confirmed)','','','',img])
    p['v']=out
# ---------- audit corrections + Jordan pack references (IDs and image paths unchanged) ----------
from src_fixes import FIX
JP={}
for r in json.load(open(pathlib.Path(__file__).resolve().parent/'src_jordan_packs.json', encoding='utf-8')):
    JP.setdefault(r['id'],[]).append(r)
def packs(vid):
    out=[]
    for r in JP.get(vid,[]):
        k=re.sub(r'\s+',' ',str(r['pack'] or '')).strip()
        if k and k not in out: out.append(k)
    return out
def maker(vid):
    for r in JP.get(vid,[]):
        if r.get('manufacturer'): return re.sub(r'\s+',' ',r['manufacturer']).strip()
    return ''
ROWIDX={r[0]:r for r in rows_out}
used=set()
for p in P:
    for v in p['v']:
        fx=FIX.get(v['id'],{}); used.add(v['id']) if fx else None
        for k in ('s','a','f','lbl','nt','na'):
            if k in fx: v[k]=fx[k]
        pk=packs(v['id']); mk=maker(v['id'])
        if pk: v['pk']=pk
        if mk: v['mk']=mk
        r=ROWIDX[v['id']]
        r[5]=v['a']; r[6]=v['s']; r[7]=v['f']; r[8]=' / '.join(pk)
        if not r[9] and mk: r[9]=mk
        if pk: r[10]='Jordan – listed in pack reference data (to be confirmed)'
        r.append(v.get('lbl','')); r.append(v.get('nt',''))
missing=set(FIX)-used
assert not missing, missing
for i,b in enumerate(B):
    sec=b['sec']; k=sum(1 for x in B[:i] if x['sec']==sec)+1
    bid=f"bsh-{sec}-{k:03d}"; b['bid']=bid
    g=GN[b['id']]
    brand=next((v for kk,v in BASHIR_BRANDS.items() if kk.lower() in b['n'].lower()),'')
    m=re.findall(r'(\d[\d.,]*\s*(?:mg|mcg|g|IU|units/mL|million IU|%|mL|MU)(?:\s*/\s*\d[\d.,]*\s*(?:mg|mcg|g|mL|%))?)', b['n'])
    st=' / '.join(m)
    L=b['n'].lower()
    fo=next((v for kk,v in [('oral gel','Oral gel'),('cream','Cream'),('gel','Gel'),('spray','Spray'),('ointment','Ointment'),('inhalation capsules','Inhalation capsules'),('nebuliser','Nebuliser suspension/solution'),('nebules','Nebuliser solution'),('inhaler','Pressurised inhaler'),('suppositor','Suppositories'),('sachet','Granules in sachets'),('syrup','Syrup')] if kk in L), FORMLAB.get(b['f'],b['f']))
    tag=' '.join(x for x in ['Buffered' if 'buffered' in L else '','Chrono' if 'chrono' in L else '','MR' if ' mr' in L else '','SR' if ' sr' in L else ''] if x)
    folder=fname(brand or g['n'].split(' (')[0])
    img=f"Medicines/{folder}/{folder}_{(fstr(st) or 'Std')+(('-'+tag.replace(' ','-')) if tag else '')}_{fileform(fo)}.webp"
    b['img']=img
    rows_out.append([bid,g['id'],'Al-Bashir hospital item',brand,g['n'],(g['n'] if not g.get('aka') or '/' not in g['n'] else g['n']),st,fo,'','','Jordan – Al-Bashir Hospital, Internal Medicine list','','','',img,'',b.get('note','')])
    ids.add(bid)
assert len(ids)==len(rows_out)
hdr=['Unique Drug ID','Generic ID (database)','Record Type','Brand Name','Generic Name','Active Ingredients','Strength','Dosage Form','Pack Size','Manufacturer','Country / Market','Barcode','Registration Number','Official Product URL','Image File Path','Local Trade Label','Notes']
with open(OUT/'data'/'Saydalani_medicines_list_v2.csv','w',newline='',encoding='utf-8-sig') as fh:
    w=csv.writer(fh); w.writerow(hdr); w.writerows(rows_out)
print('csv rows', len(rows_out))
# department entries: own ids, and link a brand written on the sheet to that trade name (photo + page)
_pbn = {}
for p_ in P: _pbn.setdefault(re.sub(r'[^a-z0-9]', '', p_['n'].lower()), []).append(p_)
_cnt = collections.Counter()
for e in B2:
    _cnt[(e['dep'], e['sec'])] += 1
    e['bid'] = f"bsh-{e['dep']}-{e['sec']}-{_cnt[(e['dep'], e['sec'])]:03d}"
    if e['id'] and '(' in e['n']:
        head = e['n'].split('(')[0]
        brand = re.sub(r'\s+\d.*$', '', head).strip()
        words = [w for w in re.split(r'\s+', brand) if w]
        for k_ in [' '.join(words[:n_]) for n_ in range(len(words), 0, -1)]:
            hit = [c for c in _pbn.get(re.sub(r'[^a-z0-9]', '', k_.lower()), []) if c['g'] == e['id']]
            if hit:
                e['jp'] = [sorted(hit, key=lambda c: (c['id'].startswith(('dc-', 'jf-')), len(c['n'])))[0]['id']]
                break
# IM clinics merged into the IM ward list: drop what the ward list already has (same medicine and strength)
def _nums(x):
    out = set()
    for v, u in re.findall(r'(\d+(?:\.\d+)?)\s*(g|mg|mcg|iu|%|ml)?\b', re.sub(r'\(.*?\)', '', x).replace(',', ''), flags=re.I):
        out.add('%g' % (float(v) * 1000) if (u or '').lower() == 'g' else '%g' % float(v))
    return frozenset(out)
_KEEP = {'Depo-Medrol (methylprednisolone acetate)', 'Sandostatin LAR 20 mg (octreotide)'}   # depot products, not the ward's ampoules
_DUP = {'Entresto 50 mg (sacubitril / valsartan)', 'Entresto 100 mg (sacubitril / valsartan)'}   # ward lists them as 24.3/25.7 and 48.6/51.4 mg
_have = {}
for b in B: _have.setdefault(b['id'], []).append((b['sec'], _nums(b['n'])))
_drop = 0
for e in list(B2):
    if e['dep'] == 'im' and e['n'] in _DUP: B2.remove(e); _drop += 1; continue
    if e['dep'] != 'im' or not e['id'] or e['n'] in _KEEP: continue
    ns = _nums(e['n']); seen = _have.get(e['id'], [])
    same_sec_plain = any(sec == e['sec'] and not x for sec, x in seen)
    if seen and (not ns or same_sec_plain or any(x and ns <= x for _, x in seen)):
        B2.remove(e); _drop += 1
    else:
        _have.setdefault(e['id'], []).append((e['sec'], ns))
print('IM clinics items already in the ward list (dropped)', _drop)
B.extend(B2)
print('al-bashir departments', collections.Counter(b['dep'] for b in B), 'linked to a trade name', sum(1 for e in B2 if e.get('jp')))

# ---------- Arabic ----------
from src_classes_ar import CLS_AR
for _m in _XM: CLS_AR.update(getattr(_m, 'CLS_AR', {}))
from src_mono_ar import MONO_AR
for _f in _BATCH: MONO_AR += '\n' + _il.import_module(pathlib.Path(_f).stem).AR
from src_pairs_ar import PAIRS_AR
PAIRS_AR += _ext('PAIRS_AR')
def parse_mono(txt):
    res={}
    for block in txt.strip().split('\n@'):
        block=block.lstrip('@'); lines=block.split('\n'); gid=lines[0].strip(); d={}
        for ln in lines[1:]:
            if not ln.strip(): continue
            k,_,v=ln.partition(': ')
            if not _: errs.append(('mono-ar line',gid,ln[:30])); continue
            v=v.strip()
            if k in ('ind','ade','sade','ci','prec','ix'): v=[x.strip() for x in v.split('; ') if x.strip()]
            elif k=='dose':
                segs=[]
                for sg in v.split(' | '):
                    lab,sep,tx=sg.partition(': ')
                    segs.append([lab,tx] if sep else ['',sg])
                v=segs
            d[k]=v
        res.setdefault(gid,{}).update(d)
    return res
MA=parse_mono(MONO_AR)
# Arabic lines that begin with a Latin word (CrCl, Prolia…) get a right-to-left mark, so dir="auto" does not lay them out left to right
import re as _re
def _first_latin(x):
    m=_re.search('[A-Za-zα-ωµ\u0600-\u06ff]',x); return bool(m) and not '\u0600'<=m.group(0)<='\u06ff'
# "Prolia 60 ملغ": the mark before the number keeps the reading order name, number, unit
_NUM=_re.compile(r'([A-Za-z][A-Za-z0-9/+.-]*\)?)(\s+)(?=\d[\d.,]*(?:\s*[–-]\s*\d[\d.,]*)?\s*(?:ملغ|غ[/ ؛،.)]|مل[/ ؛،.)]|ميكروغرام|وحد|نقط|يوم|أيام|ساع|حب|بخ|مرة|مرات))')
def rl(x,label=False):
    if x and _re.search('[\u0600-\u06ff]',x): x=_NUM.sub('\\1\\2\u200f',x)
    return '\u200f'+x if x and _first_latin(x) and (label or _re.search('[\u0600-\u06ff]',x)) else x
import src_x07_terms as TERM
def rl_mono(m):
    o={}
    for k,v in m.items():
        if k=='dose': o[k]=[[rl(d[0],True)]+[rl(y) for y in d[1:]] for d in v]
        elif isinstance(v,list): o[k]=[rl(y) for y in v]
        else: o[k]=rl(v)
    return o
for g in gens:
    if g['c'] not in CLS_AR: errs.append(('class ar missing', g['c']))
    else: g['ca']=CLS_AR[g['c']]
    if 'm' in g:
        if g['id'] not in MA: errs.append(('mono ar missing', g['id']))
        else:
            for k in g['m']:
                if k not in MA[g['id']]: errs.append(('mono ar key', g['id'], k))
            if len(MA[g['id']]['dose'])!=len(g['m']['dose']): errs.append(('dose seg mismatch', g['id'], len(MA[g['id']]['dose']), len(g['m']['dose'])))
            g['ma']=rl_mono(TERM.apply(MA[g['id']], TERM.ar)); g['m']=TERM.apply(g['m'], TERM.en)
PA={}
for l in rows(PAIRS_AR):
    a,b,e,m=l.split('|'); PA[(a,b)]=(e,m)
for x in X:
    k=(x[0],x[1])
    if k not in PA: errs.append(('pair ar missing',k))
    else: x.extend(PA[k])
NOTE_AR={
'Form not specified in the source list – likely suppository or enema':'الشكل غير محدد بالقائمة الأصلية، غالباً تحاميل أو حقنة شرجية',
'Hypertonic dextrose (≥20%) – high-alert':'دكستروز عالي التركيز (≥20%)، دواء عالي الخطورة',
'Hypertonic saline – high-alert':'محلول ملحي عالي التركيز، دواء عالي الخطورة',
'Large-volume sterile water is hypotonic – never infuse directly (haemolysis)':'الماء المعقم بحجم كبير ناقص التوتر، لا يُسرّب مباشرة أبداً (يسبب انحلال الدم)',
'Strength as written in the source list (.1 mcg) – verify actual strength':'التركيز مكتوب بالقائمة الأصلية (.1 mcg)، تأكد من التركيز الفعلي',
'Strength as written in the source list (.3 mcg) – verify actual strength':'التركيز مكتوب بالقائمة الأصلية (.3 mcg)، تأكد من التركيز الفعلي',
'Strength unclear in the source list (written "50.00") – verify':'التركيز غير واضح بالقائمة الأصلية (مكتوب "50.00")، يحتاج تأكيد',
'Written "Glargine 300 mg" in the source list – the product strength is 300 units/mL':'مكتوب "Glargine 300 mg" بالقائمة، والتركيز الصحيح 300 وحدة/مل',
'Written "Isosorbide 20" – assumed mononitrate (ISMN); confirm':'مكتوب "Isosorbide 20"، وافترضت أنه أحادي النترات (ISMN)؛ يحتاج تأكيد',
'Written "Isosorbide 40" – assumed mononitrate (ISMN); confirm':'مكتوب "Isosorbide 40"، وافترضت أنه أحادي النترات (ISMN)؛ يحتاج تأكيد',
'Written "Procto supp" – interpreted as Procto-Glyvenol (tribenoside/lidocaine); could also be Proctosedyl – please confirm':'مكتوب "Procto supp"، وفسرته Procto-Glyvenol (تريبينوسيد/ليدوكائين)، وممكن يكون Proctosedyl؛ يحتاج تأكيد',
'Written "Sopa k" in the source list':'مكتوب "Sopa k" بالقائمة الأصلية',
'Written "Tenofovir 25" – the 25 mg strength is tenofovir alafenamide (Vemlidy)':'مكتوب "Tenofovir 25"، وتركيز 25 ملغ هو تينوفوفير ألافيناميد (Vemlidy)',
'Written "foricort" in the source list – interpreted as Foracort Rotacaps; please confirm':'مكتوب "foricort"، وفسرته Foracort Rotacaps؛ يحتاج تأكيد',
'Written "heas" in the source list – interpreted as HAES (hydroxyethyl starch)':'مكتوب "heas"، وفسرته HAES (نشا الهيدروكسي إيثيل)',
'Written "sarotin" – interpreted as Saroten (amitriptyline); please confirm':'مكتوب "sarotin"، وفسرته Saroten (أميتريبتيلين)؛ يحتاج تأكيد',
}
for b in B:
    if b['note'] and not b.get('na'):
        if b['note'] not in NOTE_AR: errs.append(('note ar', b['note']))
        b['na']=NOTE_AR.get(b['note'],'')
        b['nk']='w' if ('high-alert' in b['note'] or 'hypotonic' in b['note']) else 'q'
if errs:
    for e in errs: print('ERR', e)
    sys.exit(1)
JO=json.load(open(pathlib.Path(__file__).resolve().parent/'src_jordan_v4.json', encoding='utf-8'))
GN={g['id']:g for g in gens}; BB={b['bid']:b for b in B}; PIDS={p['id'] for p in P}
for e in JO:
    assert e['pid'] not in PIDS and e['g'] in GN, e['pid']
    vs=[]
    for x in e['vars']:
        v=dict(id=x['id'],s=x['s'],f=x['f'],a=GN[e['g']]['n']+(' '+x['s'] if x['s'] else ''),img=x['img'],jo=1,rv=x['rv'],rva=x['rva'])
        if x['pk']: v['pk']=[x['pk']]
        if x['na']: v['na']=x['na']
        if x['src']: v['src']=x['src']
        vs.append(v)
        BB[x['bid']].setdefault('jp',[]).append(e['pid'])
    P.append(dict(id=e['pid'],n=e['n'],g=e['g'],comp=GN[e['g']]['n']+' '+' / '.join(sorted({x['s'] for x in e['vars'] if x['s']})),f=sorted({x['fc'] for x in e['vars']}),co=e['co'],jo=1,v=vs))
# Jordanian-company brands from extra packs (no photo yet; marked "to confirm")
for _m in _XM:
    for l in rows(getattr(_m, 'JOB', '')):
        p_ = l.split('|')
        assert len(p_) == 5, l
        n_, gid_, co_, vv_, src_ = p_
        assert gid_ in GN, (n_, gid_)
        pid_ = 'jo-' + slug(n_)
        assert pid_ not in PIDS, pid_
        PIDS.add(pid_)
        vs = []
        for ch in vv_.split(';'):
            st_, fo_, fc_ = [x.strip() for x in ch.split('^')]
            vid_ = f"{pid_}-{idslug(st_) if st_ else 'std'}-{fc_}"
            assert vid_ not in ids, vid_
            ids.add(vid_)
            vs.append(dict(id=vid_, s=st_, f=fo_, a=(GN[gid_]['n'] + (' ' + st_ if st_ else '')), img='', jo=1,
                           rv='To confirm with JFDA', rva='بحاجة تأكيد من JFDA', src=src_.split()))
        P.append(dict(id=pid_, n=n_, g=gid_, comp=GN[gid_]['n'] + (' ' + ' / '.join(dict.fromkeys(x['s'] for x in vs if x['s'])) if any(x['s'] for x in vs) else ''),
                      f=sorted({x['id'].rsplit('-', 1)[1] for x in vs}), co=co_, jo=1, v=vs))
# ---------- JFDA drug list (Q2 2024): national list items, ATC codes and registered brand names ----------
JL = json.load(open(pathlib.Path(__file__).resolve().parent/'src_jfda_list.json', encoding='utf-8'))
MO = json.load(open(pathlib.Path(__file__).resolve().parent/'src_monitoreen.json', encoding='utf-8'))
# rows that a source linked to the wrong ingredient go to the right page first (see src_x06_rowfix.py)
from src_x06_rowfix import ROWFIX, BRANDFIX, BRANDTO, DROP, ROUTEFIX, FORMFIX, ATCFIX, NAMEFIX, ROUTE_G
for r in JL['rows']: r['bt'].update(BRANDTO.get(r['c'], {}))
def _split_rf(l):
    a = l.split('|'); return a[0], re.compile('|'.join(a[1:-1]), re.I), a[-1]
_RFX = [_split_rf(l) for l in rows(ROWFIX)]
_moved, _bad_atc, _keep_atc = collections.Counter(), collections.defaultdict(set), collections.defaultdict(set)
for _rows, _key in ((JL['rows'], 'it'), (MO['rows'], 'ing')):
    for r in _rows:
        old = r['g']; new = BRANDFIX.get((old, r.get('b'))) or next((n for o, rx, n in _RFX if o == old and rx.search(r.get(_key) or '')), None)
        if new:
            assert new in GN, new
            _moved[(old, new)] += 1; _bad_atc[old].add(r['atc']); r['g'] = new
            if _key == 'ing': r['atc'] = ''
        elif r['atc']: _keep_atc[old].add(r['atc'])
_RTX = [_split_rf(l) for l in rows(ROUTEFIX)]; _nrt = 0
for _rows in (JL['rows'], MO['rows']):
    for r in _rows:
        _k = (r['g'], r.get('b'), r['fc'])
        if _k in FORMFIX: r['fc'], r['fl'] = FORMFIX[_k]
        if _k[:2] in ATCFIX: r['atc'] = ''
        if 'ENEMA' in r.get('it', '') and r['fc'] == 'syr': r['fc'], r['fl'] = 'supp', 'Enema'
        t = r['it'] if 'it' in r else ' | '.join([r['b'], r.get('raw', ''), r['ing'], r['fl'], r['atc']])
        new = next((n for o, rx, n in _RTX if o == r['g'] and rx.search(t)), None)
        if new:
            assert new in GN, new
            _bad_atc[r['g']].add(r['atc']); _keep_atc[r['g']].discard(r['atc']); r['g'] = new; _nrt += 1
        elif r['atc']: _keep_atc[r['g']].add(r['atc'])
print('rows moved to the page of their route', _nrt)
for _g, _a in _bad_atc.items():
    _x = {a for a in _a if a and a not in _keep_atc[_g]}
    for k in ('aka', 'atc'):
        if _x and GN[_g].get(k): GN[_g][k] = [a for a in GN[_g][k] if a not in _x]
print('rows moved to the right drug', sum(_moved.values()), 'in', len(_moved), 'groups')
def _bn(x): return re.sub(r'[^a-z0-9]', '', x.lower())
PBYN = {}
for p_ in P: PBYN.setdefault((_bn(p_['n']), p_['g']), p_)
CH = []
def _ch(x):
    if x not in CH: CH.append(x)
    return CH.index(x)
JROWS = []
for r in JL['rows']:
    g_ = GN[r['g']]
    for f_ in [r['fc']]:
        if f_ != 'other' and f_ not in g_['f']: g_['f'].append(f_)
    if r['atc'] and re.fullmatch(r'[A-Z]\d\d[A-Z0-9]*', r['atc']):
        g_.setdefault('atc', [])
        if r['atc'] not in g_['atc']: g_['atc'].append(r['atc'])
    links = []
    for b_ in r['tn']:
        gid_ = r['bt'].get(b_, r['g'])
        key = (_bn(b_), gid_)
        pp = PBYN.get(key)
        if pp is None:
            pid_ = 'jl-' + slug(b_)
            if pid_ in PIDS: pid_ = f"{pid_}-{gid_}"
            n_ = 2; base_ = pid_
            while pid_ in PIDS: pid_ = f"{base_}-{n_}"; n_ += 1
            PIDS.add(pid_)
            pp = dict(id=pid_, n=b_, g=gid_, comp='', f=[], co='', jl=1, v=[])
            P.append(pp); PBYN[key] = pp
        pp['jl'] = 1
        pp.setdefault('jc', [])
        if r['c'] not in pp['jc']: pp['jc'].append(r['c'])
        if r['fc'] != 'other' and r['fc'] not in pp['f']: pp['f'].append(r['fc'])
        if pp['id'].startswith('jl-'):
            vid_ = f"{pp['id']}-{idslug(r['st']) if r['st'] else 'std'}-{r['fc']}"
            vv = next((v for v in pp['v'] if v['id'] == vid_), None)
            if vv is None:
                vv = dict(id=vid_, s=r['st'], f=r['fl'], a=(GN[gid_]['n'].split(' (')[0] + (' ' + r['st'] if r['st'] else '')), img='', jl=1, jc=[])
                pp['v'].append(vv)
            if r['c'] not in vv['jc']: vv['jc'].append(r['c'])
        links.append([b_, pp['id']])
    JROWS.append([r['c'], _ch(r['ch'][0]), _ch(r['ch'][1]), _ch(r['ch'][2]), r['k'], r['t'], r['fl'], r['it'], r['st'], r['g'], r['atc'], r['nr'], links])
for p_ in P:
    if p_['id'].startswith('jl-'):
        sts = list(dict.fromkeys(v['s'] for v in p_['v'] if v['s']))
        p_['comp'] = GN[p_['g']]['n'].split(' (')[0] + (' ' + ' / '.join(sts[:4]) + (' …' if len(sts) > 4 else '') if sts else '')
print('jfda list rows', len(JROWS), 'products now', len(P), 'jl products', sum(1 for p_ in P if p_.get('jl')), 'new jl', sum(1 for p_ in P if p_['id'].startswith('jl-')))
# ---------- Jordan distributor records (Monitoreen) + Arabic brand names (Altibbi) ----------
BA = json.load(open(pathlib.Path(__file__).resolve().parent/'src_altibbi_ar.json', encoding='utf-8'))
MKL, AGL, MR = [], [], []
def _ix(lst, x):
    try: return lst.index(x)
    except ValueError: lst.append(x); return len(lst) - 1
_mk_by_p = {}
for r in MO['rows']:
    g_ = GN[r['g']]
    if r['fc'] != 'other' and r['fc'] not in g_['f']: g_['f'].append(r['fc'])
    if re.fullmatch(r'[A-Z]\d\d[A-Z]{2}\d\d', r['atc'] or ''):
        g_.setdefault('atc', [])
        if r['atc'] not in g_['atc']: g_['atc'].append(r['atc'])
    key = (_bn(r['b']), r['g'])
    pp = PBYN.get(key)
    if pp is None:
        pid_ = 'mo-' + slug(r['b'])
        if pid_ in PIDS: pid_ = f"{pid_}-{r['g']}"
        n_ = 2; base_ = pid_
        while pid_ in PIDS: pid_ = f"{base_}-{n_}"; n_ += 1
        PIDS.add(pid_)
        pp = dict(id=pid_, n=r['b'], g=r['g'], comp='', f=[], co='', v=[])
        P.append(pp); PBYN[key] = pp
    pp['mo'] = 1
    if r['fc'] != 'other' and r['fc'] not in pp['f']: pp['f'].append(r['fc'])
    _mk_by_p.setdefault(pp['id'], []).append(r['mk'])
    if pp['id'].startswith('mo-'):
        vid_ = f"{pp['id']}-{idslug(r['st'].split(' + ')[0]) if r['st'] else 'std'}-{r['fc']}"
        if not any(v['id'] == vid_ for v in pp['v']):
            pp['v'].append(dict(id=vid_, s=r['st'], f=r['fl'] or 'Other', a=(g_['n'].split(' (')[0] + (' ' + r['st'] if r['st'] else '')), img=''))
    MR.append([pp['id'], r['st'], r['fl'], r['pk'], _ix(MKL, r['mk']), r['cy'], _ix(AGL, [r['ag'], r['agE']]), r['id'], r['ph']])
for p_ in P:
    if p_['id'].startswith('mo-'):
        sts = list(dict.fromkeys(v['s'] for v in p_['v'] if v['s']))
        p_['comp'] = GN[p_['g']]['n'].split(' (')[0] + (' ' + ' / '.join(sts[:3]) + (' …' if len(sts) > 3 else '') if sts else '')
    if not p_.get('co') and p_['id'] in _mk_by_p:
        p_['co'] = collections.Counter(_mk_by_p[p_['id']]).most_common(1)[0][0]
    ar_ = BA.get(_bn(p_['n']))
    if ar_: p_['ar'] = ar_
print('monitoreen records', len(MR), 'products now', len(P), 'new mo', sum(1 for p_ in P if p_['id'].startswith('mo-')), 'arabic brand names', sum(1 for p_ in P if p_.get('ar')))
# ---------- trade names priced by JFDA that no other source had (jfda_brands.py) ----------
JB = json.load(open(pathlib.Path(__file__).resolve().parent/'src_jfda_brands.json', encoding='utf-8'))
njb = 0
for e in JB:
    e['g'] = NAMEFIX.get(_bn(e['n']), e['g'])
    if e['g'] not in GN or any(_bn(c['n']) == _bn(e['n']) for c in P if c['g'] == e['g']): continue
    pid_ = 'jf-' + slug(e['n'])
    b_, n_ = pid_, 2
    while pid_ in PIDS: pid_ = f'{b_}-{n_}'; n_ += 1
    PIDS.add(pid_)
    gn_ = GN[e['g']]['n'].split(' (')[0]
    vs = [dict(id=f"{pid_}-{idslug(v['s']) if v['s'] else 'std'}-{v['fc']}", s=v['s'], f=v['f'], a=gn_ + (' ' + v['s'] if v['s'] else ''), img='') for v in e['v']]
    fs = list(dict.fromkeys(v['fc'] for v in e['v'])) or ['other']
    for fc_ in fs:
        if fc_ != 'other' and fc_ not in GN[e['g']]['f']: GN[e['g']]['f'].append(fc_)
    sts = list(dict.fromkeys(v['s'] for v in e['v'] if v['s']))
    P.append(dict(id=pid_, n=e['n'], g=e['g'], comp=gn_ + (' ' + ' / '.join(sts[:3]) if sts else ''), f=fs, co=e.get('co', ''), v=vs, jf=1))
    njb += 1
print('new trade names from the JFDA price search', njb)
_used = {p_['g'] for p_ in P} | {b['id'] for b in B}
for _g in list(gens):
    if _g['id'] in DROP:
        assert _g['id'] not in _used, _g['id']
        gens.remove(_g); GN.pop(_g['id'])
for _g in _bad_atc:
    if _g in GN and _g not in {b['id'] for b in B}:
        _fs = {f for p_ in P if p_['g'] == _g for f in p_['f']}
        if _fs: GN[_g]['f'] = [f for f in GN[_g]['f'] if f in _fs] or sorted(_fs)
# ---------- reference photos (Drug Center pharmacy catalogue, Altibbi) ----------
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mon_import import base_brand
PH = json.load(open(pathlib.Path(__file__).resolve().parent/'src_photos.json', encoding='utf-8'))
PBN = {}
for p_ in P: PBN.setdefault(_bn(p_['n']), []).append(p_)
MID2P = {}
for r, m in zip(MO['rows'], MR): MID2P[r['id']] = m[0]
PIDX = {p_['id']: p_ for p_ in P}
def _norm(x): return re.sub(r'[^a-z0-9]', '', (x or '').lower())
_FORMS = [(r'\b(e/?d|eye ?drops?|e/?o|eye oint|eye gel|e/?gel|ophth)', 'eye', 'Eye drops/ointment'),
          (r'\b(n/?s|nasal|nose)\b', 'nas', 'Nasal spray/drops'),
          (r'\b(inj|amp|amps|vial|vials|syringe|pre ?filled|penfill|pen|i\.?m\.?|i\.?v\.?|infusion)\b', 'inj', 'Injection'),
          (r'\b(supp|suppositor(y|ies)|ovules?|pessar(y|ies))\b', 'supp', 'Suppositories'),
          (r'(?<![a-z])(cap|caps|capsules?)\b', 'cap', 'Capsules'),
          (r'(?<![a-z])(tab|tabs|tablets?|caplets?|lozenges?)\b', 'tab', 'Tablets'),
          (r'\b(syrup|syr|susp|suspension|oral drops|drops|elixir|solution|sol)\b', 'syr', 'Oral liquid'),
          (r'\b(sach|sachets?|granules|powder|eff)\b', 'sach', 'Sachets/powder'),
          (r'\b(inhaler|inh|evohaler|diskus|turbuhaler|respules|nebul)', 'inh', 'Inhaler'),
          (r'\b(cream|oint|ointment|gel|lotion|shampoo|foam|spray|paste|patch(es)?|wash)\b', 'top', 'Topical')]
def _form_of(nm):
    for rx, fc, fl in _FORMS:
        if re.search(rx, nm, re.I): return fc, fl
    return 'other', 'Other'
nph = 0
for kind, path, page, name, tag, mid in PH:
    pp = None
    if mid and mid in MID2P: pp = PIDX.get(MID2P[mid])
    if pp is None and kind != 'dcm':
        cands = PBN.get(_bn(base_brand(name)), [])
        if len(cands) > 1 and tag:
            t1 = _norm(tag.split(',')[0].split()[0]) if tag.split() else ''
            c2 = [c for c in cands if t1 and t1[:6] in _norm(GN[c['g']]['n'])]
            cands = c2 or ([] if len({c['g'] for c in cands}) > 1 else cands)
        if len({c['g'] for c in cands}) > 1:      # same brand on two pages: the form in the photo name decides
            _f = _form_of(name)[0]; _rg = {ROUTE_G.get((c['g'], _f)) for c in cands} - {None}
            cands = [c for c in cands if c['g'] in _rg] if _rg else [c for c in cands if c['g'] not in ROUTE_G.values()]
        if len(cands) >= 1 and len({c['g'] for c in cands}) == 1: pp = cands[0]
    if pp is None: continue
    ph = pp.setdefault('ph', [])
    if not any(x[0] == path for x in ph):
        ph.append([path, 'Drug Center' if kind.startswith('dc') else 'Altibbi', page, name]); nph += 1
# second pass: photos still unlinked → match by shorter brand keys + ingredient tag, or add the
# brand as a new trade name (Drug Center / Altibbi list products sold in Jordan)
PTAG = json.load(open(pathlib.Path(__file__).resolve().parent/'src_photo_tags.json', encoding='utf-8'))
_linked = {x[0] for p_ in P for x in p_.get('ph', [])}
def _strength(nm):
    m = re.search(r'(\d+(?:[.,]\d+)?)\s*(mg|mcg|µg|%|iu|units?)(?:\s*/\s*(\d+(?:[.,]\d+)?)\s*(ml|g|dose))?\b', nm, re.I)
    if not m: return ''
    s = f"{m.group(1).replace(',', '.')} {m.group(2).lower().replace('units', 'IU').replace('unit', 'IU').replace('iu', 'IU')}"
    if m.group(3): s += f"/{m.group(3)} {m.group(4).lower()}"
    return s.replace(' %', '%')
_PFX = r'^\s*(?:N\.\d+\.A|C\.P\S*P\.P)\s*(?:\d{1,2}/\d{1,2}/\d{2,4})?\s*'
_COMPANY = {'hikma', 'pharma', 'jamjoom', 'spimaco', 'julphar', 'tabuk', 'dar', 'sandoz', 'mylan', 'teva', 'bayer', 'pfizer'}
PHOTO_BRAND_G = {'eprex': 'epoetin-alfa', 'hibor': 'bemiparin'}   # catalogue tag is wrong or too generic
def _clean_nm(nm):
    nm = re.sub(r'[\u0600-\u06FF]+', ' ', nm).strip()
    nm = re.sub(_PFX, '', nm)
    nm = re.sub(r'^\s*B\+\s+|\s+Discont\w*\s*$', ' ', nm, flags=re.I)
    return re.sub(r'(\d),(\d{3})\b', r'\1\2', nm).strip()
def _brand_words(nm):
    b = base_brand(re.sub(r'\*.*$', '', _clean_nm(nm)))
    b = re.sub(r'\b(e/d|e/o|n/s|n/d|m/d|u/d|s/f|im/iv|vag\.?|chew|dose|doses|aq|amp|kit|pre|filled|prefilled|vaccine|syringes?|flex|touch|pcs|insulin)\b', ' ', b, flags=re.I)
    return [w for w in re.split(r'[\s/]+', b) if w.strip('-.&')]
import bisect
_PKEYS = sorted(PBN)
def _cands(k):
    """products whose normalised name equals k or starts with k (k ≥5 letters)"""
    out = list(PBN.get(k, []))
    if len(k) >= 5:
        i = bisect.bisect_left(_PKEYS, k)
        while i < len(_PKEYS) and _PKEYS[i].startswith(k):
            out += [c for c in PBN[_PKEYS[i]] if c not in out]; i += 1
    return out
_newp = {}
nph2 = nnew = 0
for kind, path, page, name, tag, mid in PH:
    if path in _linked or kind == 'dcm': continue
    gid_ = PTAG.get(tag)
    ws = _brand_words(name)
    if not ws: continue
    gid_ = PHOTO_BRAND_G.get(ws[0].lower(), gid_)
    name = _clean_nm(name)
    gid_ = NAMEFIX.get(_bn(ws[0]), ROUTE_G.get((gid_, _form_of(name)[0]), gid_))
    keys = [_bn(' '.join(ws))]
    if len(ws) > 2: keys.append(_bn(' '.join(ws[:2])))
    if len(ws) > 1 and len(ws[0]) >= 4 and ws[0].lower() not in _COMPANY: keys.append(_bn(ws[0]))
    pp = None
    for i_, k_ in enumerate(keys):
        cands = _cands(k_) if gid_ else (list(PBN.get(k_, [])) if i_ == 0 else [])
        if not cands: continue
        gset = {c['g'] for c in cands}
        if gid_ and gid_ in gset: cands = [c for c in cands if c['g'] == gid_]
        elif len(gset) == 1 and (i_ == 0 or gid_): pass          # trust our product data over the catalogue tag
        elif i_ == 0 and gid_:                                     # same brand, generic recorded differently
            import difflib as _dl
            ref = GN[gid_]['n'].lower()
            cands = sorted(cands, key=lambda c: -_dl.SequenceMatcher(None, ref, GN[c['g']]['n'].lower()).ratio())[:1]
        else: continue
        pp = sorted(cands, key=lambda c: (c['id'].startswith('dc-'), _bn(c['n']) != k_, len(c['n'])))[0]; break
    if pp is None and gid_ and gid_ in GN:
        nw = 1 if (len(ws[0]) >= 4 and ws[0].lower() not in _COMPANY) or len(ws) == 1 else 2
        disp = ' '.join(ws[:nw])
        if PBN.get(_bn(disp)) and all(c['g'] != gid_ for c in PBN[_bn(disp)]): continue   # name taken by another product
        if disp.isupper() or disp.islower(): disp = ' '.join(w[:1].upper() + w[1:].lower() for w in disp.split())
        gn_ = _bn(GN[gid_]['n'].split(' (')[0])
        if _bn(disp)[:6] == gn_[:6] or _bn(disp) == _bn(gid_) or len(_bn(disp)) < 3: continue   # generic name, not a brand
        if disp[:1].islower(): disp = disp[:1].upper() + disp[1:]
        k2 = (_bn(disp), gid_)
        pp = _newp.get(k2) or next((c for c in PBN.get(_bn(disp), []) if c['g'] == gid_), None)
        if pp is None:
            pid_ = 'dc-' + slug(disp)
            if pid_ in PIDS: pid_ = f'{pid_}-{gid_}'
            b_, n_ = pid_, 2
            while pid_ in PIDS: pid_ = f'{b_}-{n_}'; n_ += 1
            PIDS.add(pid_)
            pp = dict(id=pid_, n=disp, g=gid_, comp='', f=[], co='', v=[], dc=1)
            P.append(pp); _newp[k2] = pp; PBN.setdefault(_bn(disp), []).append(pp); PIDX[pid_] = pp; nnew += 1
    if pp is not None and pp.get('dc'):
        fc_, fl_ = _form_of(name)
        st_ = '' if (' / ' in GN[gid_]['n'] or 'vaccine' in gid_) else _strength(name)   # combos/vaccines: strength not reliable
        if fc_ != 'other' and fc_ not in pp['f']: pp['f'].append(fc_)
        if fc_ != 'other' and fc_ not in GN[gid_]['f']: GN[gid_]['f'].append(fc_)
        vid_ = f"{pp['id']}-{idslug(st_) if st_ else 'std'}-{fc_}"
        if not any(v['id'] == vid_ for v in pp['v']):
            pp['v'].append(dict(id=vid_, s=st_, f=fl_, a=GN[gid_]['n'].split(' (')[0] + (' ' + st_ if st_ else ''), img=''))
    if pp is None: continue
    ph = pp.setdefault('ph', [])
    if not any(x[0] == path for x in ph):
        ph.append([path, 'Drug Center' if kind.startswith('dc') else 'Altibbi', page, name]); nph2 += 1
        if os.environ.get('PH_DEBUG'): print('PHLINK', name, '|', tag, '=>', pp['n'], '|', pp['g'], file=sys.stderr)
for p_ in P:
    if p_.get('dc'):
        sts = list(dict.fromkeys(v['s'] for v in p_['v'] if v['s']))
        p_['comp'] = GN[p_['g']]['n'].split(' (')[0] + (' ' + ' / '.join(sts[:3]) + (' …' if len(sts) > 3 else '') if sts else '')
        if not p_['f']: p_['f'] = ['other']
print('photos linked', nph, '+ second pass', nph2, 'new trade names from photo catalogues', nnew,
      'products with photos', sum(1 for p_ in P if p_.get('ph')))
EX=json.load(open(pathlib.Path(__file__).resolve().parent/'src_examples.json', encoding='utf-8'))
for g in gens:
    if g['id'] in EX: g['ex']=EX[g['id']]
assert set(EX)<=set(g['id'] for g in gens)
from src_peds import PEDS, CAT as PED_CAT
for e in PEDS:
    for r in e['regs']:
        if 'fq' in r: r['fq'] = list(r['fq'])
    if 'note' in e: e['note'] = list(e['note'])
    if 'unit' in e: e['unit'] = list(e['unit'])
data = dict(v='2026-12-25', g=gens, p=P, b=B, bd=[list(d_) for d_ in DEPS], x=X, k=dict(cat={k: list(v) for k, v in PED_CAT.items()}, d=PEDS))
data['al'] = {o: n for o, rx, n in _RTX if o in DROP}      # old page → page it was merged into
data['j'] = dict(v=JL['v'], ch=CH, r=JROWS)
data['m'] = dict(mk=MKL, ag=AGL, r=MR)
from src_lb import lb_data as _lbd
data['lb'] = _lbd({g['id'] for g in gens})
_bids = {b['id'] for b in data['b'] if b.get('id')}
print('logbook diseases', len(data['lb']['d']), 'mapped', len(data['lb']['m']), 'bashir unmapped', sorted(_bids - set(data['lb']['m'])))
from src_daily import daily as _dd
data['dd'] = _dd({g['id'] for g in gens})
from src_refs import REFS as _RF
for _g in gens:
    if _g['id'] in _RF: _g['rf'] = [list(x) for x in _RF[_g['id']]]
assert set(_RF) <= {g['id'] for g in gens}
# therapeutic groups: every generic gets the index of its sub-group
from src_groups import build as _tgb
_tg, _un = _tgb(gens)
for _g in gens: _g['tg'] = _tg['m'][_g['id']]
data['tg'] = dict(g=_tg['g'], s=_tg['s'])
print('groups', len(_tg['g']), 'sub-groups', len(_tg['s']), 'unclassified', sum(1 for v in _tg['m'].values() if _tg['s'][v][0] == 'other'))
out = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
open(OUT/'data.json', 'w', encoding='utf-8').write(out)
print('data bytes', len(out.encode()))
print('monographs', sum(1 for g in gens if 'm' in g), '/', len(gens), 'missing:', [g['id'] for g in gens if 'm' not in g][:8])
