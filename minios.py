import tkinter as tk
from tkinter import ttk, messagebox
import random
from datetime import datetime

class MiniOS:
    def __init__(self, root):
        self.root = root
        self.root.title("Мини-ОС: Рабочий стол")
        self.root.geometry("500x400")
        self.root.config(bg="#f0f0f0")

        self.processes = []
        self.pid_counter = 1000
        self.cpu_usage = 0
        self.ram_usage = 0

        # Заголовок
        header = tk.Label(
            root, 
            text="🖥️  МИНИ-ОС v1.0", 
            font=("Arial", 16, "bold"),
            bg="#f0f0f0"
        )
        header.pack(pady=10)

        # Информация о системе
        info_frame = tk.Frame(root, bg="white", relief=tk.SUNKEN, bd=1)
        info_frame.pack(pady=5, padx=10, fill=tk.X)
        
        self.system_info = tk.Label(
            info_frame,
            text="Система готова к работе",
            font=("Arial", 10),
            bg="white",
            anchor=tk.W
        )
        self.system_info.pack(padx=10, pady=5, fill=tk.X)

        # Логи действий
        log_label = tk.Label(root, text="📋 Логи действий:", font=("Arial", 10, "bold"), bg="#f0f0f0")
        log_label.pack(anchor=tk.W, padx=10, pady=(10, 2))
        
        self.log_text = tk.Text(root, state='disabled', height=12, font=("Courier", 9))
        self.log_text.pack(pady=5, padx=10, fill=tk.BOTH, expand=True)

        # Кнопки навигации
        btn_frame = tk.Frame(root, bg="#f0f0f0")
        btn_frame.pack(pady=10, fill=tk.X, padx=10)
        
        self.tm_btn = tk.Button(
            btn_frame, 
            text="📂 Диспетчер задач", 
            command=self.open_task_manager,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=5
        )
        self.tm_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = tk.Button(
            btn_frame,
            text="🗑️  Очистить логи",
            command=self.clear_logs,
            bg="#f44336",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=5
        )
        clear_btn.pack(side=tk.LEFT, padx=5)

        self.log("[BOOT] Система инициализирована")

    def log(self, msg):
        timestamp = datetime.now().strftime("%H:%M:%S")
        full_msg = f"[{timestamp}] {msg}"
        self.log_text.config(state='normal')
        self.log_text.insert(tk.END, full_msg + "\n")
        self.log_text.see(tk.END)
        self.log_text.config(state='disabled')

    def clear_logs(self):
        self.log_text.config(state='normal')
        self.log_text.delete(1.0, tk.END)
        self.log_text.config(state='disabled')
        self.log("[INFO] Логи очищены")

    def open_task_manager(self):
        tm_window = tk.Toplevel(self.root)
        tm_window.title("Диспетчер задач")
        tm_window.geometry("450x500")
        tm_window.config(bg="#f0f0f0")
        
        self.log("[SYSTEM] Диспетчер задач открыт")

        # Заголовок
        title = tk.Label(tm_window, text="⚙️  ДИСПЕТЧЕР ЗАДАЧ", font=("Arial", 12, "bold"), bg="#f0f0f0")
        title.pack(pady=10)

        # Информация о системе
        info_frame = tk.Frame(tm_window, bg="white", relief=tk.SUNKEN, bd=1)
        info_frame.pack(pady=5, padx=10, fill=tk.X)
        
        cpu_label = tk.Label(
            info_frame, 
            text="CPU: 0%  |  RAM: 0%  |  Процессов: 0", 
            font=("Arial", 10, "bold"),
            bg="white",
            anchor=tk.W
        )
        cpu_label.pack(padx=10, pady=5, fill=tk.X)

        def update_stats():
            if tm_window.winfo_exists():
                cpu = random.randint(5, 95)
                ram = random.randint(10, 80)
                proc_count = len(self.processes)
                cpu_label.config(
                    text=f"CPU: {cpu}%  |  RAM: {ram}%  |  Процессов: {proc_count}"
                )
                tm_window.after(1000, update_stats)
        update_stats()

        # Список процессов
        columns = ("PID", "Имя процесса", "Статус", "CPU%")
        tree = ttk.Treeview(tm_window, columns=columns, show="headings", height=15)
        
        tree.heading("PID", text="PID")
        tree.heading("Имя процесса", text="Имя процесса")
        tree.heading("Статус", text="Статус")
        tree.heading("CPU%", text="CPU%")
        
        tree.column("PID", width=60, anchor=tk.CENTER)
        tree.column("Имя процесса", width=150, anchor=tk.W)
        tree.column("Статус", width=80, anchor=tk.CENTER)
        tree.column("CPU%", width=60, anchor=tk.CENTER)
        
        tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        def refresh_list():
            for i in tree.get_children():
                tree.delete(i)
            for p in self.processes:
                tree.insert("", "end", values=(
                    p["pid"], 
                    p["name"], 
                    p["status"],
                    f"{random.randint(1, 30)}%"
                ))

        def start_proc():
            p = {
                "pid": self.pid_counter, 
                "name": f"Process_{self.pid_counter}", 
                "status": "Running"
            }
            self.processes.append(p)
            self.pid_counter += 1
            self.log(f"[RUN] Запущен процесс: {p['name']} (PID: {p['pid']})")
            refresh_list()
            messagebox.showinfo("Успешно", f"Процесс {p['name']} запущен")

        def stop_proc():
            selected = tree.selection()
            if selected:
                item = tree.item(selected[0])
                pid = item['values'][0]
                for p in self.processes:
                    if p["pid"] == pid:
                        name = p['name']
                        self.processes.remove(p)
                        self.log(f"[KILL] Остановлен процесс: {name} (PID: {pid})")
                        refresh_list()
                        messagebox.showinfo("Успешно", f"Процесс {name} завершён")
                        break
            else:
                messagebox.showwarning("Внимание", "Выберите процесс для остановки")

        # Кнопки управления
        btn_frame = tk.Frame(tm_window, bg="#f0f0f0")
        btn_frame.pack(pady=10, fill=tk.X, padx=10)
        
        tk.Button(
            btn_frame, 
            text="▶️  Запустить", 
            command=start_proc,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 9, "bold"),
            padx=10
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            btn_frame, 
            text="⏹️  Остановить", 
            command=stop_proc,
            bg="#f44336",
            fg="white",
            font=("Arial", 9, "bold"),
            padx=10
        ).pack(side=tk.LEFT, padx=5)

        refresh_list()

if __name__ == "__main__":
    root = tk.Tk()
    app = MiniOS(root)
    root.mainloop()
