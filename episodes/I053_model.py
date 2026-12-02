"""I053 crowd-and-bridge model, in the style of Strogatz, Abrams, McRobie, Eckhardt & Ott, Nature 438, 43 (2005).

Bridge: one sideways mode, M x'' + B x' + K x = G * sum(sin theta_i).
Walker i: theta_i' = Omega_i + C * A * sin(psi - theta_i + alpha), where x = A sin(psi).
M, K, B, G, C and alpha are of the size used in that paper; walking rates are evenly spaced quantiles
of a normal distribution (SD 0.63 rad/s) so the result does not hang on one random draw. Illustrative, not data.
Run once:  python3 episodes/I053_model.py   (writes episodes/I053_model.npz, which the episode file reads)
"""
import os
import numpy as np

M, K, B, G, C, ALPHA = 1.13e5, 4.73e6, 1.10e4, 30.0, 16.0, np.pi / 2
W0 = np.sqrt(K / M)
SD = 0.63          # spread of walking rates, rad/s (evenly spaced quantiles of a normal distribution)
DT = 0.005


def simulate(N_of_t, T, om, th0, x0=1e-3, every=20, keep=60):
    th = th0.copy()
    x, v = x0, 0.0
    rec = []
    for k in range(int(T / DT)):
        t = k * DT
        N = N_of_t(t)
        o, p = om[:N], th[:N]

        def f(x, v, p):
            A = np.hypot(x, v / W0)
            psi = np.arctan2(x, v / W0)
            return v, (G * np.sin(p).sum() - B * v - K * x) / M, o + C * A * np.sin(psi - p + ALPHA)

        k1 = f(x, v, p)
        k2 = f(x + DT / 2 * k1[0], v + DT / 2 * k1[1], p + DT / 2 * k1[2])
        k3 = f(x + DT / 2 * k2[0], v + DT / 2 * k2[1], p + DT / 2 * k2[2])
        k4 = f(x + DT * k3[0], v + DT * k3[1], p + DT * k3[2])
        x += DT / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        v += DT / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        th[:N] = p + DT / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])
        if k % every == 0:
            R = abs(np.exp(1j * th[:N]).mean()) if N else 0.0
            rec.append([t, N, x, np.hypot(x, v / W0), R, np.arctan2(x, v / W0)] + list(np.mod(th[:keep], 2 * np.pi)))
    return np.array(rec)


def walkers(N, seed=1):
    from scipy.stats import norm
    rng = np.random.default_rng(seed)
    om = W0 + SD * norm.ppf((np.arange(N) + 0.5) / N)
    rng.shuffle(om)
    return om, rng.uniform(0, 2 * np.pi, N)


if __name__ == "__main__":
    out = {}
    sw = []
    for N in range(0, 261, 10):
        if N == 0:
            sw.append([0, 0.0, 0.0])
            continue
        om, th0 = walkers(N)
        r = simulate(lambda t, N=N: N, 700, om, th0, keep=0)
        tail = r[r[:, 0] > 450]
        sw.append([N, tail[:, 3].mean(), tail[:, 4].mean()])
        print(N, round(tail[:, 3].mean() * 1000, 1), "mm", round(tail[:, 4].mean(), 2), flush=True)
    out["sweep"] = np.array(sw)
    for N, name in ((120, "calm"), (220, "wobble")):
        om, th0 = walkers(N, seed=3)
        r = simulate(lambda t, N=N: N, 400, om, th0, every=20, keep=40)     # every 0.1 s
        out[name] = r.astype(np.float32)   # columns: t, N, x, A, R, psi, then 40 walker phases
        print(name, [round(r[(r[:, 0] >= t) & (r[:, 0] < t + 5), 3].max() * 1000, 1) for t in (0, 50, 100, 200, 300, 390)])
    out["params"] = np.array([M, K, B, G, C, ALPHA, SD])
    np.savez_compressed(os.path.join(os.path.dirname(os.path.abspath(__file__)), "I053_model.npz"), **out)
