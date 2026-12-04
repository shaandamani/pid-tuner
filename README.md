Simulation of a closed-loop PID controller driving an RC-filter plant, with automatic gain tuning and step-response analysis. Hardware validation on an Arduino Mega is in progress.

Features:
- PID controller with anti-windup
- First order RC low pass filter plant model
- Step-response metrics: overshoot, rise time, settling time, steady-state error
- Automatic gain tuning (random search on a cost function)
- Unit Test Pytests
- Streamlit simulation app https://pid-tuner-elyu8np638t3rmbjnu7aoh.streamlit.app/

Run it
    pip install -r requirements.txt
    python PIDControllerBeginner.py
    python autotunePIDBeginner.py

Results (simulation)
| Gains | Overshoot | Settling time |
| Hand-tuned (Kp 0.4, Ki 1.0, Kd 0) | 10.4% | 2.29 s |
| Auto-tuned (Kp 3.907 Ki 23.351 Kd 0.0039) | 0.0% | 0.73 s |

Goals and To-Do List:
[x] Simulation and step-response metrics
[x] Automatic Tuning
[x] Rise Time
[x] Unit tests (pytest)
[x] Streamlit web app
[ ] Arduino PID + PySerial hardware validation