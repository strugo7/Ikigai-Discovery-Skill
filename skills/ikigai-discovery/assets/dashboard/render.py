"""Render an offline career dashboard from a user-approved JSON profile."""
import argparse
import html
import json
from pathlib import Path
from urllib.parse import urlsplit

LABELS = {
    "en": dict(title="My career compass", profile="Profile", ikigai="My Ikigai", strengths="Strengths and evidence", challenges="Development areas", interests="Interests", values="Values", conditions="Conditions for success", constraints="Constraints", tracks="Career directions", cvs="CV registry", actions="Next actions", connections="Career companion setup", unknowns="Open questions", love="What I love", good="What I can do", needs="What needs I care about", paid="Potential paid value", fit="Alignment and evidence", gaps="Gaps to address", market="Market verification", next="Next experiment", horizon="Horizon", source="Open source", file="Open file", empty="Not yet established", note="A dated snapshot, not a live connected system. Career preferences are provisional; connections and automation require actual authorization and verification."),
    "he": dict(title="המצפן המקצועי שלי", profile="הפרופיל שלי", ikigai="האיקיגאי שלי", strengths="חוזקות וראיות", challenges="אתגרים וכיווני פיתוח", interests="תחומי עניין", values="ערכים", conditions="תנאים להצלחה", constraints="אילוצים", tracks="מסלולים מקצועיים", cvs="קורות חיים לפי מסלול", actions="צעדים להמשך", connections="הגדרת סוכן הקריירה", unknowns="שאלות פתוחות", love="מה אני אוהב/ת", good="מה אני יודע/ת לעשות", needs="צרכים שחשובים לי", paid="ערך אפשרי בתשלום", fit="התאמה וראיות", gaps="פערים להשלמה", market="אימות השוק", next="התנסות הבאה", horizon="טווח", source="פתיחת מקור", file="פתיחת קובץ", empty="טרם הוגדר", note="תמונת מצב מתוארכת, לא מערכת פעילה המחוברת לחשבונות. הכיוונים זמניים; חיבורים ואוטומציה מחייבים הרשאה ואימות בפועל.")
}
STYLE = """
:root{color-scheme:light;--paper:#f5f4ef;--ink:#1c302c;--muted:#53635d;--accent:#235f51;--line:#d8e1d9;--card:#fff;--soft:#e9f1e9}
*{box-sizing:border-box}body{margin:0;background:var(--paper);font:16px/1.65 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif;color:var(--ink)}main{max-width:1120px;margin:auto;padding:clamp(18px,4vw,56px)}
header{padding:clamp(24px,5vw,52px);border-radius:24px;background:#153d35;color:#fff;overflow-wrap:anywhere}header p{max-width:75ch;margin:.7rem 0;color:#e6f1eb}h1{font-size:clamp(2rem,5vw,3.6rem);line-height:1.15;margin:.35em 0}h2{font-size:1.65rem;line-height:1.25;margin:0 0 .95rem}h3{font-size:1.12rem;line-height:1.35;margin:0 0 .5rem}p,ul{margin:.5rem 0}ul{padding-inline-start:1.2rem}nav{display:flex;gap:8px;flex-wrap:wrap;margin:1.5rem 0}nav a{border:1px solid var(--line);border-radius:20px;padding:.35rem .8rem;background:#fff;color:var(--accent);text-decoration:none}a{color:var(--accent);text-decoration-thickness:1px;text-underline-offset:3px;overflow-wrap:anywhere}a:focus-visible{outline:3px solid #b07e25;outline-offset:3px}section{margin:2rem 0;scroll-margin:1rem}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:14px}.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;overflow-wrap:anywhere;break-inside:avoid}.card p{white-space:pre-wrap}.purpose{border-inline-start:4px solid #a9cf98;border-radius:0;padding-inline-start:1rem;font-size:1.2rem}.quiet{color:var(--muted);font-size:.9rem}.status{font-size:.82rem;font-weight:600;color:#214a40;background:var(--soft);display:inline-block;border-radius:6px;padding:.15rem .55rem;margin:0 0 .5rem}.field{margin-top:.85rem}.field strong{display:block;color:var(--accent);font-size:.84rem}.petal{border-top:4px solid #93b9a5}.petal:nth-child(2){border-top-color:#c5a665}.petal:nth-child(3){border-top-color:#7c9ca5}.petal:nth-child(4){border-top-color:#b69197}.foot{border-top:1px solid var(--line);padding-top:1rem;color:var(--muted)}
@media print{body{background:#fff}main{max-width:none;padding:0}header{background:#fff;color:#153d35;border:1px solid #aaa}header p{color:#153d35}nav{display:none}.card{break-inside:avoid;border-color:#bbb}h2{break-after:avoid}.grid{grid-template-columns:repeat(2,minmax(0,1fr))}a{color:#153d35}}
"""
def esc(v):
    return html.escape(str(v if v is not None else ""), quote=True)

def render(data):
    lang = "he" if str(data.get("language","en")).lower().startswith("he") else "en"
    t = LABELS[lang]; direction = "rtl" if lang == "he" else "ltr"
    empty = t["empty"]
    def val(v):
        return esc(v if v not in ("", None) else empty)
    def arr(v):
        return v if isinstance(v,list) else []
    def status(v):
        return '<span class="status">'+val(v)+'</span>'
    def li(v):
        xs=arr(v)
        return "<ul>"+"".join("<li>"+val(x)+"</li>" for x in xs)+"</ul>" if xs else "<p>"+esc(empty)+"</p>"
    def link(url, label):
        try:
            p=urlsplit(str(url or ""))
            if p.scheme.lower()=="https" and p.hostname and not p.username and not p.password:
                return f'<p><a href="{esc(url)}" rel="noopener noreferrer">{esc(label)}</a></p>'
        except ValueError: pass
        return ""
    def card(title,body,cls=""):
        return f'<article class="card {cls}"><h3>{val(title)}</h3>{body}</article>'
    def cards(items,fn):
        return '<div class="grid">'+("".join(fn(x) for x in arr(items) if isinstance(x,dict)) or card(empty,""))+'</div>'
    def section(k,content):
        return f'<section id="{k}"><h2>{esc(t[k])}</h2>{content}</section>'
    def field(key, value):
        return f'<div class="field"><strong>{esc(t[key])}</strong><p>{val(value)}</p></div>'
    ik=data.get("ikigai",{}); ik=ik if isinstance(ik,dict) else {}
    navkeys=["profile","ikigai","strengths","challenges","tracks","cvs","actions","connections"]
    nav='<nav aria-label="'+esc(t["title"])+'">'+''.join(f'<a href="#{k}">{esc(t[k])}</a>' for k in navkeys)+'</nav>'
    profile='<div class="grid">'+''.join(card(t[k],li(data.get(k))) for k in ["interests","values","conditions","constraints"])+'</div>'
    petals='<div class="grid">'+''.join(card(t[k],li(ik.get(k)),"petal") for k in ["love","good","needs","paid"])+'</div>'
    def evidence(x): return card(x.get("title"),status(x.get("status"))+"<p>"+val(x.get("detail"))+"</p>")
    def track(x):
        return card(x.get("title"),'<p class="quiet">'+val(" / ".join(map(str,arr(x.get("keywords")))))+'</p>'+''.join(field(k,x.get(k)) for k in ["fit","gaps","market","next","horizon"])+link(x.get("url"),t["source"]))
    def cv(x): return card(x.get("track"),status(x.get("status"))+'<p>'+val(x.get("filename"))+'</p><p class="quiet">'+val(x.get("version"))+'</p>'+link(x.get("url"),t["file"]))
    def action(x): return card(x.get("title"),'<p class="quiet">'+val(x.get("date"))+'</p><p>'+val(x.get("detail"))+'</p>')
    def conn(x): return card(x.get("title"),status(x.get("status"))+'<p>'+val(x.get("detail"))+'</p>'+link(x.get("url"),t["source"]))
    sections = [section("profile",profile),section("ikigai",petals),section("strengths",cards(data.get("strengths"),evidence)),section("challenges",cards(data.get("challenges"),evidence)),section("tracks",cards(data.get("tracks"),track)),section("cvs",cards(data.get("cvs"),cv)),section("actions",cards(data.get("actions"),action)),section("unknowns",'<div class="card">'+li(data.get("unknowns"))+'</div>'),section("connections",cards(data.get("connections"),conn))]
    return f'<!DOCTYPE html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(t["title"])}</title><style>{STYLE}</style></head><body><main><header><p>{val(data.get("date"))} | {val(data.get("status"))}</p><h1>{esc(t["title"])}</h1><p>{val(data.get("summary"))}</p><p class="purpose">{val(data.get("purpose"))}</p></header>{nav}{"".join(sections)}<footer class="foot">{esc(t["note"])}</footer></main></body></html>'

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("profile",type=Path)
    p.add_argument("output",type=Path)
    args=p.parse_args()
    data=json.loads(args.profile.read_text(encoding="utf-8"))
    if not isinstance(data,dict): p.error("Profile must be a JSON object.")
    args.output.write_text(render(data),encoding="utf-8")

