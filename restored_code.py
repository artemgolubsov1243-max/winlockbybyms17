import tkinter as tk
import random
import time
import os
import sys
import threading

# --- CONFIG ---
NICK = "Артем тг byms17"
PASS = "777"
ATTEMPTS = 3
IS_LIVE = True
MUSIC_NAME = "h06Ju3ul.mp3"

def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

AUDIO_PATH = resource_path(MUSIC_NAME)

class FinalVirus:
    def __init__(self, root):
        self.root = root
        
        # --- ЗАПУСК МУЗЫКИ (Играет в фоне) ---
        self.start_audio()
        
        # Разрешаем Alt+F4, но при закрытии музыка стопнется
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        self.root.attributes('-fullscreen', True, '-topmost', True)
        self.root.configure(bg='black')
        self.root.config(cursor="none")
        
        self.canvas = tk.Canvas(root, bg='black', highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.attempts_left = ATTEMPTS
        self.skulls = []
        self.setup_ui()
        self.spawn_skulls()
        self.animate()

    def start_audio(self):
        if os.path.exists(AUDIO_PATH):
            # Запуск бесконечного цикла музыки
            cmd = f"ffplay -nodisp -autoexit -loop 0 '{AUDIO_PATH}' > /dev/null 2>&1"
            threading.Thread(target=lambda: os.system(cmd), daemon=True).start()

    def stop_audio(self):
        """ Убивает процесс музыки """
        os.system("pkill ffplay > /dev/null 2>&1")

    def on_closing(self):
        self.stop_audio()
        self.root.destroy()

    def setup_ui(self):
        self.canvas.create_text(self.root.winfo_screenwidth()//2, 80, 
                               text=f"BY: {NICK}", 
                               font=("Courier", 40, "bold"), fill="#00FF00")

        self.timer_label = self.canvas.create_text(self.root.winfo_screenwidth()//2, 250, 
                                                  text="FATAL SYSTEM ERROR", 
                                                  font=("Courier", 55, "bold"), fill="#00FF00")
        
        self.info_label = self.canvas.create_text(self.root.winfo_screenwidth()//2, 350, 
                                                text=f"ОСТАЛОСЬ ШАНСОВ: {self.attempts_left}", 
                                                font=("Courier", 25), fill="red")

        self.entry = tk.Entry(self.root, font=("Courier", 50), show="☠", 
                             bg="#001100", fg="#00FF00", justify='center', borderwidth=0)
        self.canvas.create_window(self.root.winfo_screenwidth()//2, 500, window=self.entry)
        self.entry.focus_set()

    def spawn_skulls(self):
        for _ in range(20):
            x, y = random.randint(0, 1900), random.randint(0, 1000)
            skull = self.canvas.create_text(x, y, text="☠", font=("Courier", random.randint(30, 70)), fill="#006600")
            dx, dy = random.randint(-8, 8), random.randint(-8, 8)
            self.skulls.append([skull, dx, dy])

    def animate(self):
        if IS_LIVE:
            for s in self.skulls:
                self.canvas.move(s[0], s[1], s[2])
                pos = self.canvas.coords(s[0])
                if pos[0] < 0 or pos[0] > 1900: s[1] = -s[1]
                if pos[1] < 0 or pos[1] > 1000: s[2] = -s[2]
            
            if random.random() > 0.97:
                self.canvas.configure(bg="#003300")
                self.root.after(30, lambda: self.canvas.configure(bg="black"))
                
            self.root.after(20, self.animate)

    def fake_dir_s(self):
        # ТЕПЕРЬ ТУТ НЕТ STOP_AUDIO - музыка продолжает играть!
        self.canvas.delete("all")
        self.root.configure(bg="black")
        
        console = tk.Text(self.root, bg="black", fg="#00FF00", font=("Courier", 11), borderwidth=0)
        console.pack(fill="both", expand=True)
        
        paths = ["C:\\Windows\\System32\\", "C:\\Windows\\Fonts\\", "C:\\Windows\\Logs\\", "C:\\Users\\Public\\"]
        dlls = ["kernelbase.dll", "advapi32.dll", "msvcrt.dll", "user32.dll", "ntdll.dll", "gdi32.dll"]

        def run_logs():
            for _ in range(600):
                line = f"WIPING: {random.choice(paths)}{random.choice(dlls)} ... SUCCESS\n"
                console.insert(tk.END, line)
                console.see(tk.END)
                self.root.update()
                time.sleep(0.001)
            self.trigger_bsod()

        threading.Thread(target=run_logs).start()

    def trigger_bsod(self):
        # И тут музыка тоже будет орать до победного
        for child in self.root.winfo_children(): child.destroy()
        self.root.configure(bg="#0000AA")
        tk.Label(self.root, text=":(", font=("Arial", 150), bg="#0000AA", fg="white").place(x=100, y=100)
        tk.Label(self.root, text=f"FATAL ERROR BY {NICK}\nSTOP_CODE: SYSTEM32_DESTROYED", 
                 font=("Arial", 30, "bold"), bg="#0000AA", fg="white").place(x=100, y=450)

    def check(self, event=None):
        if self.entry.get() == PASS:
            global IS_LIVE
            IS_LIVE = False
            self.stop_audio() # Только при верном пароле музыка стоп!
            self.root.destroy()
        else:
            self.attempts_left -= 1
            if self.attempts_left > 0:
                self.canvas.itemconfig(self.info_label, text=f"ОШИБКА! ШАНСОВ: {self.attempts_left}")
                self.entry.delete(0, tk.END)
                for _ in range(12):
                    self.root.geometry(f"+{random.randint(-40,40)}+{random.randint(-40,40)}")
                    self.root.update()
                self.root.geometry("+0+0")
            else:
                self.fake_dir_s()

if __name__ == "__main__":
    root = tk.Tk()
    app = FinalVirus(root)
    root.bind('<Return>', app.check)
    root.mainloop()