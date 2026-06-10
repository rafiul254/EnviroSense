<div align="center">

# ⚡ EnviroSense

### IoT Environment Monitoring & Automation System

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=flat&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![Chart.js](https://img.shields.io/badge/Chart.js-4.4-FF6384?style=flat&logo=chart.js&logoColor=white)](https://chartjs.org)
[![ESP32](https://img.shields.io/badge/ESP32-Actuator-E7352C?style=flat&logo=espressif&logoColor=white)](https://espressif.com)
[![PlatformIO](https://img.shields.io/badge/PlatformIO-Arduino-F5822A?style=flat&logo=platformio&logoColor=white)](https://platformio.org)
[![Internship](https://img.shields.io/badge/Decodelabs-IoT%20Internship-2ea44f?style=flat)](https://www.decodelabs.tech)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=flat)](LICENSE)

<br/>

> A full-stack IoT environment monitoring system built for the **Decodelabs IoT Internship Program**.  
> Combines a Python simulation engine, real-time web dashboard, rule-based automation logic,  
> and a physical **ESP32 hardware actuator** — all working together as one unified system.

</div>

---

## 📌 Overview

**EnviroSense** replicates the behaviour of a real-world IoT environment monitoring node.
The system generates scientifically realistic sensor data using sine-wave day/night patterns
and the official **NOAA Rothfusz Heat Index** equation, processes it through a custom
**rule-based automation engine**, streams it to a **live web dashboard**, and physically
triggers an **ESP32 actuator** (LEDs + buzzer) when alert thresholds are crossed.

---

## 📸 Dashboard Preview

| Live Sensor Charts | Automation Event Log |
|:-:|:-:|
| ![Charts](assets/dashboard_charts.png) | ![Events](assets/dashboard_events.png) |

---

## ✅ Task Coverage

| # | Task Title | Status | Key Files |
|---|-----------|--------|-----------|
| **Task 2** | Sensor Data Simulation | ✅ Complete | `sensor_simulator.py`, `data_logger.py` |
| **Task 3** | IoT Data Monitoring Dashboard | ✅ Complete | `app.py`, `templates/dashboard.html` |
| **Task 4** | IoT Automation Logic | ✅ Complete | `automation_engine.py`, `serial_commander.py` |

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────┐
│         Sensor Simulator  [Task 2]          │
│   Temperature · Humidity · Motion · HI      │
│   Sine-wave + Gaussian noise generation     │
└──────────┬──────────────────────────────────┘
           │
    ┌──────┴──────┐
    ▼             ▼
┌───────────┐  ┌──────────────────┐
│Automation │  │  Data Storage    │
│  Engine   │  │  CSV · JSON      │
│ [Task 4]  │  │  [Task 2]        │
│ 6 rules   │  │  /data/          │
└─────┬─────┘  └────────┬─────────┘
      │                 │
      └────────┬─────────┘
               ▼
    ┌──────────────────────┐
    │   Flask API Server   │
    │      [Task 3]        │
    │  /api/current        │
    │  /api/history        │
    │  /api/events         │
    └──────────┬───────────┘
               │
       ┌───────┴────────┐
       ▼                ▼
┌─────────────┐  ┌────────────────────┐
│  Live Web   │  │   ESP32 Actuator   │
│  Dashboard  │  │   Hardware Unit    │
│  Chart.js   │  │  LED · Buzzer      │
│  Real-time  │  │  Physical alerts   │
└─────────────┘  └────────────────────┘
```

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🌡️ **Realistic simulation** | Sine-wave day/night cycle + Gaussian noise — not random numbers |
| 🔥 **NOAA Heat Index** | Official Rothfusz (1990) regression equation for thermal comfort |
| ⚙️ **Rule engine** | 6 configurable threshold rules with per-rule cooldown timers |
| 📊 **Live dashboard** | Auto-refreshing Chart.js charts — updates every 2 seconds |
| 💾 **Dual logging** | CSV for offline analysis, JSON for REST API consumption |
| 🖥️ **Terminal UI** | Colored live sensor feed using the `rich` library |
| 🔌 **ESP32 actuator** | Physical LED + buzzer responds to automation alerts via Serial |
| 🔄 **Graceful fallback** | Runs in simulation-only mode if ESP32 is not connected |
| 🇧🇩 **BD-calibrated** | Defaults: 27.5°C base temperature, 68% relative humidity |

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Language | Python 3.10+ | Core simulation + backend |
| Web Framework | Flask 3.0 | REST API + HTML template serving |
| Frontend Charts | Chart.js 4.4 | Real-time line charts in browser |
| Terminal UI | Rich 13.7 | Colored live sensor feed in terminal |
| Serial Comm | PySerial 3.5 | Python → ESP32 USB communication |
| Firmware | Arduino C++ (PlatformIO) | ESP32 actuator firmware |
| Data Storage | CSV + JSON | Python stdlib — no database needed |

---

## 📁 Project Structure

```
EnviroSense/
│
├── firmware/                   # ESP32 Hardware Actuator (PlatformIO)
│   ├── src/
│   │   └── main.cpp            # Arduino firmware — LED + buzzer control
│   └── platformio.ini          # Board config (esp32dev, 9600 baud)
│
├── sensor_simulator.py         # Task 2 — sensor data generation
├── data_logger.py              # Task 2 — CSV + JSON logging
├── automation_engine.py        # Task 4 — threshold rule processor
├── serial_commander.py         # Task 4 — Python → ESP32 serial bridge
├── main_terminal.py            # Task 2 — standalone live terminal demo
├── app.py                      # Task 3 — Flask backend + API routes
│
├── templates/
│   └── dashboard.html          # Task 3 — live web dashboard (Chart.js)
│
├── assets/
│   ├── dashboard_charts.png    # Dashboard screenshot — charts view
│   └── dashboard_events.png    # Dashboard screenshot — events view
│
├── data/                       # auto-created on first run
│   ├── sensor_data.csv
│   └── sensor_data.json
│
├── requirements.txt
└── README.md
├── License
├── .gitignore

```

---

## 🔌 Hardware Setup

### Components

| Component | Quantity | Purpose |
|-----------|---------|---------|
| ESP32 DevKit V1 | 1 | Main actuator controller |
| Green LED | 1 | INFO alert indicator |
| Yellow LED | 1 | WARNING alert indicator |
| Red LED | 1 | CRITICAL / EMERGENCY indicator |
| Active Buzzer | 1 | Audio alert |
| 220Ω Resistor | 3 | Current limiting for LEDs |
| Breadboard | 1 | Component mounting |
| Jumper Wires | — | Connections |

### Wiring

```
ESP32 GPIO25 ──[220Ω]── Green  LED (+) ── GND
ESP32 GPIO26 ──[220Ω]── Yellow LED (+) ── GND
ESP32 GPIO27 ──[220Ω]── Red    LED (+) ── GND
ESP32 GPIO32 ─────────── Buzzer (+)  ──── GND
ESP32 GND    ─────────── Common Ground
```

### Alert Behaviour

| Alert Level | Green LED | Yellow LED | Red LED | Buzzer |
|-------------|-----------|------------|---------|--------|
| INFO | 🟢 ON | ⚫ OFF | ⚫ OFF | 1 beep |
| WARNING | ⚫ OFF | 🟡 Blink ×3 | ⚫ OFF | 2 beeps |
| CRITICAL | ⚫ OFF | ⚫ OFF | 🔴 Blink ×5 | 3 beeps |
| EMERGENCY | ⚫ OFF | ⚫ OFF | 🔴 Rapid flash | Alarm |
| Clear (5s) | ⚫ OFF | ⚫ OFF | ⚫ OFF | Silent |

---

## ⚙️ Installation

**1. Clone the repository**
```bash
git clone https://github.com/rafiul254/envirosense-pro.git
cd envirosense-pro
```

**2. Install Python dependencies**
```bash
pip install -r requirements.txt
```

**3. Flash ESP32 firmware** *(optional — system runs without hardware)*
```bash
# Open firmware/ folder in VSCode with PlatformIO
# Connect ESP32 via USB → click Upload (→)
```

---

## ▶️ Running the Project

### Option A — Terminal Demo (Task 2 only)
```bash
python main_terminal.py
```

### Option B — Full System with Dashboard (Tasks 2 + 3 + 4)
```bash
python app.py
```
Open browser: **http://localhost:5000**

> If ESP32 is connected via USB before running, the dashboard will show **"⬤ ESP32 Connected"**  
> and physical LEDs + buzzer will respond to automation alerts automatically.  
> If not connected, the system runs in **simulation-only mode** — all software features still work.

---

## 📊 Automation Rules (Task 4)

| Rule | Condition | Action | Level | Cooldown |
|------|-----------|--------|-------|---------|
| `HIGH_TEMP` | Temp > 33°C | Activate cooling fan | ⚠️ WARNING | 30s |
| `CRITICAL_TEMP` | Temp > 38°C | Emergency — all fans + SMS | 🚨 EMERGENCY | 10s |
| `HIGH_HUMIDITY` | Humidity > 80% | Activate dehumidifier | ⚠️ WARNING | 45s |
| `OPPRESSIVE_HEAT_INDEX` | Heat Index > 40°C | Turn ON AC | 🔴 CRITICAL | 20s |
| `MOTION_IN_HOT_ZONE` | Motion + Temp > 32°C | Increase airflow | ℹ️ INFO | 60s |
| `COMFORT_ZONE` | 20–27°C + 40–60% RH | All systems idle | ℹ️ INFO | 120s |

---

## 🔗 API Endpoints (Task 3)

| Endpoint | Method | Response |
|----------|--------|----------|
| `/` | GET | Live web dashboard |
| `/api/current` | GET | Latest sensor reading (JSON) |
| `/api/history` | GET | Last 50 readings (JSON array) |
| `/api/stats` | GET | Avg / Max / Min over 100 readings |
| `/api/events` | GET | Recent automation events (last 30) |
| `/api/hardware` | GET | ESP32 connection status |

---

## 🧮 Heat Index Formula

NOAA **Rothfusz (1990)** regression — used for all heat index calculations:

```
HI = −8.785 + 1.611·T + 2.339·RH − 0.146·T·RH
     − 0.012·T² − 0.016·RH² + 0.002·T²·RH
     + 7.255×10⁻⁴·T·RH² − 3.582×10⁻⁶·T²·RH²
```

Valid for T ≥ 26.7°C and RH ≥ 40%  
*Source: Steadman, R.G. (1979). Journal of Applied Meteorology and Climatology, Vol. 18.*

---

## 👨‍💻 Author

**Rafiul Islam**  
2nd Year — IoT & Robotics Engineering  
University of Frontier Technology, Bangladesh (UFTB)  

[![GitHub](https://img.shields.io/badge/GitHub-rafiul254-181717?style=flat&logo=github)](https://github.com/rafiul254)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat&logo=linkedin)](https://www.linkedin.com/in/rafiul-islam-25sep92004)

---

## 📄 License

This project is licensed under the MIT License.

---

<div align="center">

*Built By Rafiul Islam - for the **Decodelabs IoT Internship Program***  
*"The best way to master IoT is through hands-on practice, not just theory."*

</div>
