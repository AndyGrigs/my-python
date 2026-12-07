import time
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

CATALOG_URL = "https://wisdomlib.ru/catalog/pritchi-pro-hodju-nasreddina"   # адреса сторінки каталогу
LINK_SELECTOR = "div.story a"
TITLE_SELECTOR = "div.heading h1"
TEXT_SELECTOR = "#story-detail .text"

out = Path("pritchi")
out.mkdir(exist_ok=True)

def get_soup(url, retries=3):
    for attempt in range(1, retries + 1):
        try:
            r = requests.get(url, timeout=(10, 60), headers={"User-Agent": "Mozilla/5.0"})
            r.raise_for_status()
            return BeautifulSoup(r.content, "html.parser")
        except requests.RequestException as e:
            print(f"Спроба {attempt}/{retries} невдала для {url}: {e.__class__.__name__}")
            time.sleep(3 * attempt)
    return None

catalog = get_soup(CATALOG_URL)
links = sorted({urljoin(CATALOG_URL, a["href"])
                for a in catalog.select(LINK_SELECTOR)})
print("Знайдено посилань:", len(links))

for url in links:
    name = url.rstrip("/").split("/")[-1]
    if (out / f"{name}.txt").exists():
        continue                               # already downloaded
    soup = get_soup(url)
    if soup is None:
        print("Пропущено:", url)
        continue
    title = soup.select_one(TITLE_SELECTOR)
    block = soup.select_one(TEXT_SELECTOR)
    if not block:
        print("Текст не знайдено:", url)
        continue

    paragraphs = [p.get_text().strip() for p in block.select("p")]
    text = "\n\n".join(p for p in paragraphs if p)
    title_text = title.get_text(strip=True) if title else ""

    name = url.rstrip("/").split("/")[-1]      # 1709
    (out / f"{name}.txt").write_text(
        f"{title_text}\n{url}\n\n{text}", encoding="utf-8")
    print("OK", name, title_text)
    time.sleep(1)