"""Metering zone of a single-screw extruder: isothermal Newtonian melt,
unwound flat channel, no flight leakage. SI units."""
from math import pi, sin, cos, tan, radians

def channel(D, H, phi_deg, e, L):
    phi = radians(phi_deg)
    W = pi * D * tan(phi) * cos(phi) - e      # single-start channel width
    Lz = L / sin(phi)                         # unwound channel length
    if W <= 0 or H / W >= 0.6:
        raise ValueError("Needs a positive channel width and H/W below 0.6.")
    return phi, W, Lz

def solve(D, H, phi_deg, e, L, rpm, mu, R_die, L_die):
    phi, W, Lz = channel(D, H, phi_deg, e, L)
    Vz = pi * D * (rpm / 60) * cos(phi)       # barrel velocity along channel
    Fd, Fp = 1 - 0.571 * H / W, 1 - 0.627 * H / W   # side-wall shape factors
    Qd = Vz * W * H * Fd / 2                  # drag flow
    a = W * H**3 * Fp / (12 * mu * Lz)        # pressure flow per Pa
    k = pi * R_die**4 / (8 * mu * L_die)      # round die: Q = k * dP
    dP = Qd / (a + k)
    return {"Q": k * dP, "dP": dP, "Qd": Qd, "a": a, "k": k, "shear": Vz / H}
