"""Einen Steam-Guide als Text sichern: python steam_guide_text.py <guide_id> <zieldatei.md>
Abschnittstitel als ## , Bilder als [Bild: url]."""
import re, sys, html, urllib.request

sys.stdout.reconfigure(encoding="utf-8")
gid, out = sys.argv[1], sys.argv[2]
req = urllib.request.Request(f"https://steamcommunity.com/sharedfiles/filedetails/?id={gid}",
                             headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "en"})
with urllib.request.urlopen(req, timeout=30) as r:
    d = r.read().decode("utf-8", "replace")
title = re.search(r'<div class="workshopItemTitle">(.*?)</div>', d, re.S)
parts = [f"# {html.unescape(title.group(1)).strip() if title else gid}", f"Quelle: steamcommunity.com/sharedfiles/filedetails/?id={gid}", ""]
for m in re.finditer(r'<div class="subSectionTitle">(.*?)</div>\s*<div class="subSectionDesc">(.*?)</div>\s*<div style="clear: both">',
                     d, re.S):
    head, body = m.group(1), m.group(2)
    body = re.sub(r'<img[^>]*src="([^"]+)"[^>]*>', r"[Bild: \1]", body)
    body = re.sub(r"<br\s*/?>", "\n", body)
    body = re.sub(r"</?(div|li|tr|h\d)[^>]*>", "\n", body)
    body = re.sub(r"<[^>]+>", "", body)
    body = re.sub(r"\n{3,}", "\n\n", html.unescape(body)).strip()
    parts += [f"## {html.unescape(re.sub('<[^>]+>', '', head)).strip()}", body, ""]
open(out, "w", encoding="utf-8").write("\n".join(parts))
print(out, len(parts), "Zeilen-Blöcke", sum(len(p) for p in parts), "Zeichen")
