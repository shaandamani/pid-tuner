import numpy as np
import pytest
from PIDControllerBeginner import step_metrics, rise_time, run


def test_overshoot_is_exactly_10_percent():
    t = np.arange(100) * 0.01
    y = np.ones(100)
    y[50] = 1.1                                  
    overshoot, settling, sse = step_metrics(t, y, setpoint=1.0)
    assert overshoot == pytest.approx(10.0)


def test_no_overshoot_when_signal_stays_below_setpoint():
    t = np.arange(100) * 0.01
    y = np.linspace(0, 1.0, 100)                
    overshoot, settling, sse = step_metrics(t, y, setpoint=1.0)
    assert overshoot == 0.0


def test_settling_time_found_correctly():
    t = np.arange(100) * 0.01
    y = np.zeros(100)
    y[50:] = 1.0                              
    overshoot, settling, sse = step_metrics(t, y, setpoint=1.0)
    assert settling == pytest.approx(0.5)


def test_settling_is_nan_if_never_settles():
    t = np.arange(100) * 0.01
    y = np.zeros(100)                             
    overshoot, settling, sse = step_metrics(t, y, setpoint=1.0)
    assert np.isnan(settling)


def test_steady_state_error():
    t = np.arange(100) * 0.01
    y = np.full(100, 0.9)                        
    overshoot, settling, sse = step_metrics(t, y, setpoint=1.0)
    assert sse == pytest.approx(0.1)


def test_rise_time_of_a_straight_ramp():
    t = np.linspace(0, 1, 101)
    y = t.copy()                                
    assert rise_time(t, y, setpoint=1.0) == pytest.approx(0.8, abs=0.02)


def test_rise_time_is_nan_if_target_never_reached():
    t = np.arange(100) * 0.01
    y = np.zeros(100)
    assert np.isnan(rise_time(t, y, setpoint=1.0))


def test_simulation_with_default_gains_reaches_setpoint():
    t, y, u = run(kp=0.4, ki=1.0, kd=0.0, setpoint=2.5)
    assert y[-1] == pytest.approx(2.5, abs=0.05)