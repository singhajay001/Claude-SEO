import sys, os, re, json, csv, html, hashlib, time
from concurrent.futures import ThreadPoolExecutor
import urllib.request, urllib.error

OUT = "/tmp/claude-0/s/385168871739/scratchpad/crawl"
RAW = os.path.join(OUT, "raw"); os.makedirs(RAW, exist_ok=True)
UA = "Mozilla/5.0 (compatible; SpirithausSEOAudit/1.0; agent-initiated; +owner-authorised)"

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept":"text/html"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read().decode("utf-8","replace"), dict(r.headers)
    except urllib.error.HTTPError as e:
        try: body = e.read().decode("utf-8","replace")
        except Exception: body = ""
        return e.code, body, dict(e.headers or {})
    except Exception as e:
        return 0, f"ERR {e}", {}

def txt(s):
    s = re.sub(r'(?is)<(script|style|noscript|svg|template)\b.*?</\1>', ' ', s)
    s = re.sub(r'(?s)<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()

def one(url):
    st, body, hdrs = fetch(url)
    key = hashlib.md5(url.encode()).hexdigest()[:16]
    open(os.path.join(RAW, key + ".html"), "w").write(body)
    r = {"url": url, "status": st, "raw": key, "bytes": len(body),
         "x_robots": hdrs.get("X-Robots-Tag",""), "ctype": hdrs.get("Content-Type","")}
    if st != 200 or "<html" not in body.lower():
        return r
    def g(p, f=0):
        m = re.search(p, body, re.I|re.S); return (m.group(1).strip() if m else "")
    r["title"] = html.unescape(g(r'<title[^>]*>(.*?)</title>'))
    r["meta_desc"] = html.unescape(g(r'<meta[^>]+name=["\']description["\'][^>]+content=["\'](.*?)["\']')) or \
                     html.unescape(g(r'<meta[^>]+content=["\'](.*?)["\'][^>]+name=["\']description["\']'))
    r["canonical"] = g(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\'](.*?)["\']')
    r["robots_meta"] = g(r'<meta[^>]+name=["\']robots["\'][^>]+content=["\'](.*?)["\']')
    r["og_title"] = html.unescape(g(r'<meta[^>]+property=["\']og:title["\'][^>]+content=["\'](.*?)["\']'))
    r["og_image"] = g(r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\'](.*?)["\']')
    h1s = [txt(x) for x in re.findall(r'(?is)<h1\b[^>]*>(.*?)</h1>', body)]
    r["h1_count"] = len(h1s); r["h1"] = " | ".join(h1s)[:300]
    r["h2_count"] = len(re.findall(r'(?is)<h2\b', body))
    r["h3_count"] = len(re.findall(r'(?is)<h3\b', body))
    # JSON-LD
    types = []
    for blk in re.findall(r'(?is)<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', body):
        try:
            d = json.loads(blk.strip())
        except Exception:
            types.append("PARSE_ERROR"); continue
        def walk(o):
            if isinstance(o, dict):
                t = o.get("@type")
                if isinstance(t, list): types.extend(t)
                elif t: types.append(t)
                for v in o.values(): walk(v)
            elif isinstance(o, list):
                for v in o: walk(v)
        walk(d)
    r["jsonld_types"] = ",".join(sorted(set(types)))
    # images missing alt (in main content area)
    main = re.search(r'(?is)<main\b.*?</main>', body)
    scope = main.group(0) if main else body
    imgs = re.findall(r'(?is)<img\b[^>]*>', scope)
    r["img_count"] = len(imgs)
    r["img_no_alt"] = sum(1 for i in imgs if not re.search(r'alt=["\'][^"\']+["\']', i))
    # internal links
    links = re.findall(r'(?is)href=["\'](/[^"\'#?]*)', scope)
    r["internal_links"] = len(set(links))
    r["word_count"] = len(txt(scope).split())
    r["text_sample"] = txt(scope)[:400]
    return r

urls = [l.strip() for l in open(sys.argv[1]) if l.strip()]
res = []
with ThreadPoolExecutor(max_workers=2) as ex:
    for i, r in enumerate(ex.map(one, urls), 1):
        res.append(r)
        if i % 50 == 0: print(f"  ...{i}/{len(urls)}", flush=True)
cols = ["url","status","raw","bytes","title","meta_desc","canonical","robots_meta","x_robots","h1_count","h1",
        "h2_count","h3_count","jsonld_types","img_count","img_no_alt","internal_links","word_count","og_title","og_image","ctype","text_sample"]
with open(os.path.join(OUT, sys.argv[2]), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader()
    for r in res: w.writerow(r)
print(f"DONE {len(res)} urls -> {sys.argv[2]}")
