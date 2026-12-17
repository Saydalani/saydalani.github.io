#!/usr/bin/env python3
"""Saydalani – monthly JFDA price updater.

Reads the app's data.json (brands + variants), finds the newest official JFDA
price list, applies JFDA price-cut lists (PDF), matches rows to the app's
variants and writes prices.json for the web app.

Sources, in order of priority (see scripts/price_sources.json):
  1. A file you drop into data/jfda/ (xlsx / xls / csv) – the most reliable.
  2. Direct file URLs listed in base.urls.
  3. Jordan Open Data portal (CKAN) – only if the dataset year is recent.
Then: price-cut PDFs (cuts.pdf_urls + links found on cuts.index_pages).

Outputs:
  prices.json                     – read by the app (variant id -> price)
  data/jfda_catalog.json          – the whole JFDA list, normalised
  reports/prices_report.md        – what happened, in Arabic + English
  reports/unmatched_variants.csv  – app variants with no JFDA match
Nothing is overwritten when the result looks broken (see safety).
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import io
import json
import os
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import quote, unquote, urljoin, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parent.parent
TODAY = dt.date.today()


def log(msg: str) -> None:
    print(msg, flush=True)


def warn(msg: str) -> None:
    # GitHub Actions annotation (shows on the run page); harmless locally
    print(f"::warning::{msg}" if os.environ.get("GITHUB_ACTIONS") else f"WARNING: {msg}", flush=True)


# ----------------------------------------------------------------- text utils
AR_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩٫٬", "0123456789.,")


def clean(s) -> str:
    if s is None:
        return ""
    s = str(s).translate(AR_DIGITS)
    s = unicodedata.normalize("NFKC", s).replace(" ", " ")
    return re.sub(r"\s+", " ", s).strip()


def norm(s) -> str:
    s = clean(s).lower().replace("µ", "mc").replace("μ", "mc")
    s = re.sub(r"[^a-z0-9ء-ي.%/]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def to_price(v):
    if v is None:
        return None
    s = clean(v).replace(",", "")
    m = re.search(r"\d+(?:\.\d+)?", s)
    if not m:
        return None
    try:
        p = float(m.group())
    except ValueError:
        return None
    return round(p, 3) if 0 < p < 100000 else None


UNIT_RE = re.compile(
    r"(\d+(?:\.\d+)?)\s*(mcg|mg|g|ml|iu|i\.u|units?|u|mmol|meq|%)(?![a-z])", re.I)


def strengths(text: str) -> set[str]:
    """'Augmentin 1.2g vial' -> {'1200mg'};  '457mg/5ml' -> {'457mg','5ml'}."""
    out = set()
    t = norm(text).replace(" / ", "/")
    for num, unit in UNIT_RE.findall(t):
        unit = unit.lower().replace("i.u", "iu")
        n = float(num)
        if unit == "g":
            n, unit = n * 1000, "mg"
        elif unit in ("u", "unit", "units"):
            unit = "iu"
        out.add(f"{n:g}{unit}")
    return out


FORM_WORDS = {
    "tab": ["tab", "tablet", "caplet", "حبوب", "اقراص", "أقراص"],
    "cap": ["cap", "capsule", "كبسول"],
    "syr": ["syrup", "susp", "suspension", "oral sol", "solution oral", "elixir", "شراب", "معلق"],
    "drop": ["drop", "قطرة", "نقط"],
    "inj": ["inj", "vial", "amp", "ampoule", "pfs", "infusion", "pen", "prefilled", "i.v", "iv ", "im ", "حقن", "امبول"],
    "inh": ["inhal", "inhaler", "nebul", "turbuhaler", "diskus", "evohaler", "respule", "بخاخ"],
    "top": ["cream", "gel", "oint", "lotion", "كريم", "مرهم", "جل"],
    "supp": ["supp", "suppositor", "تحاميل"],
    "sach": ["sachet", "granule", "powder for oral", "اكياس", "أكياس"],
    "spray": ["nasal", "spray"],
}


def form_cat(text: str) -> str | None:
    t = " " + norm(text) + " "
    for cat, words in FORM_WORDS.items():
        for w in words:
            if w in t:
                return cat
    return None


def compatible(a: str | None, b: str | None) -> bool:
    if not a or not b or a == b:
        return True
    same = [{"tab", "cap"}, {"syr", "sach", "drop"}, {"inh", "spray"}]
    return any(a in g and b in g for g in same)


# ----------------------------------------------------------------- http
def http_get(url: str, cfg: dict) -> bytes:
    import requests

    parts = urlsplit(url)
    safe = urlunsplit((parts.scheme, parts.netloc, quote(unquote(parts.path)), parts.query, parts.fragment))
    r = requests.get(safe, timeout=cfg.get("timeout", 60),
                     headers={"User-Agent": cfg.get("user_agent", "Saydalani")})
    r.raise_for_status()
    return r.content


def cache_file(data: bytes, url: str, cache_dir: Path) -> Path:
    cache_dir.mkdir(parents=True, exist_ok=True)
    name = unquote(Path(urlsplit(url).path).name) or "file"
    stem = re.sub(r"[^\w.\-]+", "_", name)
    p = cache_dir / f"{hashlib.sha1(url.encode()).hexdigest()[:8]}_{stem}"
    if not p.exists() or p.read_bytes() != data:
        p.write_bytes(data)
    return p


# ----------------------------------------------------------------- base list
HEAD = {
    "name": ["trade name", "tradename", "brand", "product name", "drug name", "item name", "الاسم التجاري",
             "اسم المستحضر", "اسم الدواء", "المستحضر", "الصنف", "name"],
    "price": ["public price", "retail price", "consumer price", "price to public", "سعر الجمهور", "سعر البيع للجمهور",
              "السعر للجمهور", "سعر المستهلك", "السعر الحالي", "price with tax", "السعر مع الضريبة", "السعر", "price"],
    "pack": ["pack size", "package", "pack", "العبوة", "حجم العبوة", "pack desc"],
    "strength": ["strength", "التركيز", "conc", "dose"],
    "form": ["dosage form", "pharmaceutical form", "الشكل الصيدلاني", "form", "الشكل"],
    "generic": ["generic", "scientific", "active ingredient", "ingredients", "الاسم العلمي", "المادة الفعالة", "inn"],
    "agent": ["agent", "agency", "distributor", "الوكيل", "المستودع", "الموزع"],
    "maker": ["manufacturer", "manufacture", "producer", "الشركة الصانعة", "الشركة المصنعة", "الصانع", "company", "الشركة"],
    "reg": ["registration", "reg no", "reg. no", "رقم التسجيل", "reg"],
    "barcode": ["barcode", "bar code", "gtin", "الباركود"],
}


def pick_columns(header: list[str]) -> dict:
    cols, used = {}, set()
    h = [norm(x) for x in header]
    for key, words in HEAD.items():
        for w in words:
            wn = norm(w)
            hit = next((i for i, x in enumerate(h) if i not in used and x and (x == wn or wn in x)), None)
            if hit is not None:
                cols[key] = hit
                used.add(hit)
                break
    # prefer a "public/retail" price over e.g. "pharmacy price"
    return cols


def read_tables(path: Path) -> list[list[list]]:
    import pandas as pd

    ext = path.suffix.lower()
    if ext == ".csv":
        raw = path.read_bytes()
        for enc in ("utf-8-sig", "cp1256", "latin-1"):
            try:
                text = raw.decode(enc)
                break
            except UnicodeDecodeError:
                continue
        return [list(csv.reader(io.StringIO(text)))]
    engine = "xlrd" if ext == ".xls" else "openpyxl"
    sheets = pd.read_excel(path, sheet_name=None, header=None, dtype=str, engine=engine)
    return [df.where(df.notna(), None).values.tolist() for df in sheets.values()]


def parse_base(path: Path) -> tuple[list[dict], str]:
    rows_out, note = [], ""
    for table in read_tables(path):
        best = None
        for i, row in enumerate(table[:25]):
            cols = pick_columns([clean(c) for c in row])
            if "name" in cols and "price" in cols:
                best = (i, cols)
                break
        if not best:
            continue
        i0, cols = best
        note = ", ".join(f"{k}={clean(table[i0][v])}" for k, v in cols.items())
        for row in table[i0 + 1:]:
            get = lambda k: clean(row[cols[k]]) if k in cols and cols[k] < len(row) else ""
            name, price = get("name"), to_price(get("price"))
            if not name or price is None:
                continue
            rows_out.append({k: get(k) for k in cols if k != "price"} | {"price": price})
    return rows_out, note


def ckan_candidates(cfg: dict, http_cfg: dict) -> list[tuple[int, str, str]]:
    import requests

    out = []
    min_year = cfg.get("min_year") or (TODAY.year - 1)
    pubs = [p.lower() for p in cfg.get("publisher_contains", [])]
    for q in cfg.get("queries", []):
        try:
            r = requests.get(cfg["api"], params={"q": q, "rows": 50}, timeout=http_cfg.get("timeout", 60),
                             headers={"User-Agent": http_cfg.get("user_agent", "Saydalani")})
            r.raise_for_status()
            results = r.json().get("result", {}).get("results", [])
        except Exception as e:  # noqa: BLE001
            warn(f"CKAN search failed ({q}): {e}")
            continue
        for ds in results:
            org = json.dumps(ds.get("organization") or {}, ensure_ascii=False).lower()
            if pubs and not any(p in org for p in pubs):
                continue
            for res in ds.get("resources", []):
                fmt = (res.get("format") or "") + " " + (res.get("url") or "")
                if not re.search(r"xls|csv", fmt, re.I):
                    continue
                label = " ".join(str(x) for x in (ds.get("title"), ds.get("name"), res.get("name"), res.get("url")))
                if not re.search(r"price|سعر|أسعار|اسعار", label, re.I) or re.search(r"device|مستلزم|cosmet|تجميل", label, re.I):
                    continue
                years = [int(y) for y in re.findall(r"20\d\d", label)]
                year = min(years) if years else 0  # e.g. "Drug2020 [2021]" -> 2020 (data year)
                if year < min_year:
                    log(f"  skip old CKAN data ({year or 'no year'}): {res.get('name')}")
                    continue
                out.append((year, res.get("url"), label))
    out.sort(reverse=True)
    return out


def get_base(cfg: dict, http_cfg: dict, cache: Path, data: dict | None = None) -> tuple[list[dict], dict]:
    base = cfg["base"]
    man = ROOT / base.get("manual_dir", "data/jfda")
    files = sorted([p for p in man.glob("*") if p.suffix.lower() in (".xlsx", ".xls", ".csv")],
                   key=lambda p: (p.stat().st_mtime, p.name), reverse=True)
    tried = []
    for p in files:
        try:
            rows, note = parse_base(p)
        except Exception as e:  # noqa: BLE001
            warn(f"could not read {p.name}: {e}")
            continue
        if rows:
            return rows, {"kind": "manual", "name": p.name, "rows": len(rows), "columns": note}
        tried.append(p.name)
    api = base.get("api", {})
    if api.get("enabled") and data is not None:
        rows, info = get_api(api, http_cfg, data)
        if rows:
            return rows, info
    # saved copy of the JFDA search results (the site only answers from inside Jordan, so it is
    # collected from a Jordanian connection and committed as data/jfda/jfda_api_dump.json)
    dump = man / "jfda_api_dump.json"
    if dump.exists():
        try:
            d = json.loads(dump.read_text("utf-8"))
            keys = d["fields"]
            rows = [r for r in (api_row(dict(zip(keys, x))) for x in d["rows"]) if r]
            if rows:
                return rows, {"kind": "jfda-api-dump", "rows": len(rows), "collected": d.get("collected"),
                              "name": f"JFDA – البحث عن معلومات أسعار الأدوية (نسخة {d.get('collected')})"}
        except Exception as e:  # noqa: BLE001
            warn(f"could not read {dump.name}: {e}")
    for url in base.get("urls", []):
        try:
            f = cache_file(http_get(url, http_cfg), url, cache)
            rows, note = parse_base(f)
            if rows:
                return rows, {"kind": "url", "name": url, "rows": len(rows), "columns": note}
        except Exception as e:  # noqa: BLE001
            warn(f"download failed {url}: {e}")
    ck = base.get("ckan", {})
    if ck.get("enabled"):
        for year, url, label in ckan_candidates(ck, http_cfg):
            try:
                f = cache_file(http_get(url, http_cfg), url, cache)
                rows, note = parse_base(f)
                if rows:
                    return rows, {"kind": "opendata", "name": label, "year": year, "rows": len(rows), "columns": note}
            except Exception as e:  # noqa: BLE001
                warn(f"CKAN download failed {url}: {e}")
    if tried:
        warn("no name/price columns found in: " + ", ".join(tried))
    return [], {"kind": "none"}


# ----------------------------------------------------------------- JFDA public drug-price search (official, live)
def api_terms(data: dict) -> list[str]:
    """One search term per trade name: its first word (two words if the first is very short)."""
    terms = set()
    for p in data.get("p", []):
        n = re.sub(r"\(.*?\)", "", p.get("n", "")).strip()
        tok = [t for t in re.split(r"[\s/]+", n) if t]
        if not tok:
            continue
        t = tok[0] if len(tok[0]) >= 4 or len(tok) == 1 else tok[0] + " " + tok[1]
        terms.add(t.lower())
    return sorted(terms)


def api_row(x: dict) -> dict | None:
    pub = x.get("DRG_TAXED_JORD_CITIZEN_PRICE")
    hosp = x.get("DRG_TAXED_HOSP_PRICE")
    pub = to_price(pub) if pub not in (None, 0, "0") else None
    hosp = to_price(hosp) if hosp not in (None, 0, "0") else None
    if pub is None and hosp is None:
        return None
    r = {
        "name": clean(x.get("DRG_DESC_L")),
        "strength": clean(x.get("DRG_CONCENTRATE")),
        "generic": clean(x.get("INGREDIENTS")),
        "pack": clean(x.get("DRG_FILLING")),
        "price": pub if pub is not None else hosp,
        "kind": "pub" if pub is not None else "hosp",
        "agent": clean(x.get("STORES_DESC_A")),
        "agent_en": clean(x.get("STORES_DESC_L")),
        "maker": clean(x.get("COMPANY_DESC_A")),
        "country": clean(x.get("COUNTRY_DESC_A")),
        "mah": clean(x.get("MAH_E")),
        "atc": (lambda a: (re.search(r"[A-Z]\d\d[A-Z]{2}\d\d|[A-Z]\d\d[A-Z]{0,2}", a) or [""])[0])(clean(x.get("ATCCODE")).replace(" ", "").upper()),
        "code": x.get("DRG_CODE"),
    }
    if pub is not None and hosp is not None:
        r["hosp"] = hosp
    # previous price (JFDA keeps the pre-cut public price without tax)
    try:
        prv, cur, tax = float(x.get("DRG_PRV_JORD_CITIZEN_PRICE") or 0), float(x.get("DRG_CURRENT_JORD_CITIZEN_PRICE") or 0), float(x.get("DRG_SALES_TAX") or 0)
        if pub is not None and prv > cur > 0 and prv - cur > 0.01:
            r["prev"] = round(prv * (1 + tax), 2)
    except (TypeError, ValueError):
        pass
    return r


def get_api(api_cfg: dict, http_cfg: dict, data: dict) -> tuple[list[dict], dict]:
    import requests
    from concurrent.futures import ThreadPoolExecutor

    url = api_cfg.get("url", "https://drugapplication.jfda.jo/PRep/publicDrugSearch")
    ses = requests.Session()
    ses.headers.update({"User-Agent": http_cfg.get("browser_agent") or "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Saydalani-price-updater",
                        "X-Requested-With": "XMLHttpRequest", "Referer": url})
    try:
        ses.get(url, timeout=http_cfg.get("timeout", 60))
    except Exception as e:  # noqa: BLE001
        warn(f"JFDA search page not reachable: {e}")
        return [], {"kind": "none", "api_error": str(e)[:200]}
    terms = api_terms(data)
    raw, errors = {}, []

    def one(t):
        for _ in range(3):
            try:
                r = ses.post(url, data={"ing": "", "nam": t, "ingrd": ""}, timeout=http_cfg.get("timeout", 60))
                r.raise_for_status()
                return t, r.json().get("data") or []
            except Exception as e:  # noqa: BLE001
                err = str(e)
        errors.append(f"{t}: {err[:80]}")
        return t, []

    with ThreadPoolExecutor(max_workers=api_cfg.get("workers", 4)) as ex:
        for t, rows in ex.map(one, terms):
            for x in rows:
                if x.get("DRG_CODE") is not None:
                    raw[x["DRG_CODE"]] = x
    rows = [r for r in (api_row(x) for x in raw.values()) if r]
    info = {"kind": "jfda-api", "name": "JFDA – البحث عن معلومات أسعار الأدوية (drugapplication.jfda.jo)",
            "rows": len(rows), "terms": len(terms), "errors": len(errors)}
    if errors:
        warn(f"{len(errors)} JFDA searches failed, e.g. {errors[:3]}")
    if terms and len(errors) > len(terms) * 0.5:
        return [], info | {"kind": "none"}
    return rows, info


# ----------------------------------------------------------------- price-cut PDFs
CUT_TAIL = re.compile(r"(?P<a>\d[\d,]*(?:\.\d+)?)\s+(?P<b>\d[\d,]*(?:\.\d+)?)\s+(?P<pct>\d{1,3})\s*%\s*$")
ROW_START = re.compile(r"^(?P<n>\d{1,5})(?:\s+(?P<rest>.*))?$")
NUM_CELL = re.compile(r"^\d[\d,]*(?:\.\d+)?$")


def cut_row(desc: str, a, b, pct) -> dict | None:
    a, b = to_price(a), to_price(b)
    if not desc or a is None or b is None or not re.search(r"[A-Za-z]", desc):
        return None
    old, new = max(a, b), min(a, b)  # a cut list: the new price is the lower one
    return {"name": clean(desc), "old": old, "price": new, "pct": int(pct)}


def parse_cut_text(text: str) -> list[dict]:
    """Line-based fallback. Rows look like
    '2 Adenuric 80mg Tablet 28 tabs 18.78 15.44 18%' and may wrap over lines."""
    rows, buf, last = [], [], 0
    for line in clean_lines(text):
        m = ROW_START.match(line)
        starts = bool(m) and int(m.group("n")) == last + 1 and (not m.group("rest") or re.match(r"[A-Za-z]", m.group("rest")))
        if starts or not buf:
            buf = [line] if (starts or (m and re.match(r"[A-Za-z]", m.group("rest") or ""))) else []
        else:
            buf.append(line)
        if len(buf) > 6:
            buf = []
            continue
        joined = " ".join(buf)
        t = CUT_TAIL.search(joined)
        h = ROW_START.match(joined)
        if t and h:
            desc = joined[h.start("rest"):t.start()] if h.group("rest") else ""
            r = cut_row(desc.strip(), t.group("a"), t.group("b"), t.group("pct"))
            if r:
                rows.append(r)
                last = int(h.group("n"))
            buf = []
    return rows


def parse_cut_tables(tables: list) -> list[dict]:
    rows = []
    for tb in tables:
        for raw in tb:
            cells = [clean(c) for c in raw if c is not None and clean(c)]
            pi = next((i for i, c in enumerate(cells) if re.fullmatch(r"\d{1,3}\s*%", c)), None)
            if pi is None:
                continue
            pct = cells[pi]
            # numeric cells, without the row number at either end of the row
            idx = [i for i, c in enumerate(cells) if NUM_CELL.fullmatch(c)
                   and not (i in (0, len(cells) - 1) and re.fullmatch(r"\d{1,5}", c))]
            idx.sort(key=lambda i: abs(i - pi))
            nums = [cells[i] for i in sorted(idx[:2])]
            if len(nums) < 2:
                continue
            texts = [c for c in cells if re.search(r"[A-Za-z]", c)]
            if not texts:
                continue
            name = max(texts, key=lambda c: len(re.findall(r"[A-Za-z]", c)))
            pack = next((c for c in texts if c is not name), "")
            r = cut_row(name, nums[-2], nums[-1], re.sub(r"\D", "", pct))
            if r:
                r["pack"] = pack
                rows.append(r)
    return rows


def clean_lines(text: str):
    for raw in (text or "").splitlines():
        line = clean(raw)
        if line:
            yield line


def parse_cut_pdf(path: Path) -> list[dict]:
    import pdfplumber

    by_tables, by_text = [], []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            try:
                by_tables += parse_cut_tables(page.extract_tables() or [])
            except Exception:  # noqa: BLE001
                pass
            by_text += parse_cut_text(page.extract_text() or "")
    return by_tables if len(by_tables) >= len(by_text) else by_text


def find_cut_links(cfg: dict, http_cfg: dict) -> list[str]:
    links = []
    kws = [k.lower() for k in cfg.get("link_keywords", [])]
    for page in cfg.get("index_pages", []):
        try:
            html = http_get(page, http_cfg).decode("utf-8", "replace")
        except Exception as e:  # noqa: BLE001
            warn(f"index page failed {page}: {e}")
            continue
        for href in re.findall(r'href=["\']([^"\']+\.pdf)["\']', html, re.I):
            full = urljoin(page, href)
            if any(k in unquote(full).lower() for k in kws):
                links.append(full)
    return links


def get_cuts(cfg: dict, http_cfg: dict, cache: Path) -> tuple[list[dict], list[dict]]:
    urls = list(dict.fromkeys(cfg["cuts"].get("pdf_urls", []) + find_cut_links(cfg["cuts"], http_cfg)))
    local = sorted((ROOT / cfg["base"].get("manual_dir", "data/jfda")).glob("*.pdf"))
    rows, info = [], []
    for u in urls:
        try:
            f = cache_file(http_get(u, http_cfg), u, cache)
        except Exception as e:  # noqa: BLE001
            cached = list(cache.glob(f"{hashlib.sha1(u.encode()).hexdigest()[:8]}_*"))
            if not cached:
                warn(f"cut list download failed {u}: {e}")
                continue
            f = cached[0]
        local.append(f)
    for f in local:
        try:
            r = parse_cut_pdf(f)
        except Exception as e:  # noqa: BLE001
            warn(f"cut list parse failed {f.name}: {e}")
            continue
        for x in r:
            x["file"] = f.name
        rows += r
        info.append({"file": f.name, "rows": len(r)})
    return rows, info


# ----------------------------------------------------------------- matching
def brand_keys(name: str) -> list[str]:
    n = norm(name)
    keys = [n]
    if "-" in name:
        keys.append(norm(name.replace("-", "")))
    return keys


def index_rows(rows: list[dict]) -> dict[str, list[dict]]:
    idx: dict[str, list[dict]] = {}
    for r in rows:
        t = norm(r["name"])
        r["_n"] = t
        r["_s"] = strengths(" ".join([r.get("name", ""), r.get("strength", "")]))
        r["_f"] = form_cat(" ".join([r.get("name", ""), r.get("form", "")]))
        first = t.split(" ")[0] if t else ""
        idx.setdefault(first, []).append(r)
    return idx


def candidates(idx, brand: str) -> list[dict]:
    out = []
    for k in brand_keys(brand):
        for r in idx.get(k.split(" ")[0], []):
            if r["_n"] == k or r["_n"].startswith(k + " "):
                out.append(r)
    return out


def primary_num(text: str) -> float:
    m = re.search(r"\d+(?:\.\d+)?", clean(text).replace(",", ""))
    return float(m.group()) if m else 0.0


_FACT: dict = {}


def unit_factor(prod: dict, rows: list[dict]) -> float | None:
    """Find a single factor k so that row strength = k × variant strength for 2+ of the brand's variants."""
    key = prod.get("id")
    if key in _FACT:
        return _FACT[key]
    vnums = sorted({primary_num(v.get("s", "")) for v in prod.get("v", [])} - {0.0})
    rnums = sorted({primary_num(r.get("strength", "")) for r in rows} - {0.0})
    best = None
    for k in (100.0, 1000.0, 0.001, 0.01, 10.0, 0.1):
        hit = sum(1 for v in vnums if any(abs(rn - v * k) < 0.01 * v * k for rn in rnums))
        if hit >= 2 and (best is None or hit > best[1]):
            best = (k, hit)
    _FACT[key] = best[0] if best else None
    return _FACT[key]


def match_variant(prod: dict, var: dict, idx) -> list[dict]:
    rows = candidates(idx, prod["n"])
    if not rows:
        return []
    vs = strengths(var.get("s", ""))
    vf = form_cat(var.get("f", ""))
    hits = []
    for r in rows:
        if not compatible(vf, r["_f"]):
            continue
        if vs:
            if not vs <= r["_s"]:
                continue
        elif len({x["_n"] for x in rows}) > 1:
            continue
        hits.append(r)
    if not hits and vs:
        # combination labelled by its total (Augmentin 625 mg = 500 + 125 mg; 457 mg/5 ml = 400 + 57 mg/5 ml)
        vmg = [float(x[:-2]) for x in vs if x.endswith("mg")]
        vrest = {x for x in vs if not x.endswith("mg")}
        if len(vmg) == 1:
            for r in rows:
                if not compatible(vf, r["_f"]):
                    continue
                rmg = [float(x[:-2]) for x in r["_s"] if x.endswith("mg")]
                if len(rmg) > 1 and abs(sum(rmg) - vmg[0]) < 0.6 and vrest <= r["_s"]:
                    hits.append(r)
    if not hits and vs:
        # same product in other units (enoxaparin 20 mg = 2000 IU): one constant factor for all of the brand's variants
        k = unit_factor(prod, rows)
        if k:
            vnum = primary_num(var.get("s", ""))
            for r in rows:
                if compatible(vf, r["_f"]) and vnum and abs(primary_num(r.get("strength", "")) - vnum * k) < 0.01 * vnum * k:
                    hits.append(r)
    co = norm(prod.get("co", "")).split(" ")
    co = [w for w in co if len(w) > 3 and w not in ("pharma", "pharmaceutical", "pharmaceuticals", "group", "ltd", "company")]

    def same_co(r):
        blob = norm(" ".join(str(r.get(k, "")) for k in ("maker", "mah", "agent_en")))
        return 0 if any(w in blob for w in co) else 1

    def pack_rank(r):
        pk = [norm(x) for x in var.get("pk", []) or []]
        rp = re.sub(r"[^0-9]", "", r.get("pack", "") or "")
        return 0 if rp and any(re.sub(r"[^0-9]", "", x) == rp for x in pk) else 1

    bn_ = norm(prod["n"])
    _FORMW = {"tab", "tabs", "tablet", "tablets", "cap", "caps", "capsule", "capsules", "syrup", "syr", "susp", "suspension",
              "inj", "injection", "amp", "amps", "vial", "vials", "mg", "mcg", "ml", "g", "gm", "fc", "f", "c", "film", "coated",
              "cream", "gel", "oint", "ointment", "drops", "ed", "e", "d", "sachets", "sachet", "supp", "suppositories", "plain"}

    def name_rank(r):
        rest = " ".join(w for w in r["_n"].split(" ") if w and not re.search(r"\d", w) and w not in _FORMW)
        return 0 if rest == bn_ else 1

    # the plain brand first (not a "Plus/Advance/Extra" line), then own company, then the pack sold in Jordan,
    # then most specific strength, then cheapest pack
    hits.sort(key=lambda r: (name_rank(r), same_co(r), pack_rank(r), len(r["_s"] - vs), r["price"]))
    return hits


# ----------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--offline", action="store_true", help="no downloads; use data/jfda only")
    ap.add_argument("--dry-run", action="store_true", help="do not write files")
    args = ap.parse_args()

    cfg = json.loads((ROOT / "scripts" / "price_sources.json").read_text("utf-8"))
    http_cfg = cfg.get("http", {})
    if args.offline:
        cfg["base"]["urls"], cfg["base"]["ckan"]["enabled"] = [], False
        cfg["base"].setdefault("api", {})["enabled"] = False
        cfg["cuts"]["pdf_urls"], cfg["cuts"]["index_pages"] = [], []
    cache = ROOT / "data" / "jfda" / "cache"
    data = json.loads((ROOT / "data.json").read_text("utf-8"))

    log("1) base price list")
    base_rows, base_info = get_base(cfg, http_cfg, cache, data)
    log(f"   {base_info}")
    log("2) JFDA price-cut lists")
    cut_rows, cut_info = get_cuts(cfg, http_cfg, cache)
    log(f"   {cut_info}")

    bidx, cidx = index_rows(base_rows), index_rows(cut_rows)
    items, unmatched, n_vars, applied_cuts = {}, [], 0, 0
    for p in data["p"]:
        for v in p.get("v", []):
            n_vars += 1
            hits = match_variant(p, v, bidx)
            item = None
            if hits:
                h = hits[0]
                item = {"price": h["price"], "pack": h.get("pack", ""), "name": h["name"], "src": "jfda"}
                for k in ("agent", "agent_en", "maker", "country", "mah", "atc", "code", "kind", "hosp", "prev", "reg"):
                    if h.get(k) not in (None, ""):
                        item[k] = h[k]
                same = [x for x in hits[1:] if x["_n"] == h["_n"] and x.get("pack") != h.get("pack")]
                if same:
                    item["alts"] = [{"pack": x.get("pack", ""), "price": x["price"]} for x in same[:4]]
            chits = match_variant(p, v, cidx)
            if chits:
                c = chits[0]
                if item is None:
                    item = {"price": c["price"], "pack": "", "name": c["name"], "src": "cut-list"}
                    applied_cuts += 1
                elif c.get("old") is not None and abs(item["price"] - c["old"]) <= 0.02:
                    item.update(price=c["price"], src="jfda+cut", prev=c["old"])
                    applied_cuts += 1
            if item:
                items[v["id"]] = item
            else:
                unmatched.append((v["id"], p["n"], v.get("s", ""), v.get("f", "")))

    prev_path = ROOT / "prices.json"
    prev = json.loads(prev_path.read_text("utf-8")) if prev_path.exists() else {}
    prev_items = prev.get("items") or {}
    ratio = cfg.get("safety", {}).get("max_drop_ratio", 0.5)
    blocked = bool(prev_items) and len(items) < len(prev_items) * (1 - ratio)
    changed = items != prev_items

    src = base_info.get("name") if base_info.get("kind") != "none" else "JFDA price-cut lists"
    out = {
        "updated": TODAY.isoformat() if changed else prev.get("updated"),
        "source": src,
        "base": base_info,
        "cuts": cut_info,
        "matched": len(items),
        "variants": n_vars,
        "items": items,
    }

    # ---- report (no timestamps → no empty commits)
    lines = [
        "# تقرير تحديث الأسعار – Price update report", "",
        f"- المصدر الأساسي / base: **{base_info.get('kind')}** – {base_info.get('name', '—')} ({base_info.get('rows', 0)} rows)",
        f"- الأعمدة المكتشفة / detected columns: {base_info.get('columns', '—')}",
        f"- قوائم التخفيض / cut lists: " + (", ".join(f"{c['file']} ({c['rows']})" for c in cut_info) or "—"),
        f"- مطابق / matched: **{len(items)} / {n_vars}** variants · cuts applied: {applied_cuts}",
        f"- غير مطابق / unmatched: {len(unmatched)} → reports/unmatched_variants.csv",
    ]
    if blocked:
        lines.append(f"- ⚠️ لم يُكتب prices.json: النتائج ({len(items)}) أقل بكثير من آخر مرة ({len(prev_items)}). راجع الملف/الأعمدة.")
    elif not changed:
        lines.append("- لا تغيير على الأسعار / no price changes.")
    report = "\n".join(lines) + "\n"
    log(report)

    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write(report)
    if args.dry_run:
        return 0

    (ROOT / "reports").mkdir(exist_ok=True)
    (ROOT / "reports" / "prices_report.md").write_text(report, "utf-8")
    with open(ROOT / "reports" / "unmatched_variants.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["variant_id", "brand", "strength", "form"])
        w.writerows(unmatched)
    if base_rows:
        cat = [{k: v for k, v in r.items() if not k.startswith("_")} for r in base_rows]
        (ROOT / "data" / "jfda_catalog.json").write_text(
            json.dumps({"source": base_info, "rows": cat}, ensure_ascii=False, separators=(",", ":")), "utf-8")

    if blocked:
        warn("prices.json kept unchanged (safety check). See reports/prices_report.md")
        return 0
    if changed or not prev_path.exists():
        prev_path.write_text(json.dumps(out, ensure_ascii=False, indent=1), "utf-8")
        log(f"prices.json written: {len(items)} prices")
    return 0


if __name__ == "__main__":
    sys.exit(main())
