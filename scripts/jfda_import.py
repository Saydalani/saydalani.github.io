"""Import the JFDA drug list (xls, Q2 2024) into Saydalani source files.

  python3 jfda_import.py path/to/OTC_Drug_list-q2-2024.xls

Writes
  src_jfda_list.json  – every list item, with its Saydalani page id, form code, strength and cleaned brand names
  src_x02_jfda.py     – new ingredient pages (GEN lines) and their Arabic class names
Uses src_jfda_map.py for ingredient -> page decisions and names.
"""
import json, re, sys, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
if (HERE.parent / 'source').is_dir(): HERE = HERE.parent / 'source'   # when run from the GitHub repo's scripts/ folder
sys.path.insert(0, str(HERE))

def cl(s): return re.sub(r'\s+', ' ', str(s)).strip()
def chap(s): return re.sub(r'^\d+\s+', '', cl(s)).strip()
def norm(s): return re.sub(r'[^A-Z0-9]', '', s.upper())

def read_rows(src):
    import xlrd
    sh = xlrd.open_workbook(src).sheet_by_index(0)
    out = []
    for r in range(1, sh.nrows):
        v = [cl(c.value) for c in sh.row(r)]
        if not v[4]: continue
        extra = [x for x in v[14:22] if x and not re.fullmatch(r'[A-Z]\d\d[A-Z]{2}\d\d', x) and x not in ('®', '\\')]
        k = v[5].upper()
        cls = 'U' if k.startswith('UN') else 'A' if k.startswith('A') else 'R' if k.startswith('R') else ''
        out.append(dict(code=v[4], c1=chap(v[0]), c2=chap(v[1]), c3=chap(v[2]), cls=cls, tag=v[6].upper(), unit=v[7].upper(),
                        form=v[8].upper(), item=v[9], sm=v[10].upper(), ing=v[11].upper(), atc=v[12].upper().replace(' ', ''),
                        tn_raw=' , '.join([v[13]] + extra)))
    return out

# ---------- forms ----------
FORMS = [  # (raw startswith/equals, code, English label)
    ('E/E/DROPS', 'eye', 'Eye/ear drops'), ('E/N/', 'eye', 'Eye/nose drops'), ('N/E', 'nas', 'Nose/ear drops'),
    ('E/DROPS', 'eye', 'Eye drops'), ('E/OINT', 'eye', 'Eye ointment'), ('E/GEL', 'eye', 'Eye gel'),
    ('N/SPRAY', 'nas', 'Nasal spray'), ('NASAL SPRAY', 'nas', 'Nasal spray'), ('N/DROPS', 'nas', 'Nasal drops'), ('N/GEL', 'nas', 'Nasal gel'),
    ('O/DROPS', 'syr', 'Oral drops'), ('ORAL DROPS', 'syr', 'Oral drops'), ('O/SOLUTION', 'syr', 'Oral solution'), ('O/GEL', 'top', 'Oral gel'), ('O/OINT', 'top', 'Oral ointment'),
    ('ORAL GRANULES', 'sach', 'Oral granules'), ('ORAL DOSE', 'syr', 'Oral dose'),
    ('INHALATION SOLUTION', 'inh', 'Inhalation solution'), ('INH', 'inh', 'Inhaler'),
    ('INJ', 'inj', 'Injection'), ('IMPLANT', 'inj', 'Implant'),
    ('TAB/CAPLET', 'tab', 'Tablets'), ('TAB/CAP', 'tab', 'Tablets/capsules'), ('CAPS/OVULE', 'top', 'Vaginal capsules'),
    ('CAP/TAB', 'cap', 'Capsules/tablets'), ('CAPS/', 'cap', 'Capsules/tablets'), ('CAP', 'cap', 'Capsules'),
    ('LIQUID TAB', 'tab', 'Tablets'), ('VELOTAB', 'tab', 'Orodispersible tablets'), ('TAB', 'tab', 'Tablets'),
    ('LOZENGES', 'tab', 'Lozenges'), ('GUM', 'tab', 'Chewing gum'), ('STRIPS', 'tab', 'Oral strips'),
    ('SUSP', 'syr', 'Suspension'), ('SYRUP', 'syr', 'Syrup'), ('LIQUID GAS', 'inh', 'Gas for inhalation'), ('LIQUID', 'syr', 'Oral liquid'),
    ('DROPS', 'syr', 'Drops'), ('SOLUTION', 'syr', 'Solution'), ('R.SOLUTION', 'supp', 'Rectal solution'),
    ('V. PESSARIES', 'top', 'Vaginal pessaries'), ('V.', 'top', 'Vaginal preparation'), ('VAGINAL', 'top', 'Vaginal ring'), ('PESSARIES', 'top', 'Pessaries'),
    ('SUPP', 'supp', 'Suppositories'), ('CREAM', 'top', 'Cream'), ('OINT/GEL', 'top', 'Ointment/gel'), ('OINT', 'top', 'Ointment'),
    ('LOTION/GEL', 'top', 'Lotion/gel'), ('LOTION', 'top', 'Lotion'), ('S.LOTION', 'top', 'Scalp lotion'), ('SCALP', 'top', 'Scalp lotion'),
    ('GEL', 'top', 'Gel'), ('SHAMPOO', 'top', 'Shampoo'), ('DENTAL PASTE', 'top', 'Dental paste'), ('SPRAY', 'top', 'Spray'),
    ('PATCH', 'top', 'Patches'), ('SYSTEM', 'top', 'Delivery system'),
    ('GRANUL', 'sach', 'Granules'), ('POWDER', 'sach', 'Powder'),
]
def form_of(raw, c1):
    raw = raw.strip()
    for k, c, lab in FORMS:
        if raw == k or raw.startswith(k):
            code, label = c, lab
            break
    else:
        code, label = 'other', raw.title() or 'Other'
    if c1 == 'EYE' and code in ('syr', 'top'): code = 'eye'
    if c1 == 'EAR, NOSE AND OROPHARYNX' and code == 'syr': code = 'eye'
    if c1 == 'DERMATOLOGICAL DRUGS' and code == 'syr': code = 'top'
    return code, label

# ---------- strength ----------
UNIT = {'MILLIONIU': 'million IU', 'MILLION': 'million IU', 'MIU': 'million IU', 'MG': 'mg', 'MCG': 'mcg', 'G': 'g', 'GM': 'g', 'ML': 'mL', 'IU': 'IU', 'MIU': 'MIU', 'U': 'units', 'UNITS': 'units', 'UNIT': 'units', '%': '%', 'MMOL': 'mmol', 'MEQ': 'mEq', 'L': 'L', 'MICROGRAM': 'mcg', 'MICROGRAMS': 'mcg'}
SRX = re.compile(r'(\d+(?:[.,]\d+)?(?:\s*[-/]\s*\d+(?:[.,]\d+)?)?)\s*(MILLION\s*IU|MILLION|M\s*IU|MG|MCG|MICROGRAMS?|GM|G|IU|MIU|UNITS?|U|%|MMOL|MEQ)(?![A-Z])(?:\s*/\s*(\d+(?:\.\d+)?)?\s*(ML|L|G|DOSE|ACTUATION|H|HR|24\s*H))?', re.I)
def strength_of(item):
    s = item.upper().replace('O.5', '0.5')
    out = []
    for m in SRX.finditer(s):
        num = m.group(1).replace(' ', '')
        if ',' in num and re.fullmatch(r'\d{1,3}(,\d{3})+', num): num = num.replace(',', '')
        u = UNIT.get(m.group(2).upper().replace(' ', ''), m.group(2).lower())
        txt = f"{num} {u}"
        if m.group(4):
            per = m.group(4).upper().replace(' ', '')
            per = {'ML': 'mL', 'L': 'L', 'G': 'g', 'DOSE': 'dose', 'ACTUATION': 'dose', 'H': 'h', 'HR': 'h', '24H': '24 h'}.get(per, per.lower())
            txt += f"/{m.group(3) + ' ' if m.group(3) and m.group(3) != '1' else ''}{per}"
        if txt not in out: out.append(txt)
    return ' / '.join(out[:3])

# ---------- brands ----------
JUNK = re.compile(r'\b(EXTENDED RELEASE|FILM COATED|TABLETS?|CAPSULES?|PENFILL|PENFIL|FLEXPEN|FLEX PEN|CARTRIDGES?|CARTRIDE|CARTIDGE|VIALS?|SOLOSTAR|PFS|PRE-?FILLED( SYRINGE)?|AMP(OULE)?S?|\d+\s*IU/ML|\d+IU/ML)\b', re.I)
BAD = {'NOTREGISTERED', 'NOTREG', 'NOTREGESTERED', 'GLUCONATE', 'LEUCOVORIN', 'CALCIUMFOLINATE', 'CYANOCOBALAMIN', 'FERROUSGLUCONATE',
       'POTASSIUMCHLORIDE', 'AMPHOTRECINB', 'PHOTERICINB', 'GENERIC', 'GENERICS', 'NA', 'NIL', 'NONE', 'MULTI', 'ANY', 'ALL', 'TENDER', 'LOCAL'}
def title(s):
    if re.search(r'[a-z]', s): return re.sub(r'\b[A-Z]{4,}\b', lambda m: m.group(0)[0] + m.group(0)[1:].lower(), s.strip())
    def w(x):
        if re.fullmatch(r'[A-Z]{1,3}\d*', x) and len(x) <= 3: return x   # keep short codes: R, N, XR, D3
        return x[:1] + x[1:].lower()
    return re.sub(r"[A-Z][A-Z0-9']*", lambda m: w(m.group(0)), s)
def brands(raw, gname_norms, gname_first=()):
    out, seen = [], set()
    raw = re.sub(r'(?<=[A-Za-z]{4})\.(?=[A-Za-z]{4})', ',', raw)
    for x in re.split(r'[,،;]|\s{3,}| / ', raw):
        x = re.sub(r'\s*\(.*$', '', x)
        x = x.replace('®', ' ').replace('\\', ' ').replace('™', ' ')
        x = JUNK.sub(' ', x)
        x = re.sub(r'\s+', ' ', x).strip(' .-*()/')
        n = norm(x)
        if len(n) < 2 or n in BAD or n in gname_norms or n.isdigit(): continue
        if n in seen: continue
        if ' ' not in x.strip() and any(len(fw) >= 7 and n[:7] == fw[:7] and len(n) >= len(fw) - 1 for fw in gname_first): continue
        seen.add(n); out.append(title(x))
    return out

# ---------- map ----------
def parse_map():
    from src_jfda_map import MAP
    ing, new, row, brand = {}, {}, {}, {}
    hdr = ('', '')
    for ln in MAP.strip('\n').split('\n'):
        if not ln.strip(): continue
        if ln.startswith('=='):
            a, _, b = ln[2:].partition('|'); hdr = (a.strip(), b.strip()); continue
        if ln.startswith('@'):
            c, t = ln[1:].split('|'); row[c.strip()] = t.strip(); continue
        if ln.startswith('!'):
            b, t = ln[1:].split('|'); brand[norm(b)] = t.strip(); continue
        p = ln.split('|')
        if ln.startswith('+'):
            gid, en, ar = p[0][1:], p[1], p[2]; opts = p[3] if len(p) > 3 else ''; key = None
        elif p[1].startswith('='):
            ing[p[0].strip().upper()] = p[1][1:].strip(); continue
        else:
            key, gid, en, ar = p[0].strip().upper(), p[1], p[2], p[3]; opts = p[4] if len(p) > 4 else ''
        o = dict(x.split('=', 1) for x in opts.split(';') if x)
        cen, car = (o['cls'].split('~') if 'cls' in o else hdr)
        assert gid not in new, gid
        new[gid] = dict(id=gid, n=en.strip(), ar=ar.strip(), c=cen.strip(), ca=car.strip(), l=o.get('l', 'rx'),
                        fl=[x for x in o.get('f', '').split(',') if x], parts=[x for x in o.get('parts', '').split(',') if x])
        if key is not None: ing[key] = gid
    return ing, new, row, brand

SYS1 = {'GASTRO-INTESTINAL SYSTEM': 'gi', 'CARDIOVASCULAR SYSTEM': 'cvs', 'RESPIRATORY SYSTEM': 'resp', 'CENTRAL NERVOUS SYSTEM': 'cns',
        'INFECTIONS': 'inf', 'ENDOCRINE SYSTEM': 'endo', 'MUSCULOSKELETAL DRUGS': 'msk', 'EYE': 'eye', 'EAR, NOSE AND OROPHARYNX': 'ent',
        'DERMATOLOGICAL DRUGS': 'derm', 'VACCINES AND IMMUNOGLOBULINS': 'vacc', 'ANAESTHETICS': 'anes', 'ANTIDOTES AND ANTIVENOMS': 'tox',
        'DIAGNOSTICS': 'diag'}
def sys_of(r):
    c1, c2 = r['c1'], r['c2']
    if c1 in SYS1:
        s = SYS1[c1]
        if s == 'cvs' and re.search(r'ANTICOAG|ANTIPLATELET|FIBRINOLY', c2): return ['cvs', 'heme']
        return [s]
    if c1.startswith('OBSTETRICS'): return ['gu'] if c2.startswith('GENITOURINARY') else ['obs']
    if c1.startswith('IMMUNOMODULATORS'):
        if re.search(r'IMMUNOSUPP|IMMUNOSTIM', c2): return ['immuno']
        if 'BONE' in c2: return ['msk']
        return ['onco']
    if c1.startswith('NUTRITION'):
        if 'FLUID' in c2: return ['renal']
        if re.search(r'ANAEM|BLOOD', c2): return ['heme']
        return ['nutr']
    return []

# flags from ATC for new pages (conservative)
ATCF = [(r'^B01A[BEF]', 'ac'), (r'^B01AC', 'bleed'), (r'^B01AD', 'bleed'), (r'^M01A', 'nsaid'), (r'^C09[ACD]', 'raas'), (r'^C09[ACD]', 'hyperk'),
        (r'^C07', 'bb'), (r'^J01MA', 'fq'), (r'^A10B[BD]02', 'hypogly'), (r'^A10A', 'hypogly'), (r'^L01[ABCD]', 'myelo'), (r'^L01XA', 'myelo'),
        (r'^N05B[AB]', 'cns'), (r'^N05C', 'cns'), (r'^N02A', 'cns'), (r'^N01AH', 'cns'), (r'^N06A[BX]', 'sero'), (r'^H02A', 'steroid')]

def main(src):
    rows = read_rows(src)
    ing_map, new, row_map, brand_map = parse_map()
    # existing pages
    import importlib
    gens = {}
    for mod in ('src_generics', 'src_x01_otc'):
        m = importlib.import_module(mod)
        for l in m.GEN.strip().split('\n'):
            p = l.split('|')
            gens[p[0]] = dict(id=p[0], n=p[1], aka=[x for x in p[8].split(',') if x], parts=[x for x in p[9].split(',') if x])
    idx = {}
    for g in gens.values():
        for k in (g['id'], g['n'], g['n'].split(' (')[0]): idx.setdefault(norm(k), g['id'])
    for g in gens.values():
        if g['parts']: continue
        for k in g['aka']: idx.setdefault(norm(k), g['id'])
    allids = set(gens) | set(new)
    miss, out = [], []
    nforms = collections.defaultdict(set); nsys = collections.defaultdict(list); natc = collections.defaultdict(set)
    for r in rows:
        gid = row_map.get(r['code']) or ing_map.get(r['ing']) or idx.get(norm(r['ing']))
        if not gid or gid not in allids:
            miss.append((r['code'], r['ing'], gid)); continue
        fc, flab = form_of(r['form'], r['c1'])
        g = gens.get(gid) or new.get(gid)
        gnorms = {norm(g['n']), norm(g['n'].split(' (')[0]), norm(r['ing'])}
        nr = r['sm'].startswith('NOT') or 'NOTREGISTERED' in norm(r['tn_raw'])
        gfirst = {norm(re.split(r'[ /(]', x.strip())[0]) for x in (g['n'], r['ing']) if x.strip()}
        tn = brands(r['tn_raw'], gnorms, gfirst)
        bt = {b: brand_map[norm(b)] for b in tn if norm(b) in brand_map}
        out.append(dict(c=r['code'], ch=[r['c1'], r['c2'], r['c3']], k=r['cls'], t=r['tag'], u=r['unit'], fr=r['form'], fc=fc, fl=flab,
                        it=r['item'], st=strength_of(r['item']), g=gid, atc=r['atc'], nr=1 if nr else 0, tn=tn, bt=bt))
        nforms[gid].add(fc)
        for s in sys_of(r):
            if s not in nsys[gid]: nsys[gid].append(s)
        if re.fullmatch(r'[A-Z]\d\d[A-Z0-9]*', r['atc'] or ''): natc[gid].add(r['atc'])
    if miss:
        for m in miss: print('UNMAPPED', m)
        raise SystemExit(1)
    unused = [k for k in new if k not in nforms]
    if unused: print('defined but unused:', unused)
    for g in new.values():
        for p in g['parts']: assert p in allids, (g['id'], p)
    # GEN lines for new pages
    gl, cls = [], {}
    for gid, g in new.items():
        if gid not in nforms: continue
        fl = set(g['fl'])
        for a in natc[gid]:
            for rx, f in ATCF:
                if re.match(rx, a): fl.add(f)
        forms = sorted(nforms[gid] - {'other'}) or ['other']
        aka = sorted(natc[gid])
        gl.append('|'.join([gid, g['n'], g['ar'], g['c'], ','.join(nsys[gid]), ','.join(forms), g['l'], ','.join(sorted(fl)), ','.join(aka), ','.join(g['parts'])]))
        cls[g['c']] = g['ca']
    txt = ('# Generated by jfda_import.py from the JFDA drug list (Q2 2024) and src_jfda_map.py — do not edit by hand.\n'
           'GEN = r"""\n' + '\n'.join(gl) + '\n"""\n\nCLS_AR = ' + json.dumps(cls, ensure_ascii=False, indent=0) + '\n')
    (HERE / 'src_x02_jfda.py').write_text(txt, encoding='utf-8')
    json.dump(dict(v='Q2-2024', src='JFDA drug list (opendata.gov.jo, "OTC Drug list" 2024)', rows=out),
              open(HERE / 'src_jfda_list.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    nb = sum(len(r['tn']) for r in out)
    print(f'rows {len(out)}  new pages {len(gl)}  brand mentions {nb}  unique brands {len({(b, r["g"]) for r in out for b in r["tn"]})}')
    print('forms other:', collections.Counter(r['fr'] for r in out if r['fc'] == 'other'))

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/jfda_in/otc2024.xls')
