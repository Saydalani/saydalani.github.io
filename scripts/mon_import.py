"""Import the Jordan distributor records (Monitoreen directory, via Saydalani_Jordan_v5) and Altibbi Arabic names.

  python3 mon_import.py path/to/Tables

Writes
  src_monitoreen.json – one row per record: page id, brand, strength, form, pack, manufacturer, country, distributor, links
  src_x03_mon.py      – pages for ingredients that had no page yet
  src_altibbi_ar.json – Arabic brand names (Altibbi) for brands we list
"""
import csv, json, re, sys, pathlib, collections, importlib
HERE = pathlib.Path(__file__).resolve().parent
if (HERE.parent / 'source').is_dir(): HERE = HERE.parent / 'source'
sys.path.insert(0, str(HERE))
from src_atc2 import ATC2

def norm(s): return re.sub(r'[^a-z0-9]', '', s.lower())
def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
SALT = r'\b(hcl|hydrochloride|hydrobromide|hbr|maleate|besylate|besilate|mesylate|mesilate|tartrate|bitartrate|succinate|fumarate|citrate|acetate|dihydrate|monohydrate|trihydrate|sesquihydrate|anhydrous|micronized|micronised|bp|usp|ph\.?\s?eur|cilexetil|medoxomil|dipropionate|propionate|furoate|valerate|disodium|sodium|potassium|calcium|magnesium|hyclate|pamoate|bromide|phosphate|sulphate|sulfate|tosylate|tromethamine|axetil|pivoxil|trometamol|as)\b'

def split_comp(txt):
    t = re.sub(r'\([^)]*\)', ' ', txt)
    parts, depth, cur = [], 0, ''
    for ch in t:
        if ch in ',+' and depth == 0: parts.append(cur); cur = ''
        else: cur += ch
    parts.append(cur)
    out = []
    for p in parts:
        name = re.split(r'\s\d|(?<=[\s(])\d|^\d', p.strip(), maxsplit=1)[0]
        name = re.sub(r'\b(mg|mcg|g|ml|iu|%|w/w|w/v)\b.*$', '', name, flags=re.I).strip(' .,-/')
        if len(name) >= 3 and norm(re.sub(SALT, ' ', name, flags=re.I)) not in [norm(re.sub(SALT, ' ', o, flags=re.I)) for o in out]: out.append(name)
    return out

def strength(txt):
    t = re.sub(r'\([^)]*\)', ' ', txt)
    m = re.findall(r'(\d+(?:\.\d+)?(?:\s*[-/]\s*\d+(?:\.\d+)?)?\s*(?:milligram|microgram|mg|mcg|µg|gm|g|iu|i\.u|units?|%)\b(?:\s*/\s*(?:\d+(?:\.\d+)?\s*)?(?:ml|g|gm|tab(?:let)?|cap(?:sule)?|puff|dose|actuation|h|hr|unt|vial|amp))?)', t, flags=re.I)
    out = []
    for x in m:
        x = re.sub(r'\s+', ' ', x.strip())
        x = re.sub(r'(?i)milligram', 'mg', x); x = re.sub(r'(?i)microgram', 'mcg', x); x = re.sub(r'(?i)\bgm\b', 'g', x)
        x = re.sub(r'(?i)/\s*1\s*(tab(let)?|cap(sule)?|unt)\b', '', x)
        x = re.sub(r'(?i)(\d)\s*(mg|mcg|g|iu|%|ml)', r'\1 \2', x)
        x = re.sub(r'(?i)\bml\b', 'mL', x); x = re.sub(r'(?i)\bMG\b', 'mg', x); x = re.sub(r'(?i)\bMCG\b', 'mcg', x); x = re.sub(r'(?i)\biu\b', 'IU', x)
        if x not in out: out.append(x)
    return ' + '.join(out[:4])

FORM = {'أقراص': ('tab', 'Tablets'), 'كبسولات': ('cap', 'Capsules'), 'حقن أو تسريب': ('inj', 'Injection'), 'قارورة': ('inj', 'Vial'),
        'أمبولات': ('inj', 'Ampoules'), 'معلّق': ('syr', 'Suspension'), 'معلّق فموي': ('syr', 'Oral suspension'), 'شراب': ('syr', 'Syrup'),
        'كريم': ('top', 'Cream'), 'قطرات': ('syr', 'Drops'), 'مرهم': ('top', 'Ointment'), 'تحاميل': ('supp', 'Suppositories'), 'جل': ('top', 'Gel'),
        'محلول': ('syr', 'Solution'), 'محلول فموي': ('syr', 'Oral solution'), 'استنشاق': ('inh', 'Inhalation'), 'بخاخ': ('nas', 'Spray'),
        'أكياس': ('sach', 'Sachets'), 'لصقات': ('top', 'Patches'), 'بويضات أو تحاميل مهبلية': ('top', 'Vaginal pessaries'), 'لوشن': ('top', 'Lotion'),
        'مسحوق': ('sach', 'Powder'), 'أقراص مص': ('tab', 'Lozenges'), 'أقراص فوّارة': ('tab', 'Effervescent tablets'), 'حبيبات': ('sach', 'Granules')}
FW = r'\b(film[- ]?coated|f\.?\s?c\.?|tablets?|tabs?|caplets?|capsules?|caps?|syrup|suspension|susp|oral|drops?|cream|ointment|oint|gel|vials?|amps?|ampoules?|ampules?|injection|inj|infusion|solution|sol|powder|for|reconstitution|eye|ear|nasal|nose|spray|sachets?|suppositor(?:y|ies)|supp|chewable|effervescent|lotion|emulsion|elixir|granules|pfs|pre-?filled|syringes?|pen|ml|mg|gm|mcg|iu|w/w|w/v|bp|usp|and|with|solvent|concentrate|dispersible|orodispersible|plain|forte\b(?=.*\d))\b'
def base_brand(name):
    n = re.sub(r'\([^)]*\)', ' ', name)
    n = re.sub(r'\d+(?:[.,]\d+)?\s*(?:%|mg|mcg|g|gm|ml|iu|µg)?(?:\s*/\s*\d*(?:[.,]\d+)?\s*(?:mg|ml|g|mcg|%)?)*', ' ', n, flags=re.I)
    n = re.sub(FW, ' ', n, flags=re.I)
    n = re.sub(r'[/&+\-_.,]+\s*$', '', re.sub(r'\s+', ' ', n)).strip(' -./,&+_')
    n = re.sub(r'\s+', ' ', n).strip()
    if not n: n = name.strip()
    if not re.search(r'[a-z]', n): n = ' '.join(w[:1] + w[1:].lower() if len(w) > 3 else w for w in n.split())
    return n

def main(tables):
    T = pathlib.Path(tables)
    rows = list(csv.DictReader(open(T / 'Jordan.csv', encoding='utf-8-sig')))
    ingr = list(csv.DictReader(open(T / 'Altibbi_Ingredients.csv', encoding='utf-8-sig')))
    brands = list(csv.DictReader(open(T / 'Altibbi_Brands.csv', encoding='utf-8-sig')))
    AR = {}
    for r in ingr:
        en, ar = r['الاسم العلمي EN'].strip(), r['الاسم العلمي AR'].strip()
        if en and ar and ',' not in en: AR.setdefault(norm(en), ar)
    # existing pages
    gens = {}
    for mod in ('src_generics', 'src_x01_otc', 'src_x02_jfda'):
        m = importlib.import_module(mod)
        for l in m.GEN.strip().split('\n'):
            p = l.split('|'); gens[p[0]] = dict(id=p[0], n=p[1], aka=[x for x in p[8].split(',') if x], parts=[x for x in p[9].split(',') if x])
    atc2g = collections.defaultdict(list)
    for r in json.load(open(HERE / 'src_jfda_list.json', encoding='utf-8'))['rows']:
        a = r['atc'];
        if re.fullmatch(r'[A-Z]\d\d[A-Z]{2}\d\d', a or '') and r['g'] not in atc2g[a]: atc2g[a].append(r['g'])
    for g in gens.values():
        for a in g['aka']:
            if re.fullmatch(r'[A-Z]\d\d[A-Z]{2}\d\d', a) and g['id'] not in atc2g[a]: atc2g[a].append(g['id'])
    def key(names): return '+'.join(sorted(re.sub(r'e$', '', norm(re.sub(SALT, ' ', x, flags=re.I))) for x in names))
    nidx = {}
    for g in gens.values():
        nm = [x.strip() for x in g['n'].split(' (')[0].split('/')]
        nidx.setdefault(key(nm), g['id']); nidx.setdefault(key([' '.join(nm)]), g['id']); nidx.setdefault(key([' '.join(reversed(nm))]), g['id'])
        if not g['parts']:
            for k in g['aka'] + [g['n']]: nidx.setdefault(key([k]), g['id'])
    new = {}; out = []
    for r in rows:
        atc = re.sub(r'\s', '', r['ATC'].upper())
        comps = split_comp(r['المادة الفعالة والتركيز كما وردا'])
        if not comps: comps = [base_brand(r['الاسم التجاري'])]
        k = key(comps); gid = None
        cands = atc2g.get(atc, []) if re.fullmatch(r'[A-Z]\d\d[A-Z]{2}\d\d', atc) else []
        nk = nidx.get(k) or (nidx.get(key([' '.join(comps)])) if len(comps) > 1 else None)
        ncomp = lambda gg: len((gens.get(gg) or new.get(gg) or {'n': ''})['n'].split(' (')[0].split('/'))
        cands = [c for c in cands if ncomp(c) == len(comps)]
        if nk and (nk in cands or not cands): gid = nk
        elif len(cands) == 1 and (len(comps) == 1 or not re.search(r'5\d$', atc)): gid = cands[0]
        elif cands and len(comps) == 1: gid = cands[0]
        if not gid: gid = nk
        if not gid:
            disp = [re.sub(r'\s+', ' ', re.sub(SALT + r'(?=\s|$)', ' ', c, flags=re.I)).strip().title() or c.title() for c in comps]
            disp = [re.sub(r'\b(Iii|Ii|Iv)\b', lambda m: m.group(0).upper(), d) for d in disp]
            nid = slug(' '.join(disp))[:60] or 'x'
            if nid in gens and nid not in new: nid = nid + '-m'
            e = new.get(nid)
            if not e:
                arn = [AR.get(norm(c)) or AR.get(norm(re.sub(SALT, ' ', c, flags=re.I))) for c in comps]
                a2 = ATC2.get(atc[:3])
                e = new[nid] = dict(id=nid, n=' / '.join(disp), ar=' / '.join(arn) if all(arn) else '', atc=set(), f=set(),
                                    cls=a2[0] if a2 else 'Medicine', cla=a2[1] if a2 else 'دواء', s=a2[2] if a2 else '')
            nidx[k] = nid; gid = nid
        if gid in new:
            if re.fullmatch(r'[A-Z]\d\d[A-Z0-9]*', atc): new[gid]['atc'].add(atc)
            if not new[gid]['s'] and ATC2.get(atc[:3]):
                a2 = ATC2[atc[:3]]; new[gid].update(cls=a2[0], cla=a2[1], s=a2[2])
        fc, fl = FORM.get(r['الشكل المستنتج'], ('other', ''))
        if gid in new and fc != 'other': new[gid]['f'].add(fc)
        out.append(dict(g=gid, b=base_brand(r['الاسم التجاري']), raw=r['الاسم التجاري'].strip(), st=strength(r['المادة الفعالة والتركيز كما وردا']),
                        ing=r['المادة الفعالة والتركيز كما وردا'].strip(), fc=fc, fl=fl, pk=r['العبوة'].strip(), mk=r['المصنّع'].strip(), cy=r['البلد'].strip(),
                        ag=r['الموزّع بالعربية'].strip(), agE=r['الموزّع بالإنجليزية'].strip(), id=r['معرّف الدليل'].strip(), ph=r['صفحة المنتج'].strip(),
                        atc=atc))
    # corrections: merge duplicates into existing pages, fix names
    from src_mon_fix import MERGE, NAME, AR as ARF
    allid = set(gens) | set(new)
    for r in out:
        t = MERGE.get(r['g'])
        if t and t in allid and t != r['g']: r['g'] = t
    for k, t in MERGE.items():
        if t and t in allid and k in new:
            if t in new: new[t]['f'] |= new[k]['f']; new[t]['atc'] |= new[k]['atc']
            del new[k]
    for k, (en, ar) in NAME.items():
        if k in new: new[k]['n'], new[k]['ar'] = en, ar
    for k, ar in ARF.items():
        if k in new: new[k]['ar'] = ar
    from src_mon_fix import RENAME
    for k, t in RENAME.items():
        if k not in new: continue
        assert t not in gens, t
        e = new.pop(k)
        if t in new: new[t]['f'] |= e['f']; new[t]['atc'] |= e['atc']
        else: e['id'] = t; new[t] = e
        for r in out:
            if r['g'] == k: r['g'] = t
    # GEN for new pages
    gl, cls = [], {}
    for e in new.values():
        ar = e['ar'] or e['n']
        from src_mon_fix import CLSFIX
        lg, fl = '', ''
        if e['id'] in CLSFIX:
            v = CLSFIX[e['id']]
            e['cls'], e['cla'], lg, fl = v[:4]
            if len(v) > 4 and v[4]: e['s'] = v[4]          # optional body-system override
            if len(v) > 5 and v[5]: e['f'] = set(v[5].split(','))  # optional dosage-form override
        gl.append('|'.join([e['id'], e['n'], ar, e['cls'], e['s'], ','.join(sorted(e['f'])) or 'other', lg, fl, ','.join(sorted(e['atc'])), '']))
        cls[e['cls']] = e['cla']
    txt = ('# Generated by mon_import.py from the Jordan distributor records (Monitoreen) – do not edit by hand.\n'
           'GEN = r"""\n' + '\n'.join(gl) + '\n"""\n\nCLS_AR = ' + json.dumps(cls, ensure_ascii=False, indent=0) + '\n')
    (HERE / 'src_x03_mon.py').write_text(txt, encoding='utf-8')
    json.dump(dict(v='2026-12', src='Monitoreen Jordan directory (via Saydalani_Jordan_v5)', rows=out),
              open(HERE / 'src_monitoreen.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    # Arabic brand names
    want = {norm(r['b']) for r in out}
    BA = {}
    for b in brands:
        en, ar = b['الاسم التجاري EN'].strip(), b['الاسم التجاري AR'].strip()
        if not en or not ar: continue
        n1 = norm(base_brand(en))
        if n1 in want and n1 not in BA: BA[n1] = re.sub(r'\s*\(.*?\)\s*', ' ', ar).strip()
    json.dump(BA, open(HERE / 'src_altibbi_ar.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    noar = sum(1 for e in new.values() if not e['ar'])
    print(f"records {len(out)}  matched to existing pages {sum(1 for r in out if r['g'] not in new)}  new pages {len(new)} (no Arabic name {noar})  arabic brand names {len(BA)}")

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/v5/x/Tables')
