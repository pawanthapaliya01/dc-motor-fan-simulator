
import math
import numpy as np
import streamlit as st
import plotly.graph_objects as go
import streamlit.components.v1 as components

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="DC Motor Fan Simulator",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ DC Motor & Rotating Fan Simulator")
st.caption("Interactive DC motor simulation with real-time fan animation")

# =====================================================
# MOTOR PARAMETERS
# =====================================================

KT = 0.02
KE = 0.02
J = 0.002
B = 0.001
L = 0.02

DT = 0.005
DURATION = 4.0


# =====================================================
# MOTOR SIMULATION - RK4
# =====================================================

@st.cache_data(show_spinner=False)
def simulate(voltage, resistance, motor_on):

    steps = int(DURATION / DT) + 1

    time = np.linspace(0, DURATION, steps)

    current = np.zeros(steps)
    omega = np.zeros(steps)
    angle = np.zeros(steps)

    def derivatives(i, w):

        if motor_on:
            di = (voltage - resistance * i - KE * w) / L
            dw = (KT * i - B * w) / J
        else:
            di = 0
            dw = -B * w / J

        return di, dw

    for n in range(steps - 1):

        i = current[n]
        w = omega[n]

        k1i, k1w = derivatives(i, w)

        k2i, k2w = derivatives(
            i + DT * k1i / 2,
            w + DT * k1w / 2
        )

        k3i, k3w = derivatives(
            i + DT * k2i / 2,
            w + DT * k2w / 2
        )

        k4i, k4w = derivatives(
            i + DT * k3i,
            w + DT * k3w
        )

        current[n + 1] = i + DT * (
            k1i + 2*k2i + 2*k3i + k4i
        ) / 6

        omega[n + 1] = max(
            0,
            w + DT * (
                k1w + 2*k2w + 2*k3w + k4w
            ) / 6
        )

        angle[n + 1] = (
            angle[n] + omega[n + 1] * DT
        )

    speed = omega * 60 / (2 * math.pi)

    return {
        "time": time,
        "current": current,
        "omega": omega,
        "speed": speed,
        "angle": angle,
        "torque": KT * current,
        "back_emf": KE * omega
    }


# =====================================================
# SIDEBAR CONTROLS
# =====================================================

st.sidebar.header("🎛️ Motor Control Panel")

voltage = st.sidebar.slider(
    "Supply Voltage (V)",
    0.0, 24.0, 12.0, 0.5
)

resistance = st.sidebar.slider(
    "Armature Resistance (Ω)",
    1.0, 20.0, 3.0, 0.5
)

motor_on = st.sidebar.toggle(
    "Motor Power",
    value=True
)

st.sidebar.divider()

st.sidebar.subheader("Fixed Parameters")

st.sidebar.write(f"Torque constant: {KT} N·m/A")
st.sidebar.write(f"Back EMF constant: {KE} V·s/rad")
st.sidebar.write(f"Inertia: {J} kg·m²")
st.sidebar.write(f"Friction: {B} N·m·s/rad")
st.sidebar.write(f"Inductance: {L} H")


# =====================================================
# RUN SIMULATION
# =====================================================

data = simulate(
    voltage,
    resistance,
    motor_on
)

final_current = float(data["current"][-1])
final_speed = float(data["speed"][-1])
final_torque = float(data["torque"][-1])
final_emf = float(data["back_emf"][-1])
final_omega = float(data["omega"][-1])


# =====================================================
# LIVE METRICS
# =====================================================

st.subheader("📊 Motor Measurements")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Voltage", f"{voltage:.1f} V")
c2.metric("Current", f"{final_current:.3f} A")
c3.metric("Fan Speed", f"{final_speed:.1f} RPM")
c4.metric("Torque", f"{final_torque:.4f} N·m")


# =====================================================
# FAN ANIMATION USING JAVASCRIPT
# =====================================================

def create_fan(speed, motor_running):

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <style>
        body {{
            margin: 0;
            background: transparent;
            font-family: Arial;
            text-align: center;
        }}

        canvas {{
            width: 100%;
            max-width: 420px;
            height: 390px;
        }}

        .status {{
            color: #64748b;
            font-size: 15px;
        }}
    </style>
    </head>

    <body>

    <canvas id="fan"></canvas>

    <div class="status" id="status"></div>

    <script>

    const canvas = document.getElementById("fan");
    const ctx = canvas.getContext("2d");

    const speed = {speed};
    const motorRunning = {str(motor_running).lower()};

    let angle = 0;
    let lastTime = performance.now();

    function resize() {{

        const dpr = Math.min(
            window.devicePixelRatio || 1,
            2
        );

        const rect = canvas.getBoundingClientRect();

        canvas.width = rect.width * dpr;
        canvas.height = rect.height * dpr;

        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }}

    new ResizeObserver(resize).observe(canvas);
    resize();

    function drawFan() {{

        const width = canvas.clientWidth;
        const height = canvas.clientHeight;

        const cx = width / 2;
        const cy = height / 2;

        ctx.clearRect(0, 0, width, height);

        const radius = Math.min(
            150,
            width * 0.36,
            height * 0.36
        );

        // Motor housing

        ctx.beginPath();

        ctx.arc(
            cx, cy,
            radius + 12,
            0,
            Math.PI * 2
        );

        ctx.fillStyle = "#e2e8f0";
        ctx.fill();

        ctx.lineWidth = 7;
        ctx.strokeStyle = "#64748b";
        ctx.stroke();

        // Fan blades

        ctx.save();

        ctx.translate(cx, cy);
        ctx.rotate(angle);

        for (let i = 0; i < 5; i++) {{

            ctx.rotate(2 * Math.PI / 5);

            ctx.beginPath();

            ctx.moveTo(0, -12);

            ctx.bezierCurveTo(
                25, -40,
                35, -110,
                5, -145
            );

            ctx.bezierCurveTo(
                -15, -120,
                -20, -55,
                -10, -15
            );

            ctx.closePath();

            const gradient = ctx.createLinearGradient(
                0, -15, 0, -145
            );

            gradient.addColorStop(0, "#0284c7");
            gradient.addColorStop(1, "#38bdf8");

            ctx.fillStyle = gradient;
            ctx.fill();

            ctx.strokeStyle = "#0369a1";
            ctx.lineWidth = 2;
            ctx.stroke();
        }}

        ctx.restore();

        // Center hub

        ctx.beginPath();

        ctx.arc(
            cx, cy,
            radius * 0.15,
            0,
            Math.PI * 2
        );

        ctx.fillStyle = "#172554";
        ctx.fill();

        ctx.strokeStyle = "#64748b";
        ctx.lineWidth = 3;
        ctx.stroke();
    }}

    function animate(now) {{

        const dt = Math.min(
            (now - lastTime) / 1000,
            0.05
        );

        lastTime = now;

        if (motorRunning) {{

            angle += (
                speed * 2 * Math.PI / 60
            ) * dt;

        }}

        drawFan();

        document.getElementById("status").textContent =
            (motorRunning ? "MOTOR RUNNING" : "MOTOR OFF")
            + " | " + speed.toFixed(1) + " RPM";

        requestAnimationFrame(animate);
    }}

    requestAnimationFrame(animate);

    </script>
    </body>
    </html>
    """

    return html


# =====================================================
# FAN DISPLAY
# =====================================================

st.divider()

left, right = st.columns([1.2, 1])

with left:

    st.subheader("🌀 Rotating Fan")

    if motor_on:
        st.success("Motor ON")
    else:
        st.error("Motor OFF")

    components.html(
        create_fan(final_speed, motor_on),
        height=440,
        scrolling=False
    )

with right:

    st.subheader("Electrical Measurements")

    st.metric(
        "Back EMF",
        f"{final_emf:.3f} V"
    )

    st.metric(
        "Angular Velocity",
        f"{final_omega:.2f} rad/s"
    )

    st.metric(
        "Resistance",
        f"{resistance:.2f} Ω"
    )

    st.info(
        "The fan and motor share the same shaft. "
        "Therefore, fan RPM equals motor RPM."
    )


# =====================================================
# PERFORMANCE GRAPH
# =====================================================

st.divider()

st.subheader("📈 Motor Performance")

fig = go.Figure()

fig.add_trace(
    go.Scatter(
        x=data["time"],
        y=data["current"],
        name="Current (A)",
        yaxis="y"
    )
)

fig.add_trace(
    go.Scatter(
        x=data["time"],
        y=data["speed"],
        name="Speed (RPM)",
        yaxis="y2"
    )
)

fig.update_layout(
    height=420,
    hovermode="x unified",
    xaxis_title="Time (seconds)",
    yaxis=dict(
        title="Current (A)"
    ),
    yaxis2=dict(
        title="Speed (RPM)",
        overlaying="y",
        side="right"
    )
)

st.plotly_chart(
    fig,
    use_container_width=True,
    config={"displayModeBar": False}
)


# =====================================================
# SIMULATION DATA
# =====================================================

with st.expander("View Detailed Simulation Data"):

    st.dataframe(
        {
            "Time (s)": data["time"],
            "Current (A)": data["current"],
            "Speed (RPM)": data["speed"],
            "Torque (N·m)": data["torque"],
            "Back EMF (V)": data["back_emf"]
        },
        use_container_width=True
    )

st.caption(
    "DC Motor Engineering Simulator | "
    "RK4 Numerical Integration"
)
