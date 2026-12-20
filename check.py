"""Проверка структуры, без сети и исполнения команд из отчёта."""
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit


def filled(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(field)


def check(record):
    if not isinstance(record, dict):
        raise ValueError("ожидается объект")
    for key in ("question", "selection", "observation", "countercheck", "limits", "reuse"):
        filled(record.get(key), key)
    if record.get("outcome") not in ("поддержано", "опровергнуто", "неясно"):
        raise ValueError("outcome")
    for key in ("authors", "steps", "sources"):
        items = record.get(key)
        if not isinstance(items, list) or not items:
            raise ValueError(key)
        for item in items:
            if key != "sources":
                filled(item, key)
                continue
            if not isinstance(item, dict):
                raise ValueError(key)
            for field in ("author", "url", "version", "rights"):
                filled(item.get(field), field)
            url = urlsplit(item["url"])
            if url.scheme != "https" or not url.hostname or url.username is not None:
                raise ValueError("нужен адрес источника HTTPS без учётных данных")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("python3 check.py путь-к-отчёту.json")
    try:
        check(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    except (OSError, ValueError) as error:
        sys.exit(f"Проверьте поле или файл — {error}")
    print("Обязательные поля заполнены. Вывод и права проверяет редактор.")
