"""Печатает ссылки только для выбранных редактором открытых проектов."""
import argparse
import json
import re
from html import escape
from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError

projects = json.loads(Path(__file__).with_name("projects.json").read_text(encoding="utf-8"))
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("names", nargs="+", choices=list(projects))
args = parser.parse_args()
links = []
for name, title in projects.items():
    if name not in args.names:
        continue
    if not re.fullmatch("[a-z0-9-]+", name):
        parser.error("Неверное имя проекта")
    repo = f"dendenlarin/{name}-research"
    address = f"https://github.com/{repo}"
    for url in [address] + [f"https://raw.githubusercontent.com/{repo}/HEAD/{file}"
                            for file in ("README.md", "AGENTS.md", "SKILL.md", "LOG.md")]:
        try:
            with urlopen(url, timeout=12) as response:
                if response.status != 200 or response.url != url or not response.read(1024).strip():
                    parser.error(f"Проверьте {url}")
        except (URLError, TimeoutError) as error:
            parser.error(f"{url} — {error}")
    links.append(f'<a href="{address}">{escape(title)}</a>')
print("\n".join(links))
