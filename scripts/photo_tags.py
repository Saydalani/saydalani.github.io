"""Map the ingredient tags on reference photos (Drug Center = English, Altibbi = Arabic)
to Saydalani generic ids.  Writes src_photo_tags.json {tag: generic_id}.

Run after build.py has produced data.json:  python3 photo_tags.py [Tables dir]
"""
import csv, json, pathlib, re, sys, difflib

HERE = pathlib.Path(__file__).resolve().parent
SALT = r'\b(sodium|potassium|calcium|magnesium|hydrochloride|hcl|hydrobromide|sulfate|sulphate|maleate|besylate|besilate|mesylate|mesilate|citrate|fumarate|tartrate|succinate|acetate|phosphate|dihydrate|monohydrate|trihydrate|anhydrous|bromide|chloride|propionate|dipropionate|furoate|valerate|butyrate|nitrate|medoxomil|axetil|proxetil|pivoxil|disodium|dipotassium|base|micronized|micronised|usp|bp|eq|equivalent|to)\b'
SPELL = {'gentamycin': 'gentamicin', 'chammomile': 'chamomile', 'sulphamethoxazole': 'sulfamethoxazole',
         'paracetamol': 'paracetamol', 'acetaminophen': 'paracetamol', 'salbutamol': 'salbutamol', 'albuterol': 'salbutamol',
         'adrenaline': 'adrenaline', 'epinephrine': 'adrenaline', 'cefuroxim': 'cefuroxime', 'amoxycillin': 'amoxicillin',
         'clavulanic': 'clavulanate', 'clavulanicacid': 'clavulanate', 'hyoscine': 'hyoscine', 'butylscopolamine': 'hyoscine'}
AR_Q = r'(للعين|للعيون|للاذن|للأذن|للانف|للأنف|موضعي|موضعية|فموي|حقن|مهبلي|للجلد|شرجي|للاطفال|للأطفال|بالاستنشاق|استنشاق|عن طريق الفم|للاورام الخبيثة|ممتد المفعول)'

BLOCK = {'dimethecone', 'dimethicone', 'hepatitisavaccine', 'hydroxyprogesterone', 'probiotics', 'probiotic'}

def en_norm(x):
    x = x.lower()
    x = re.sub(r'\([^)]*\)', ' ', x)
    x = re.sub(SALT, ' ', x)
    x = re.sub(r'[^a-z]', '', x)
    return SPELL.get(x, x)

def ar_norm(x):
    x = re.sub(r'[\u064B-\u0652\u0670\u0640]', '', x)
    x = re.sub('[أإآ]', 'ا', x).replace('ة', 'ه').replace('ى', 'ي')
    x = re.sub(r'\([^)]*\)', ' ', x)
    x = re.sub(AR_Q, ' ', x)
    return re.sub(r'\s+', '', x)

def split_en(t): return [p for p in re.split(r'\s*(?:\+|,|&|/|\band\b|\bwith\b)\s*', t) if p.strip()]
def split_ar(t): return [p for p in re.split(r'\s*(?:\+|،|,|/|\sو\s|\sمع\s)\s*', t) if p.strip()]

def main(tables):
    d = json.load(open(HERE / 'data.json', encoding='utf-8'))
    G = d['g']
    single_en, single_ar, combo = {}, {}, {}
    for g in G:
        parts = [p.strip() for p in g['n'].split(' (')[0].split(' / ')]
        if len(parts) == 1:
            k = en_norm(parts[0])
            if k: single_en.setdefault(k, g['id'])
            for a in g.get('aka', []):
                if not re.fullmatch(r'[A-Z]\d\d[A-Z]{0,2}\d{0,2}', a):
                    single_en.setdefault(en_norm(a), g['id'])
            if g.get('ar') and ' / ' not in g['ar']: single_ar.setdefault(ar_norm(g['ar']), g['id'])
    def en_one(x):
        k = en_norm(x)
        if not k or k in BLOCK: return None
        if k in single_en: return single_en[k]
        if len(k) >= 7:
            m = difflib.get_close_matches(k, single_en.keys(), n=1, cutoff=0.88)
            if m: return single_en[m[0]]
        return None
    for g in G:
        parts = [p.strip() for p in g['n'].split(' (')[0].split(' / ')]
        if len(parts) > 1:
            ids = [en_one(p) for p in parts]
            if all(ids) and len(set(ids)) == len(ids): combo.setdefault(frozenset(ids), g['id'])
    # Altibbi Arabic ingredient name -> English name
    A2E = {}
    for r in csv.DictReader(open(pathlib.Path(tables) / 'Altibbi_Ingredients.csv', encoding='utf-8-sig')):
        en, ar = r['الاسم العلمي EN'].strip(), r['الاسم العلمي AR'].strip()
        if en and ar: A2E.setdefault(ar_norm(ar), en)
    def resolve(tag, kind):
        tag = tag.strip()
        if not tag: return None
        if kind == 'al':
            k = ar_norm(tag)
            if k in single_ar: return single_ar[k]
            if k in A2E:
                r = resolve_en(A2E[k])
                if r: return r
            ps = split_ar(tag)
            if len(ps) > 1:
                ids = []
                for p in ps:
                    kp = ar_norm(p)
                    i = single_ar.get(kp) or (en_one(A2E[kp]) if kp in A2E else None)
                    ids.append(i)
                if all(ids): return combo.get(frozenset(ids))
            return None
        return resolve_en(tag)
    def resolve_en(tag):
        ps = split_en(tag)
        if len(ps) == 1: return en_one(ps[0])
        ids = [en_one(p) for p in ps]
        if all(ids) and len(set(ids)) == len(ids): return combo.get(frozenset(ids))
        return None
    PH = json.load(open(HERE / 'src_photos.json', encoding='utf-8'))
    out, miss = {}, set()
    for kind, path, page, name, tag, mid in PH:
        if not tag or tag in out: continue
        r = resolve(tag, kind)
        if r: out[tag] = r
        else: miss.add(tag)
    json.dump(out, open(HERE / 'src_photo_tags.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
    print('tags mapped', len(out), 'unmapped', len(miss))
    return out, miss

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/v5/x/Tables')
