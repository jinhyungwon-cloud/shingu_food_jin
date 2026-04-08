import re

with open('menu.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('ajaxf')
if idx != -1:
    start = max(0, idx - 1000)
    end = min(len(text), idx + 2000)
    with open('ajax_code.txt', 'w', encoding='utf-8') as out:
        out.write(text[start:end])
    print("Extracted to ajax_code.txt")
else:
    print("ajaxf not found")
