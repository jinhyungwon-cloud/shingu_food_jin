import requests
import urllib3
from bs4 import BeautifulSoup

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

url = "https://www.shingu.ac.kr/cms/FR_CON/index.do?MENU_ID=1630"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

try:
    response = requests.get(url, headers=headers, verify=False, timeout=10)
    html = response.text
    soup = BeautifulSoup(html, 'html.parser')
    
    tables = soup.find_all('table')
    if not tables:
        print("No tables found. Printing body text preview:")
        print(soup.body.get_text(separator=' ', strip=True)[:1000])
    else:
        print(f"Found {len(tables)} tables.")
        for i, t in enumerate(tables):
            print(f"--- Table {i} ---")
            rows = t.find_all('tr')
            for j, row in enumerate(rows[:5]):
                print(f"Row {j}: {row.get_text(separator=' | ', strip=True)}")
except Exception as e:
    print(f"Error: {e}")
