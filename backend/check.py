import requests
from bs4 import BeautifulSoup

url = "https://www.jarir.com/sa-en/fuji-instax-mini-evo-film-camera-640756.html"
r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=20)
print("Status:", r.status_code)

soup = BeautifulSoup(r.text, "html.parser")
for tag in soup.find_all("script", type="application/ld+json"):
    print("JSON-LD:", tag.get_text()[:1000])
for tag in soup.find_all("meta"):
    key = tag.get("property") or tag.get("itemprop") or ""
    if "price" in key.lower():
        print("Meta:", key, tag.get("content"))
print("899 in HTML:", "899" in r.text)