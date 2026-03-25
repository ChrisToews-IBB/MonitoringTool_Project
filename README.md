# System Monitor

Ein schlankes Echtzeit-Dashboard zur Überwachung der lokalen Systemressourcen. Gebaut mit Python, Flask und purem HTML/CSS/JS — kein Frontend-Framework, keine unnötigen Dependencies.

## Was das Tool macht

Das Dashboard zeigt live die wichtigsten Metriken deines PCs:

- **PC-Status** — Online (🟢) oder Offline (🔴) mit animiertem Indikator
- **CPU-Auslastung** — aktueller Prozentsatz aller Kerne
- **RAM-Auslastung** — Prozentsatz sowie genutzter/verfügbarer Speicher in GB
- **Festplattenauslastung** — Prozentsatz sowie genutzter/verfügbarer Speicher in GB
- **Letztes Update** — Zeitstempel der letzten Aktualisierung

Die Werte aktualisieren sich automatisch alle **5 Sekunden** ohne Seiten-Reload. Die Farben der Balken und Werte wechseln von grün → gelb → rot je nach Auslastung.

## Projektstruktur

```
system-monitor/
├── app.py               # Flask-Backend, API-Endpunkt, psutil-Abfragen
├── requirements.txt     # Python-Dependencies
└── templates/
    └── index.html       # Frontend (HTML + CSS + JavaScript)
```

## Voraussetzungen

- Python 3.8 oder neuer
- pip

## Installation & Start

```bash
# 1. Dependencies installieren
pip install -r requirements.txt

# 2. Server starten
python app.py
```

Dann im Browser öffnen: [http://localhost:5000](http://localhost:5000)

> **Hinweis:** Falls `python` nicht erkannt wird, verwende `python3 app.py`.

### Optionales: Virtuelles Environment (empfohlen)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
python app.py
```

## API

Das Backend stellt einen einzigen JSON-Endpunkt bereit:

**`GET /api/metrics`**

```json
{
  "online": true,
  "cpu": 34.2,
  "ram": 61.5,
  "ram_used_gb": 9.8,
  "ram_total_gb": 16.0,
  "disk": 47.3,
  "disk_used_gb": 220.4,
  "disk_total_gb": 465.8,
  "last_update": "25.03.2026 14:32:10"
}
```

Dieser Endpunkt kann auch von anderen Tools oder einem externen Monitoring-System abgefragt werden.

## Tech Stack

| Komponente | Technologie |
|---|---|
| Backend | Python + Flask |
| Systemdaten | psutil |
| Frontend | HTML / CSS / Vanilla JS |
| Auto-Refresh | `setInterval` (alle 5s) |

## Schwellenwerte

| Metrik | Warnung (gelb) | Kritisch (rot) |
|---|---|---|
| CPU | ≥ 70 % | ≥ 90 % |
| RAM | ≥ 75 % | ≥ 92 % |
| Disk | ≥ 75 % | ≥ 90 % |

## Erweiterungsideen

- Mehrere PCs überwachen (Agents auf anderen Rechnern)
- Historische Verlaufsgraphen
- E-Mail- oder Telegram-Alerts bei kritischen Werten
- Authentifizierung für den Zugriff von außen