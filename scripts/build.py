"""Generate the static, crawlable directory from apps.json."""
import json
from pathlib import Path
from html import escape
root=Path(__file__).resolve().parents[1]
apps=json.loads((root/"apps.json").read_text())
ui=json.loads((root/"assets/labels.json").read_text())
icons=json.loads((root/"assets/icons.json").read_text())
ids=set()
for a in apps:
    assert a["id"] not in ids, "Duplicate app id"
    ids.add(a["id"])
    assert a["url"].startswith("https://") and a["repository"].startswith("https://")
    assert a.get("url_en",a["url"]).startswith("https://")
    for lang in ("ru","en"):
        assert a["name"][lang] and a["description"][lang]
def e(v): return escape(str(v),quote=True)
for lang in ("ru","en"):
    t=ui[lang]
    en=lang=="en"
    prefix="../" if en else ""
    url="https://ikalmykia.github.io/"+("en/" if en else "")
    cards=[]
    for a in apps:
        cat=a["category"]
        icon=a.get("icon","other")
        tags="".join(f"<span>{e(v)}</span>" for v in a["features"][lang])
        link=a.get("url_en",a["url"]) if en else a["url"]
        cards.append(f'<article class="app" data-category="{e(cat)}"><div class="icon {e(icon)}">{icons.get(icon,icons["other"])}</div><span class="category">{e(t.get(cat,t["other"]))}</span><h2>{e(a["name"][lang])}</h2><p>{e(a["description"][lang])}</p><div class="tags">{tags}</div><div class="actions"><a class="button" href="{e(link)}">{e(t["open"])} ↗</a><a class="source" href="{e(a["repository"])}">{e(t["code"])}</a></div></article>')
    categories="".join(f'<option value="{e(c)}">{e(t.get(c,t["other"]))}</option>' for c in dict.fromkeys(a["category"] for a in apps))
    template=(root/"assets/template.html").read_text()
    values={**{k:e(v) for k,v in t.items()},"lang":lang,"url":url,"prefix":prefix,"home":"../" if en else "./","enlink":"./" if en else "en/","ruactive":"" if en else ' aria-current="page"',"enactive":' aria-current="page"' if en else "","cards":"\n".join(cards),"categories":categories,"n":str(len(apps))}
    import re
    page=re.sub(r"\{\{([a-zA-Z0-9_]+)\}\}",lambda m:values[m.group(1)],template)
    dest=root/("en/index.html" if en else "index.html")
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(page)
