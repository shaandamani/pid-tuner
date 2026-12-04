import streamlit as st
import matplotlib.pyplot as plt
from PIDControllerBeginner import run, step_metrics

st.title("PID Tuner: RC filter simulation")

kp = st.sidebar.slider("Kp", 0.0, 10.0, 0.4, 0.05)
ki = st.sidebar.slider("Ki", 0.0, 30.0, 1.0, 0.1)
kd = st.sidebar.slider("Kd", 0.0, 0.5, 0.0, 0.005)
setpoint = st.sidebar.slider("Setpoint (V)", 0.5, 4.5, 2.5, 0.1)

t, y, u = run(kp, ki, kd, setpoint=setpoint)
overshoot, settling, sse = step_metrics(t, y, setpoint)

col1, col2, col3 = st.columns(3)
col1.metric("Overshoot", f"{overshoot:.1f} %")
col2.metric("Settling time", f"{settling:.2f} s")
col3.metric("Steady-state error", f"{sse:.3f} V")

fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True)
ax1.plot(t, y, label="Measured (V)")
ax1.axhline(setpoint, color="r", linestyle="--", label="Setpoint")
ax1.set_ylabel("Voltage (V)")
ax1.legend()
ax1.grid(True)
ax2.plot(t, u, color="g")
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Duty cycle")
ax2.grid(True)
st.pyplot(fig)
plt.close(fig)