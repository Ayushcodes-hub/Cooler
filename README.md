# 💻 Hardware-Level Cooler & Thermal Governor

A high-performance system utility designed to "penetrate" the hardware layer to manage heat and prevent thermal throttling. This project uses two approaches to keep your laptop cool and fast.

## 🚀 Features
* **Deep Hardware Penetration:** Direct Kernel calls via C++ to force power states.
* **Smart Throttling:** Python-based process management to kill "rogue" high-CPU apps.
* **Thermal Stability:** Prevents "Heat Soak" by reacting to system load in real-time.

---

## 🛠️ Components

### 1. The C++ Core (`hardcore_cooler.cpp`)
The "Deep" layer. It talks directly to the Windows Power Kernel to drop voltage and frequency at the hardware level.
* **Language:** C++
* **Library:** `PowrProf.lib`
* **Execution:** Compile to `.exe` and run as Administrator.

### 2. The Python Governor (`thermal_governor.py`)
The "Manager" layer. It monitors CPU load and identifies which specific apps are causing the heat.
* **Language:** Python
* **Library:** `psutil`

---

## 📦 Installation & Usage

### Running the C++ Cooler
```bash
g++ hardcore_cooler.cpp -o cooler.exe -lpowrprof
./cooler.exe
