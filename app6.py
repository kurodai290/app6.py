import tkinter as tk
from tkinter import messagebox
import time

class ClickerGame:
    def __init__(self, root):
        self.root = root
        self.root.title("10秒で稼げ！マーケット")
        self.root.geometry("400x500")

        # ゲーム変数
        self.money = 0
        self.click_power = 1
        self.auto_income = 0
        self.time_left = 10
        self.is_running = False

        # UI要素
        self.label_money = tk.Label(root, text="資産: 0円", font=("MS Gothic", 20))
        self.label_money.pack(pady=20)

        self.label_timer = tk.Label(root, text=f"残り時間: {self.time_left}秒", font=("MS Gothic", 15))
        self.label_timer.pack()

        self.btn_click = tk.Button(root, text="クリックして稼ぐ！", command=self.click, 
                                   width=20, height=3, state=tk.DISABLED)
        self.btn_click.pack(pady=20)

        self.btn_shop = tk.Button(root, text=f"施設購入 (50円): +1/秒", command=self.buy_facility, state=tk.DISABLED)
        self.btn_shop.pack()

        self.btn_start = tk.Button(root, text="ゲームスタート！", command=self.start_game)
        self.btn_start.pack(pady=30)

    def start_game(self):
        self.money = 0
        self.time_left = 10
        self.auto_income = 0
        self.is_running = True
        self.btn_start.config(state=tk.DISABLED)
        self.btn_click.config(state=tk.NORMAL)
        self.btn_shop.config(state=tk.NORMAL)
        self.update_timer()
        self.process_auto_income()

    def click(self):
        self.money += self.click_power
        self.update_display()

    def buy_facility(self):
        if self.money >= 50:
            self.money -= 50
            self.auto_income += 5
            self.update_display()

    def update_display(self):
        self.label_money.config(text=f"資産: {self.money}円\n(秒給: {self.auto_income}円)")

    def update_timer(self):
        if self.time_left > 0:
            self.time_left -= 1
            self.label_timer.config(text=f"残り時間: {self.time_left}秒")
            self.root.after(1000, self.update_timer)
        else:
            self.end_game()

    def process_auto_income(self):
        if self.is_running:
            self.money += self.auto_income
            self.update_display()
            self.root.after(1000, self.process_auto_income)

    def end_game(self):
        self.is_running = False
        self.btn_click.config(state=tk.DISABLED)
        self.btn_shop.config(state=tk.DISABLED)
        self.btn_start.config(state=tk.NORMAL)
        messagebox.showinfo("終了！", f"最終資産は {self.money}円 でした！")

if __name__ == "__main__":
    root = tk.Tk()
    game = ClickerGame(root)
    root.mainloop()
