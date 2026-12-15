import numpy as np
from PIDControllerBeginner import run, step_metrics, rise_time

SETPOINT = 2.5


def cost(gains):
    kp, ki, kd = gains
    if kp < 0 or ki < 0 or kd < 0:
        return 1e9                                  
    t, y, u = run(kp, ki, kd, setpoint=SETPOINT)
    error = np.abs(SETPOINT - y)
    itae = np.sum(t * error) * 0.01                 
    overshoot, settling, sse = step_metrics(t, y, SETPOINT)
    return itae + 0.5 * overshoot                  

def autotune(n_rounds=6, n_candidates=60, seed=0):
    rng = np.random.default_rng(seed)
    best = np.array([0.4, 1.0, 0.0])                
    best_cost = cost(best)
    spread = np.array([1.0, 2.0, 0.1])              

    for r in range(n_rounds):
        for _ in range(n_candidates):
            candidate = best + rng.normal(0, 1, 3) * spread
            c = cost(candidate)
            if c < best_cost:
                best, best_cost = candidate, c
        spread = spread * 0.5                         
        print(f"Round {r+1}: cost={best_cost:.3f}  Kp={best[0]:.3f} Ki={best[1]:.3f} Kd={best[2]:.4f}")
    return best


if __name__ == "__main__":
    baseline = (0.4, 1.0, 0.0)
    print(f"Start cost: {cost(baseline):.3f}")
    kp, ki, kd = autotune()

    print()
    for label, gains in [("Hand-tuned", baseline), ("Auto-tuned", (kp, ki, kd))]:
        t, y, u = run(*gains, setpoint=SETPOINT)
        os_, ts, sse = step_metrics(t, y, SETPOINT)
        rt = rise_time(t, y, SETPOINT)
        print(f"{label}: Kp={gains[0]:.3f} Ki={gains[1]:.3f} Kd={gains[2]:.4f} | "
              f"Overshoot {os_:.1f}%  Rise {rt:.2f} s  Settling {ts:.2f} s  SSE {sse:.4f} V")