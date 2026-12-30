"""Tek dosyalık, çevrimdışı çalışan uygulamayı üretir: ../ingilizce-b1.html"""
import base64
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "ingilizce-b1.html"
LEVELS = {"a1": 0, "a2": 1, "b1": 2}


def main() -> int:
    try:
        words = json.loads((HERE / "words.json").read_text(encoding="utf-8"))
        template = (HERE / "app.html").read_text(encoding="utf-8")
        lib = (HERE / "fsrs.min.js").read_text(encoding="utf-8")
        grammar = (HERE / "grammar.js").read_text(encoding="utf-8").strip()
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Girdi okunamadı: {exc}", file=sys.stderr)
        return 1

    rows = []
    for w in words:
        missing = [k for k in ("w", "lv", "pos", "tr", "en", "trs") if not w.get(k)]
        if missing:
            print(f"Eksik alan {missing}: {w.get('w')}", file=sys.stderr)
            return 1
        rows.append([w["w"], LEVELS[w["lv"]], ", ".join(w["pos"]), w.get("ipa", ""),
                     w["tr"], w["en"], w["trs"], int(w.get("c", 0))])

    try:
        style = (HERE / "style.css").read_text(encoding="utf-8")
        faces = []
        for name, rng in (("latin-ext", "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,U+20A0-20AB"),
                          ("latin", "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122")):
            raw = (HERE / "fonts" / f"bricolage-grotesque-{name}-wght-normal.woff2").read_bytes()
            faces.append('@font-face{font-family:"Bricolage Grotesque";font-style:normal;font-weight:200 800;font-display:swap;'
                         f'src:url(data:font/woff2;base64,{base64.b64encode(raw).decode()}) format("woff2");unicode-range:{rng}}}')
    except OSError as exc:
        print(f"Stil veya yazı tipi okunamadı: {exc}", file=sys.stderr)
        return 1
    template = template.replace("/*__STYLE__*/", style.replace("/*__FONTS__*/", "\n".join(faces)))

    data = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    if any(k not in template for k in ("/*__FSRS__*/", "/*__DATA__*/[]", "/*__GRAMMAR__*/[]")):
        print("Şablonda yer tutucu bulunamadı.", file=sys.stderr)
        return 1
    html = template.replace("/*__FSRS__*/", lib.replace("</", "<\\/")).replace("/*__DATA__*/[]", data).replace("/*__GRAMMAR__*/[]", grammar.replace("</", "<\\/"))
    OUT.write_text(html, encoding="utf-8")
    # Ana ekrana kurulabilen sürüm (GitHub Pages gibi bir https adresinde yayımlamak için)
    site = HERE.parent / "docs"
    site.mkdir(exist_ok=True)
    head = ('<link rel="manifest" href="manifest.webmanifest">\n'
            '<link rel="apple-touch-icon" href="icon-180.png">\n'
            '<meta name="apple-mobile-web-app-capable" content="yes">\n'
            '<meta name="apple-mobile-web-app-title" content="İngilizce B1">\n'
            '<meta name="theme-color" content="#2f6fed">\n</head>')
    sw = ('<script>if("serviceWorker" in navigator&&location.protocol==="https:")'
          '{navigator.serviceWorker.register("sw.js").catch(function(e){console.error(e);});}</script>\n</body>')
    (site / "index.html").write_text(html.replace("</head>", head, 1).replace("</body>", sw, 1), encoding="utf-8")
    print(f"{OUT} yazıldı: {len(rows)} kelime, {len(html.encode('utf-8')) // 1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
