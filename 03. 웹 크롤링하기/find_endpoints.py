import re

with open('menu.html', 'r', encoding='utf-8') as f:
    text = f.read()

urls = set(re.findall(r'url\s*:\s*["\']([^"\']+)["\']', text))
print("Found URLs:")
for u in urls:
    print(u)
