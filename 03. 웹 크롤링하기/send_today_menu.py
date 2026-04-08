import subprocess
import json
import urllib.parse
import urllib.request
import datetime

url_date = "https://www.shingu.ac.kr/ajaxf/FR_BST_SVC/BistroDateInfo.do"
url_menu = "https://www.shingu.ac.kr/ajaxf/FR_BST_SVC/BistroCarteInfo.do"
today_dt = datetime.datetime.now()
today_str = today_dt.strftime("%Y.%m.%d")
today_compact = today_dt.strftime("%Y%m%d")

cmd_date = [
    'curl.exe', '-s', '-k', '-X', 'POST', url_date,
    '-d', 'MENU_ID=1630', '-d', 'BISTRO_SEQ=7'
]
res_date = subprocess.run(cmd_date, stdout=subprocess.PIPE, text=True, encoding='utf-8')
try:
    date_data = json.loads(res_date.stdout)['data'][0]
    start_day = date_data['CURRENT_WEEK_MON_DAY']
    end_day = date_data['CURRENT_WEEK_FRI_DAY']
except Exception:
    start_day = ""
    end_day = ""

cmd_menu = [
    'curl.exe', '-s', '-k', '-X', 'POST', url_menu,
    '-d', 'MENU_ID=1630',
    '-d', 'BISTRO_SEQ=7',
    '-d', f'START_DAY={start_day}',
    '-d', f'END_DAY={end_day}'
]
res_menu = subprocess.run(cmd_menu, stdout=subprocess.PIPE, text=True, encoding='utf-8')
try:
    data = json.loads(res_menu.stdout)
    menu_list = data.get('data', [])
except Exception:
    menu_list = []

today_menu = None
for item in menu_list:
    if str(item.get("STD_DT")) == today_compact:
        today_menu = item
        break

if not today_menu:
    message = f"🏫 밥 먹자! 신구대 (서관)\n\n오늘({today_str})의 식단 정보가 홈페이지에 등록되지 않았습니다."
else:
    message = f"🏫 오늘의 신구대 학생식당(서관) 식단 ({today_str})\n\n"
    for i in range(1, 4):
        carte_name = today_menu.get(f"CARTE{i}_NM")
        carte_cont = today_menu.get(f"CARTE{i}_CONT")
        if carte_cont and carte_cont.strip():
            emoji = "🍙" if carte_name and "조식" in str(carte_name) else "🍱"
            message += f"{emoji} {carte_name}\n{carte_cont.strip()}\n\n"

token = '8794623380:AAEXfBy4cziSprvvuIucGycCRDkrIKJBSRQ'
chat_id = '8714490925'
encoded_text = urllib.parse.quote(message)
tg_url = f"https://api.telegram.org/bot{token}/sendMessage?chat_id={chat_id}&text={encoded_text}"
req = urllib.request.Request(tg_url)
try:
    with urllib.request.urlopen(req) as response:
        result = response.read().decode('utf-8')
        print("Telegram Response Sent Successfully")
except Exception as e:
    print("Telegram Error:", e)
