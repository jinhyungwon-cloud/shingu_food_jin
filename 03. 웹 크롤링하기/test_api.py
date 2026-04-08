import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

url1 = "https://www.shingu.ac.kr/ajaxf/FR_BST_SVC/BistroDateInfo.do"
url2 = "https://www.shingu.ac.kr/ajaxf/FR_BST_SVC/BistroInfo.do"

headers = {
    'User-Agent': 'Mozilla/5.0'
}

data = {
    'MENU_ID': '1630',
    'SITE_NO': '2',
    'BISTRO_SEQ': '1' # Try 1 or 6 or 7 based on earlier findings
}

try:
    print("Testing BistroInfo.do...")
    response = requests.post(url2, headers=headers, data=data, verify=False, timeout=5)
    print(response.text[:500])
except Exception as e:
    print(e)

try:
    print("\nTesting BistroDateInfo.do...")
    response = requests.post(url1, headers=headers, data=data, verify=False, timeout=5)
    print(response.text[:500])
except Exception as e:
    print(e)
