import os,json,urllib.request,re,html,hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
token=os.environ["PORTFOLIO_TOKEN"]
if not token: raise SystemExit("Configure PORTFOLIO_TOKEN")
repos=[]
page=1
while True:
 req=urllib.request.Request(f"https://api.github.com/user/repos?affiliation=owner&per_page=100&page={page}",headers={"Authorization":"Bearer "+token,"Accept":"application/vnd.github+json"})
 with urllib.request.urlopen(req) as res: batch=json.load(res)
 repos.extend(batch)
 if len(batch)<100: break
 page+=1
owner="razahasnain0300-max"
repos=[r for r in repos if r["owner"]["login"].lower()==owner and r["name"].lower()!=owner]
p=Path("README.md")
s=p.read_text()
# Preserve existing curated cards; append newly discovered names only.
mapping={"5D-interacting---ARE-Business-Card","5D-3D-interacting---ARE-Business-Card","amaken-real-estate-ceo","ceo-amaken-realestate","goev-pk","fatima-boutique","hadia-collection","rehabconnects","javiz","overthetop","syedscollection","ganidesigner","dr.shoaib.zafar","medboostpro","Telal-Al-Qema-Contracting","amakenrealestate","kanzstore","meemconnects","rtmsmachine","imranlaw","companyweb","herhaven","upstandfitoutservices","syedscollectestore"}
extra=sorted({r["name"] for r in repos}-mapping,key=str.lower)
start="<!-- AUTO-ADDITIONAL-PRIVATE:START -->"
end="<!-- AUTO-ADDITIONAL-PRIVATE:END -->"
lines=[start]
for i in range(0,len(extra),5):
 lines.extend([f"<details><summary><b>LOAD MORE PROJECTS — {25+i}–{24+i+len(extra[i:i+5])}</b></summary>",""])
 for name in extra[i:i+5]:
  slug="auto-"+hashlib.sha256(name.encode()).hexdigest()[:16]
  title=html.escape(name.replace("-"," ").replace("_"," ").upper())
  template=Path("assets/projects/companyweb.svg").read_text()
  card=template.replace("COMPANY WEB",title).replace("Corporate Website","Software Project").replace('font-size="65"',f'font-size="{min(65, max(12, int(1200/max(len(title),1))))}"')
  ET.fromstring(card)
  Path(f"assets/projects/{slug}.svg").write_text(card)
  lines.extend([f'<a id="{slug}"></a>',"",f'[![Project showcase](https://raw.githubusercontent.com/{owner}/{owner}/main/assets/projects/{slug}.svg)](#{slug})',"",f"<details><summary><b>{html.escape(name)}</b></summary>","","Project preview; implementation and deployment not verified.","","</details>",""])
 lines.extend(["</details>",""])
lines.append(end)
block="\n".join(lines)
if start in s: s=re.sub(re.escape(start)+r".*?"+re.escape(end),lambda _:block,s,flags=re.S)
else: s=s.replace("<b>All 24 portfolio entries are now shown.</b>",block)
s=re.sub(r"TOTAL_PROJECTS-\d+-",f"TOTAL_PROJECTS-{len(repos)}-",s)
p.write_text(s)
