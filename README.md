# EVSimLab — Electric Vehicle Engineering & Simulation

EVSimLab is an educational Python project that explores simplified electric-vehicle engineering models: vehicle dynamics, powertrain calculations, battery SOC estimation, threshold-based protection, regenerative braking and integrated performance visualization.

> **Scope:** This repository contains learning simulations using assumed parameters. It is not a validated vehicle model, battery safety system, BMS firmware or automotive controller.

## Modules

| Folder | Topics |
|---|---|
| `Day_01` | Battery energy/range estimate, rolling resistance, aerodynamic drag, motor torque/power curves |
| `Day_02` | Motor-to-wheel torque, single-speed reduction, theoretical speed and ideal acceleration |
| `Day_03` | Coulomb-counting SOC example, energy estimate, voltage/current/temperature threshold checks |
| `Day_04` | Illustrative accelerator-to-torque command, regenerative power and SOC recovery |
| `Day_05` | Integrated constant-speed energy scenario and Matplotlib summary dashboard |

## Requirements

- Python 3.10+
- NumPy
- Matplotlib
- Pandas (included for future data-analysis extensions)

## Setup

```bash
git clone https://github.com/Sai-kiranj/EVSimLab.git
cd EVSimLab
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the integrated simulation and dashboard:

```bash
python Day_05/ev_system.py
python Day_05/ev_dashboard.py
```

Run any other module from the repository root, for example:

```bash
python Day_02/gear_ratio_analysis.py
python Day_03/integrated_bms.py
python Day_04/regen_soc_simulation.py
```

## Core equations

- Battery nominal energy: `E(Wh) = V × capacity(Ah)`
- Rolling resistance: `Frr = m × g × Crr`
- Aerodynamic drag: `Fd = 0.5 × rho × Cd × A × v²`
- Mechanical power: `P = T × omega`
- Coulomb-counting SOC change: `ΔSOC(%) = I × Δt / capacity(Ah) × 100` (with discharge current taken positive)
- Regenerative electrical power (simplified): `Preg = min(Tregen × omega × efficiency, power_limit)`

## Modelling assumptions and limitations

- Parameters are illustrative, not tied to a specific production vehicle or battery chemistry.
- The range estimate uses a fixed assumed Wh/km consumption.
- The vehicle dynamics modules use simplified longitudinal forces and omit grade, wind, tyre-load variation and transient effects.
- The gear-ratio analysis reports a kinematic speed at a chosen motor RPM; ideal acceleration ignores road load, tyre traction, torque-speed maps and power limits.
- SOC is estimated using nominal pack voltage and capacity. Real BMS estimation requires calibrated current/voltage/temperature sensing, cell-level measurements, sensor diagnostics and chemistry-specific models.
- The motor controller is an input-to-command illustration, not field-oriented control or an inverter implementation.
- Regenerative braking uses a separate idealized event and does not model vehicle deceleration, tyre slip, battery charge acceptance versus SOC/temperature, or friction-brake blending.
- The integrated scenario assumes constant speed for a fixed duration and then adds a separate regenerative event. It is not a drive-cycle simulation.

## Future work

- Time-step longitudinal drive-cycle model with acceleration and road grade
- Battery equivalent-circuit model and temperature-dependent parameters
- Cell-level voltage monitoring and balancing simulation
- SOC/SOH estimation and sensor-noise analysis
- Motor efficiency maps, inverter losses and torque-speed envelope
- Regenerative/friction brake blending and battery charge-acceptance limits
- CSV logging, automated tests and interactive dashboard
- Hardware-in-the-loop experiments using STM32/ESP32 (with suitable safety design)

## Author

**Sai Kiran J**  
Electronics and Communication Engineering  
Interests: Embedded Systems, Electric Vehicles, Battery Management Systems and Automotive Electronics.


## Simulation visual

The dashboard below summarizes the illustrative Day 5 integrated simulation output.

![EVSimLab integrated EV dashboard](images/ev-dashboard.svg)

