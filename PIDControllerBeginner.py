import numpy as np
import matplotlib.pyplot as plt

tau = 1.023

class FirstOrderPlant:
    def __init__(self, tau, gain=5.0, dt=0.01):
        self.alpha = np.exp(-dt / tau)
        self.gain = gain
        self.y = 0.0
        
    def step(self, u):
        self.y = self.alpha * self.y + (1 - self.alpha) * self.gain * u
        return self.y

class PID:
    def __init__(self, kp, ki, kd, dt=0.01, out_min=0.0, out_max=1.0):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.dt = dt
        self.out_min, self.out_max = out_min, out_max
        self.integral = 0.0
        self.prev_error = 0.0
    
    def update(self, setpoint, measurement):
        error = setpoint - measurement
        derivative = (error - self.prev_error) / self.dt
        self.prev_error = error
        
        new_integral = self.integral + error * self.dt
        output = self.kp * error + self.ki * new_integral + self.kd * derivative
        
        if self.out_min < output < self.out_max:
            self.integral = new_integral
            
        return min(max(output, self.out_min), self.out_max)

def step_metrics(t, y, setpoint, band=0.02):
    overshoot = max(0.0, (np.max(y) - setpoint) / setpoint * 100)
    outside = np.where(np.abs(y - setpoint) > band * setpoint)[0]
    if len(outside) == 0:
        settling = 0.0
    elif outside[-1] + 1 >= len(t):
        settling = float("nan")          # never settled within the run
    else:
        settling = t[outside[-1] + 1]
    steady_state_error = setpoint - np.mean(y[-50:])
    return overshoot, settling, steady_state_error


def run(kp, ki, kd, setpoint=2.5, duration=8.0, dt=0.01, tau=tau):
    plant = FirstOrderPlant(tau=tau, gain=5.0, dt=dt)
    pid = PID(kp, ki, kd, dt=dt)
    t = np.arange(0, duration, dt)
    y = np.zeros_like(t)
    u = np.zeros_like(t)
    measurement = 0.0
    for i in range(len(t)):
        u[i] = pid.update(setpoint, measurement)
        measurement = plant.step(u[i])
        y[i] = measurement
    return t, y, u

def rise_time(t, y, setpoint):
    above_10 = np.where(y >= 0.1 * setpoint)[0]
    above_90 = np.where(y >= 0.9 * setpoint)[0]
    if len(above_10) == 0 or len(above_90) == 0:
        return float("nan")
    return t[above_90[0]] - t[above_10[0]]


if __name__ == "__main__":
    setpoint = 2.5
    kp, ki, kd = 0.4, 1.0, 0.0
    t, y, u = run(kp, ki, kd, setpoint=setpoint, tau=tau)
    os_, ts, sse = step_metrics(t, y, setpoint)
    rt = rise_time(t, y, setpoint)

    print (f"PID Gains: Kp={kp}, Ki={ki}, Kd={kd}")
    print(f"Overshoot: {os_:.1f}%  Rise time: {rt:.2f} s  Settling time: {ts:.2f} s  Steady-state error: {sse:.3f} V")

    plt.plot(t, y, label="Measured (V)")
    plt.axhline(setpoint, color="r", linestyle="--", label="Setpoint")
    plt.xlabel("Time (s)")
    plt.ylabel("Voltage (V)")
    plt.legend()
    plt.grid(True)
    plt.show()