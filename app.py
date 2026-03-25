from flask import Flask, jsonify, render_template
import psutil
import datetime

app = Flask(__name__)


def get_metrics():
    cpu = psutil.cpu_percent(interval=0.5)
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    return {
        "online": True,
        "cpu": round(cpu, 1),
        "ram": round(ram.percent, 1),
        "disk": round(disk.percent, 1),
        "ram_used_gb": round(ram.used / 1024**3, 1),
        "ram_total_gb": round(ram.total / 1024**3, 1),
        "disk_used_gb": round(disk.used / 1024**3, 1),
        "disk_total_gb": round(disk.total / 1024**3, 1),
        "last_update": datetime.datetime.now().strftime("%d.%m.%Y %H:%M:%S"),
    }


@app.route("/api/metrics")
def metrics():
    return jsonify(get_metrics())


@app.route("/")
def index():
    return render_template("index.html")


if __name__ == "__main__":
     app.run(debug=True, port=5000)