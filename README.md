# ⚙️ DC Motor & Rotating Fan Simulator

An interactive web-based DC motor simulation application built using **Python and Streamlit**. This application allows users to explore the relationship between supply voltage, armature resistance, motor current, torque, and rotational speed through a live animated fan visualization.

## 🚀 Live Application

Users can interact with the simulator directly through their web browser without installing Python or any additional software.

**Live Demo:** [Open DC Motor & Fan Simulator](https://share.streamlit.io/)

## 📌 Project Overview

The DC Motor & Rotating Fan Simulator is an educational engineering tool designed to demonstrate the electrical and mechanical behavior of a DC motor.

Users can adjust the supply voltage and armature resistance and observe how these changes affect motor performance and fan rotational speed.

The application uses a mathematical DC motor model and the **Fourth-Order Runge-Kutta (RK4) numerical integration method** to calculate motor behavior over time.

## ✨ Key Features

- **Adjustable Supply Voltage:** Change the input voltage from 0 V to 24 V.
- **Adjustable Armature Resistance:** Modify resistance from 1 Ω to 20 Ω.
- **Motor ON/OFF Control:** Start and stop the simulated motor.
- **Animated Fan Visualization:** Observe fan rotation based on calculated motor speed.
- **Real-Time Performance Measurements:** Monitor motor current, torque, rotational speed, and back EMF.
- **Performance Graphs:** Visualize current and speed responses over time.
- **Simulation Data:** Explore detailed numerical simulation results.

## 📊 Motor Parameters

The simulation uses the following motor parameters:

| Parameter | Symbol | Value |
|---|---|---|
| Torque Constant | Kt | 0.02 N·m/A |
| Back EMF Constant | Ke | 0.02 V·s/rad |
| Rotor Inertia | J | 0.002 kg·m² |
| Friction Coefficient | B | 0.001 N·m·s/rad |
| Armature Inductance | L | 0.02 H |

## 🧮 Mathematical Model

The simulation is based on the following DC motor equations.

**Electrical equation:**

V = L(di/dt) + Ri + Keω

**Mechanical equation:**

J(dω/dt) = Kt i - Bω

Where:

- V = Supply voltage
- L = Armature inductance
- i = Armature current
- R = Armature resistance
- Ke = Back EMF constant
- ω = Angular velocity
- J = Rotor inertia
- Kt = Torque constant
- B = Viscous friction coefficient

The equations are solved using the Fourth-Order Runge-Kutta (RK4) method.

## 🛠️ Technologies Used

- **Python** – Mathematical modeling and numerical simulation.
- **Streamlit** – Interactive web application interface.
- **NumPy** – Numerical calculations.
- **Plotly** – Interactive performance graphs.
- **JavaScript Canvas** – Smooth animated fan visualization.

## 💻 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/dc-motor-fan-simulator.git
```

### 2. Navigate to the project folder

```bash
cd dc-motor-fan-simulator
```

### 3. Install dependencies

```bash
pip install streamlit numpy plotly
```

### 4. Run the application

```bash
streamlit run app.py
```

### 5. Open in your browser

```text
http://localhost:8501
```

## 📁 Project Structure

```text
dc-motor-fan-simulator/
│
├── app.py
├── requirements.txt
└── README.md
```

## 🎓 Educational Applications

This simulator can be used by:

- Electrical Engineering students.
- Mechanical Engineering students.
- Engineering educators.
- Students learning electric motor fundamentals.
- Anyone interested in DC motor behavior and simulation.

It provides a practical way to understand how electrical input parameters influence mechanical output.

## ⚠️ Disclaimer

This project is an educational mathematical simulation. It does not directly control physical motors or represent a hardware measurement system. The results depend on the selected motor parameters and simplified mathematical assumptions.

## 🌟 Contributions

Suggestions, improvements, and contributions are welcome!

Feel free to fork this repository, explore the simulation, and suggest improvements.

## 📜 License

This project is open for educational and personal use. You may add an MIT License if you wish to permit reuse, modification, and redistribution under its terms.

## Author

Created by: Pawan Kumar Thapaliya
Project: DC Motor & Rotating Fan Simulator
Copyright notice:

© 2026 Pawan Kumar Thapaliya. All rights reserved.
