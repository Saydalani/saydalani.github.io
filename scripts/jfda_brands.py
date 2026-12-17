"""Trade names that JFDA lists with a public (pharmacy) price but that Saydalani does not have yet.

Reads the JFDA search dump (data/jfda/jfda_api_dump.json, collected from a Jordanian
connection) and maps each priced row to a Saydalani generic by its ingredients (and ATC
code as a fallback).  Writes src_jfda_brands.json, which build.py turns into products.

Run after build.py has produced data.json:  python3 jfda_brands.py path/to/jfda_api_dump.json
"""
import json, pathlib, re, sys, collections

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import photo_tags as pt                      # ingredient-name → generic resolver
from mon_import import base_brand

FORMS = [(r'\b(e/?d|eye|ophth|eye ?drops?)\b', 'eye', 'Eye drops'),
         (r'\b(n/?s|nasal|nose)\b', 'nas', 'Nasal spray/drops'),
         (r'\b(inj|injection|amp|amps|ampoules?|vial|vials|syringe|pfs|pen|infusion|i\.?v\.?|i\.?m\.?)\b', 'inj', 'Injection'),
         (r'\b(supp|suppositor(y|ies)|ovules?|pessar(y|ies))\b', 'supp', 'Suppositories'),
         (r'(?<![a-z])(cap|caps|capsules?)\b', 'cap', 'Capsules'),
         (r'(?<![a-z])(tab|tabs|tablets?|caplets?|lozenges?|f\.?c\.?)\b', 'tab', 'Tablets'),
         (r'\b(syrup|syr|susp|suspension|oral drops|drops|elixir|oral solution|solution)\b', 'syr', 'Oral liquid'),
         (r'\b(sach|sachets?|granules|powder|eff)\b', 'sach', 'Sachets/powder'),
         (r'\b(inhaler|inh|evohaler|diskus|turbuhaler|respules|nebul\w*|accuhaler|ellipta)\b', 'inh', 'Inhaler'),
         (r'\b(cream|oint|ointment|gel|lotion|shampoo|foam|spray|paste|patch(es)?|wash)\b', 'top', 'Topical')]

def form_of(*txt):
    t = ' '.join(x for x in txt if x).lower()
    for rx, fc, fl in FORMS:
        if re.search(rx, t): return fc, fl
    return 'other', 'Other'

def bn(x): return re.sub(r'[^a-z0-9]', '', (x or '').lower())

def main(dump_path):
    d = json.load(open(HERE / 'data.json', encoding='utf-8'))
    G = {g['id']: g for g in d['g']}
    # resolver built the same way as photo_tags.main
    single_en, combo = {}, {}
    for g in d['g']:
        parts = [p.strip() for p in g['n'].split(' (')[0].split(' / ')]
        if len(parts) == 1:
            k = pt.en_norm(parts[0])
            if k: single_en.setdefault(k, g['id'])
            for a in g.get('aka', []):
                if not re.fullmatch(r'[A-Z]\d\d[A-Z]{0,2}\d{0,2}', a): single_en.setdefault(pt.en_norm(a), g['id'])
    import difflib
    def en_one(x):
        k = pt.en_norm(x)
        if not k or k in pt.BLOCK: return None
        if k in single_en: return single_en[k]
        if len(k) >= 7:
            m = difflib.get_close_matches(k, single_en.keys(), n=1, cutoff=0.9)
            if m: return single_en[m[0]]
        return None
    for g in d['g']:
        parts = [p.strip() for p in g['n'].split(' (')[0].split(' / ')]
        if len(parts) > 1:
            ids = [en_one(p) for p in parts]
            if all(ids) and len(set(ids)) == len(ids): combo.setdefault(frozenset(ids), g['id'])
    atc2g = collections.defaultdict(set)
    for g in d['g']:
        for a in g.get('atc', []): atc2g[a].add(g['id'])

    def resolve(ingr, atc):
        parts = [re.sub(r'\s+\d[\d.,]*\s*(mg|mcg|µg|g|ml|%|iu|units?|mmol|meq)\b.*$', '', p, flags=re.I).strip()
                 for p in re.split(r',\s*', ingr or '') if p.strip()]
        parts = [p for p in parts if p]
        gid = None
        if len(parts) == 1: gid = en_one(parts[0])
        elif parts:
            ids = [en_one(p) for p in parts]
            if all(ids) and len(set(ids)) == len(ids): gid = combo.get(frozenset(ids))
        if gid is None and atc and len(atc2g.get(atc, ())) == 1:
            gid = next(iter(atc2g[atc]))
        return gid

    have = collections.defaultdict(set)
    for p in d['p']:
        if not p.get('jf'): have[bn(p['n'])].add(p['g'])   # ignore products this script made last time
    dump = json.load(open(dump_path, encoding='utf-8'))
    F = dump['fields']
    out = collections.OrderedDict(); skipped = collections.Counter()
    for x in dump['rows']:
        r = dict(zip(F, x))
        if not r.get('DRG_TAXED_JORD_CITIZEN_PRICE'): skipped['no public price'] += 1; continue
        gid = resolve(r['INGREDIENTS'], (r.get('ATCCODE') or '').replace(' ', ''))
        if not gid: skipped['ingredient not mapped'] += 1; continue
        name = re.sub(r'\s+', ' ', r['DRG_DESC_L']).strip()
        b = base_brand(name)
        b = re.sub(r'\b(f\.?c|e/d|n/s|fct)\b\.?', ' ', b, flags=re.I).replace('®', '')
        b = re.sub(r'\s+', ' ', b).strip(' -./')
        if not b or len(bn(b)) < 3: skipped['no brand'] += 1; continue
        if b.isupper() or b.islower(): b = ' '.join(w[:1].upper() + w[1:].lower() if len(w) > 3 else w for w in b.split())
        gname = bn(G[gid]['n'].split(' (')[0])
        if bn(b)[:6] == gname[:6]: skipped['generic-named'] += 1; continue
        k = bn(b)
        if k in have:
            skipped['already in app' if gid in have[k] else 'name used by another drug'] += 1; continue
        conc = re.sub(r'\s+', ' ', (r.get('DRG_CONCENTRATE') or '')).strip()
        fc, fl = form_of(name, re.sub(r'\bBOT\b', '', conc))
        m = re.search(r'(\d+(?:\.\d+)?)\s*(mg|mcg|µg|g|%|iu|units?)\b(?:\s*/\s*(\d+(?:\.\d+)?)?\s*(ml|g)\b)?', conc, re.I)
        st = ''
        if m and ',' not in conc:
            num_ = '%g' % float(m.group(1))
            st = f"{num_} {m.group(2).lower().replace('iu', 'IU')}".replace(' %', '%')
            if m.group(4): st += f"/{(m.group(3) or '1').rstrip('0').rstrip('.') if m.group(3) and '.' in m.group(3) else (m.group(3) or '1')} {m.group(4).lower()}"
            if st.endswith('/1 g') and 'mg' in st: pass
        e = out.setdefault((k, gid), dict(n=b, g=gid, co=r.get('COMPANY_DESC_A') or '', agent=r.get('STORES_DESC_L') or '', v=[]))
        vid = (st, fc)
        if not any((v['s'], v['fc']) == vid for v in e['v']):
            e['v'].append(dict(s=st, fc=fc, f=fl, jname=name))
    res = list(out.values())
    json.dump(res, open(HERE / 'src_jfda_brands.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('new trade names', len(res), 'variants', sum(len(e['v']) for e in res), dict(skipped))
    return res

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/pricerun/data/jfda/jfda_api_dump.json')
