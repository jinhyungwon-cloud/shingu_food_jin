import re

with open('menu.html', 'r', encoding='utf-8') as f:
    text = f.read()

keywords = ['식당', '교직원', '메뉴', '월요일', '수요일', '식단', 'iframe', 'ajax', 'json']
for kw in keywords:
    matches = [m.start() for m in re.finditer(kw, text)]
    if matches:
        print(f"Found '{kw}' at {len(matches)} locations.")
        for idx in matches[:2]:
            start = max(0, idx - 100)
            end = min(len(text), idx + 200)
            print(f"--- Snippet for '{kw}' ---")
            print(text[start:end])
            print("-" * 50)
