import subprocess
import json

base_cmd = ['curl.exe', '-s', '-k', '-X', 'POST', 'https://www.shingu.ac.kr/ajaxf/FR_BST_SVC/BistroCarteInfo.do', '-d', 'MENU_ID=1630']

for seq in range(1, 10):
    cmd = base_cmd + ['-d', f'BISTRO_SEQ={seq}']
    res = subprocess.run(cmd, stdout=subprocess.PIPE, text=True)
    try:
        data = json.loads(res.stdout)
        if data.get('data'):
            print(f"BISTRO_SEQ={seq}: FOUND {len(data['data'])} items!")
            print(json.dumps(data['data'][:2], ensure_ascii=False, indent=2))
    except Exception as e:
        pass
