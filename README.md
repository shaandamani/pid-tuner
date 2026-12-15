Simulation of a closed-loop PID controller driving an RC-filter plant, with automatic gain tuning and step-response analysis. Hardware validation on an Arduino Mega is in progress.

Features:
- PID controller with anti-windup
- First order RC low pass filter plant model
- Step-response metrics: overshoot, rise time, settling time, steady-state error
- Automatic gain tuning (random search on a cost function)
- Unit Test Pytests
- Streamlit simulation app https://pid-tuner-elyu8np638t3rmbjnu7aoh.streamlit.app/

## Run it: 
    pip install -r requirements.txt
    python PIDControllerBeginner.py
    python autotunePIDBeginner.py

### Results (simulation, tau = 1 s)
| Gains | Overshoot | Rise time | Settling Time | SSE |
| :--- | :---: | :---: | :---: | :---: |
| Hand-tuned (Kp 0.4, Ki 1.0, Kd 0) | 10.4% | 0.6 s | 2.29 s | 0.0000 V |
| Auto-tuned (Kp 3.907 Ki 23.351 Kd 0.0039) | 0.0% | 0.54 s | 0.73 s| 0.0000V |

### Results (simulation, tau = 1.023 s (experimental value))
| Gains | Overshoot | Rise time | Settling Time | SSE |
| :--- | :---: | :---: | :---: | :---: |
| Hand-tuned (Kp 0.4, Ki 1.0, Kd 0) | 10.4% | 0.61 s | 2.32 s | 0.0000 V |
| Auto-tuned (Kp 3.745 Ki 21.226 Kd 0.0025) | 0.0% | 0.56 s | 0.75 s | 0.0000 V |

#### Hand-Tuned Simulation vs Arduino Mega Hardware step response (tau = 1.023)
![Hand-tuned simulation vs Arduino mega hardware step response (tau = 1.023)](HandTunedGraphPIDComp.png)

| Source | Overshoot | Rise time | Settling Time | SSE |
| :--- | :---: | :---: | :---: | :---: |
| Hardware (Arduino Mega) | 5.6% | 0.69 s | 2.24 s | 0.0001 V |
| Simulation (`tau = 1.023 s`) | 10.4% | 0.61 s | 2.32 s | 0.0000 V |


#### Auto-Tuned Simulation vs Arduino Mega Hardware step response (tau = 1.023)
![Auto-tuned simulation vs Arduino mega hardware step response (tau = 1.023)](AutoTunedGraphPIDComp.png)

| Source | Overshoot | Rise time | Settling Time | SSE |
| :--- | :---: | :---: | :---: | :---: |
| Hardware (Arduino Mega) | 0.1% | 0.43 s | 0.59 s | 0.0001 V |
| Simulation (`tau = 1.023 s`) | 0.0% | 0.56 s | 0.75 s | 0.0000 V |



## Goals and To-Do List:
[x] Simulation and step-response metrics  
[x] Automatic Tuning  
[x] Rise Time  
[x] Unit tests (pytest)  
[x] Streamlit web app  
[x] Arduino PID  
[x] PySerial hardware validation  