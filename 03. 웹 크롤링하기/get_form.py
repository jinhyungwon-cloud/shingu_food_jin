from bs4 import BeautifulSoup

with open('menu.html', 'r', encoding='utf-8') as f:
    text = f.read()

soup = BeautifulSoup(text, 'html.parser')
form = soup.find(id='sendForm')
if form:
    for inp in form.find_all('input'):
        print(inp.get('name'), "=", inp.get('value'))
else:
    print("Form not found")
