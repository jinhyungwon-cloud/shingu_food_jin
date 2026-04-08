import tkinter as tk
from tkinter import messagebox
import subprocess
import json
import urllib.parse
import urllib.request
import datetime

class SchoolMenuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🏫 신구대 학식 알리미")
        self.root.geometry("500x650")
        
        # 1. Title
        self.title_label = tk.Label(root, text="🍱 오늘의 식단", font=("Malgun Gothic", 18, "bold"))
        self.title_label.pack(pady=20)
        
        # 2. Buttons
        self.btn_frame = tk.Frame(root)
        self.btn_frame.pack(pady=10)
        
        self.btn_student_mirae = tk.Button(self.btn_frame, text="학생식당(미래창의관)", width=18, 
                                     command=lambda: self.fetch_menu("5", "학생식당(미래창의관)"))
        self.btn_student_mirae.grid(row=0, column=0, padx=5)

        self.btn_staff = tk.Button(self.btn_frame, text="교직원식당", width=15, 
                                   command=lambda: self.fetch_menu("6", "교직원식당"))
        self.btn_staff.grid(row=0, column=1, padx=5)
        
        self.btn_student_seo = tk.Button(self.btn_frame, text="학생식당(서관)", width=15, 
                                     command=lambda: self.fetch_menu("7", "학생식당(서관)"))
        self.btn_student_seo.grid(row=0, column=2, padx=5)
        
        # 3. Text area
        self.menu_text = tk.Text(root, height=18, width=55, font=("Malgun Gothic", 10))
        self.menu_text.pack(pady=20, padx=20)
        
        # 4. Telegram button
        self.btn_telegram = tk.Button(root, text="📨 현재 띄워진 식단을 텔레그램으로 전송", width=35, 
                                      command=self.send_telegram, state=tk.DISABLED, bg="#0088cc", fg="white", font=("Malgun Gothic", 10, "bold"))
        self.btn_telegram.pack(pady=10)
        
        self.current_menu_text = ""
        
    def fetch_menu(self, seq, name):
        self.menu_text.delete(1.0, tk.END)
        self.menu_text.insert(tk.END, f"[{name}] 데이터를 불러오는 중입니다...\n잠시만 기다려주세요.\n")
        self.btn_telegram.config(state=tk.DISABLED)
        self.root.update()
        
        try:
            today_dt = datetime.datetime.now()
            today_str = today_dt.strftime("%Y.%m.%d")
            today_compact = today_dt.strftime("%Y%m%d")

            url_date = "https://www.shingu.ac.kr/ajaxf/FR_BST_SVC/BistroDateInfo.do"
            url_menu = "https://www.shingu.ac.kr/ajaxf/FR_BST_SVC/BistroCarteInfo.do"

            # Fetch date
            cmd_date = ['curl.exe', '-s', '-k', '-X', 'POST', url_date, '-d', 'MENU_ID=1630', '-d', 'BISTRO_SEQ=7']
            res_date = subprocess.run(cmd_date, stdout=subprocess.PIPE, text=True, encoding='utf-8')
            try:
                date_data = json.loads(res_date.stdout)['data'][0]
                start_day = date_data['CURRENT_WEEK_MON_DAY']
                end_day = date_data['CURRENT_WEEK_FRI_DAY']
            except Exception:
                start_day = ""
                end_day = ""

            # Fetch menu for specific SEQ
            cmd_menu = ['curl.exe', '-s', '-k', '-X', 'POST', url_menu, '-d', 'MENU_ID=1630', '-d', f'BISTRO_SEQ={seq}', '-d', f'START_DAY={start_day}', '-d', f'END_DAY={end_day}']
            res_menu = subprocess.run(cmd_menu, stdout=subprocess.PIPE, text=True, encoding='utf-8')
            menu_list = json.loads(res_menu.stdout).get('data', [])

            today_menu = next((item for item in menu_list if str(item.get("STD_DT")) == today_compact), None)

            if not today_menu:
                message = f"🏫 밥 먹자! 신구대 {name}\n\n오늘({today_str})의 식단 정보가 홈페이지에 등록되지 않았습니다."
            else:
                message = f"🏫 오늘의 신구대 {name} 식단 ({today_str})\n\n"
                for i in range(1, 4):
                    carte_name = today_menu.get(f"CARTE{i}_NM")
                    carte_cont = today_menu.get(f"CARTE{i}_CONT")
                    if carte_cont and carte_cont.strip():
                        emoji = "🍙" if carte_name and "조식" in str(carte_name) else "🍱"
                        message += f"{emoji} {carte_name}\n{carte_cont.strip()}\n\n"
            
            self.current_menu_text = message
            self.menu_text.delete(1.0, tk.END)
            self.menu_text.insert(tk.END, message)
            self.btn_telegram.config(state=tk.NORMAL)
            
        except Exception as e:
            messagebox.showerror("오류", f"데이터를 가져오지 못했습니다.\n{e}")
            self.menu_text.delete(1.0, tk.END)
            self.menu_text.insert(tk.END, "오류가 발생했습니다.")

    def send_telegram(self):
        if not self.current_menu_text:
            messagebox.showwarning("경고", "먼저 식단을 불러와주세요.")
            return
            
        token = '8794623380:AAEXfBy4cziSprvvuIucGycCRDkrIKJBSRQ'
        chat_id = '8714490925'
        encoded_text = urllib.parse.quote(self.current_menu_text)
        tg_url = f"https://api.telegram.org/bot{token}/sendMessage?chat_id={chat_id}&text={encoded_text}"
        
        req = urllib.request.Request(tg_url)
        try:
            with urllib.request.urlopen(req) as response:
                result = response.read().decode('utf-8')
                res_dict = json.loads(result)
                if res_dict.get("ok"):
                    messagebox.showinfo("성공", "텔레그램으로 메세지를 성공적으로 전송했습니다!")
                else:
                    messagebox.showerror("오류", "전송에 실패했습니다.")
        except Exception as e:
            messagebox.showerror("전송 실패", f"텔레그램 전송 중 오류가 발생했습니다.\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = SchoolMenuApp(root)
    root.mainloop()
