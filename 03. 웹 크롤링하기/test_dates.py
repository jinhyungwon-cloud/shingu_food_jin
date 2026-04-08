import subprocess
import json

url_date = "https://www.shingu.ac.kr/ajaxf/FR_BST_SVC/BistroDateInfo.do"
url_menu = "https://www.shingu.ac.kr/ajaxf/FR_BST_SVC/BistroCarteInfo.do"

cmd_date = [
    'curl.exe', '-s', '-k', '-X', 'POST', url_date,
    '-d', 'MENU_ID=1630', '-d', 'BISTRO_SEQ=1'
]
res_date = subprocess.run(cmd_date, stdout=subprocess.PIPE, text=True, encoding='utf-8')
try:
    date_data = json.loads(res_date.stdout)['data'][0]
    start_day = date_data['CURRENT_WEEK_MON_DAY']
    end_day = date_data['CURRENT_WEEK_FRI_DAY']
    print(f"Got dates: START_DAY={start_day}, END_DAY={end_day}")
except Exception as e:
    start_day = "2026.03.30"
    end_day = "2026.04.03"

for seq in range(1, 10):
    cmd_menu = [
        'curl.exe', '-s', '-k', '-X', 'POST', url_menu,
        '-d', 'MENU_ID=1630',
        '-d', f'BISTRO_SEQ={seq}',
        '-d', f'START_DAY={start_day}',
        '-d', f'END_DAY={end_day}'
    ]
    res_menu = subprocess.run(cmd_menu, stdout=subprocess.PIPE, text=True, encoding='utf-8')
    try:
        data = json.loads(res_menu.stdout).get('data', [])
        if data:
            print(f"BISTRO_SEQ={seq} has {len(data)} items for {start_day}!")
    except Exception:
        pass
