from flask import Flask, render_template, request, jsonify
from datetime import datetime
import random
import json
import os

app = Flask(__name__)

# Глобальное состояние системы
class SystemState:
    def __init__(self):
        self.processes = []
        self.pid_counter = 1000
        self.logs = []
        self.boot_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.add_log("[BOOT] Система инициализирована")

    def add_log(self, msg):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.logs.append({
            "time": timestamp,
            "message": msg
        })
        # Ограничиваем логи последними 50 записями
        if len(self.logs) > 50:
            self.logs = self.logs[-50:]

    def start_process(self, name=None):
        if name is None:
            name = f"Process_{self.pid_counter}"
        p = {
            "pid": self.pid_counter,
            "name": name,
            "status": "Running",
            "cpu": random.randint(1, 30),
            "ram": random.randint(5, 50),
            "start_time": datetime.now().strftime("%H:%M:%S")
        }
        self.processes.append(p)
        self.pid_counter += 1
        self.add_log(f"[RUN] Запущен процесс: {p['name']} (PID: {p['pid']})")
        return p

    def stop_process(self, pid):
        for p in self.processes:
            if p["pid"] == pid:
                self.add_log(f"[KILL] Остановлен процесс: {p['name']} (PID: {pid})")
                self.processes.remove(p)
                return True
        return False

    def get_system_stats(self):
        cpu = random.randint(5, 95)
        ram = random.randint(10, 80)
        return {
            "cpu": cpu,
            "ram": ram,
            "processes_count": len(self.processes),
            "uptime": "Несколько минут"
        }

    def clear_logs(self):
        self.logs = []
        self.add_log("[INFO] Логи очищены")

state = SystemState()

@app.route('/')
def desktop():
    stats = state.get_system_stats()
    return render_template('desktop.html', stats=stats, logs=state.logs)

@app.route('/task-manager')
def task_manager():
    stats = state.get_system_stats()
    return render_template('task_manager.html', 
                         stats=stats, 
                         processes=state.processes,
                         logs=state.logs)

@app.route('/api/processes')
def get_processes():
    return jsonify({
        "processes": state.processes,
        "stats": state.get_system_stats()
    })

@app.route('/api/processes/start', methods=['POST'])
def start_process():
    data = request.json
    process_name = data.get('name', f'Process_{state.pid_counter}')
    p = state.start_process(process_name)
    return jsonify({"success": True, "process": p})

@app.route('/api/processes/stop/<int:pid>', methods=['POST'])
def stop_process(pid):
    success = state.stop_process(pid)
    return jsonify({
        "success": success,
        "processes": state.processes,
        "stats": state.get_system_stats()
    })

@app.route('/api/logs')
def get_logs():
    return jsonify({"logs": state.logs})

@app.route('/api/logs/clear', methods=['POST'])
def clear_logs():
    state.clear_logs()
    return jsonify({"success": True, "logs": state.logs})

@app.route('/api/system')
def get_system():
    return jsonify({
        "boot_time": state.boot_time,
        "stats": state.get_system_stats(),
        "processes_count": len(state.processes)
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
