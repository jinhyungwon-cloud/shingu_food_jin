from bs4 import BeautifulSoup

with open('menu.html', 'r', encoding='utf-8') as f:
    html = f.read()

soup = BeautifulSoup(html, 'html.parser')
tables = soup.find_all('table')

if tables:
    for tr in tables[0].find_all('tr'):
        cells = tr.find_all(['th', 'td'])
        row_text = [cell.get_text(separator=' ', strip=True).replace('\r', '').replace('\n', ' ') for cell in cells]
        print(" | ".join(row_text))
else:
    print("No tables found")
