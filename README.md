# 🌐 GELLO UR5 Real-Time Simulation

> **Professional 3D Simulation for GELLO Leader Arms.**
> Visualize your motions on a virtual UR5 robot in real-time before controlling the real hardware.

---

## 📽️ Features

- **Real-Time 3D Visualization**: High-fidelity UR5 model follows your movements at 60fps.
- **Meshcat Integration**: Accessed entirely through your web browser ([http://127.0.0.1:7000](http://127.0.0.1:7000)).
- **Zero-Lag Architecture**: Control math is isolated from graphics for maximum safety.
- **ALOHA-Style Workflow**: CLI-first control with persistent calibration.

---

## 🚀 Getting Started

### 1. Installation
Run the one-click installer to set up the 3D engine:
```bash
./install_deps.sh
```

### 2. Start Simulation (One-Click)
Open this folder in **VS Code** and select:
🌐 `Start Robot + 3D Simulation` from the Run & Debug drop-down.

### 3. Start Simulation (CLI)
```bash
python3 run_robot.py --sim
```
*Note: Use `--dry-run` to test the simulation without powering the real motors.*

---

## 🛠️ Configuration & Calibration

### ⚙️ Homing & Persistence
This repo includes **Full Persistence**. You only need to calibrate once:
```bash
python3 run_robot.py --calibrate
```
Offsets are saved in `config/calibration.yaml`. For "Start Anywhere" mode (ALOHA-style), use:
```bash
python3 run_robot.py --calibrate --write-to-hw
```

---

## 📂 Project Resources

- **[visualizer.py](file:///c:/Users/alame/.gemini/antigravity/scratch/gello-simulation/visualizer.py)**: The 3D Meshcat engine.
- **[gravity_compensation.py](file:///c:/Users/alame/.gemini/antigravity/scratch/gello-simulation/gravity_compensation.py)**: Core logic with telemetry streaming.
- **[requirements.txt](file:///c:/Users/alame/.gemini/antigravity/scratch/gello-simulation/requirements.txt)**: Full list of simulation and control dependencies.
- **[LICENSE](file:///c:/Users/alame/.gemini/antigravity/scratch/gello-simulation/LICENSE)**: MIT License.

---

## 🤝 Next Steps: Real UR Control
This repository is designed to be the "Front End" for controlling a real UR5.
1. Match your motions in the simulation.
2. Check your `joint_signs` match reality.
3. Once satisfied, pipe these `joint_states` to your UR driver.

---
MIT License. Based on the GELLO and Pinocchio frameworks.
