from model import solve
base = dict(D=.06, H=.003, phi_deg=17.7, e=.006, L=.6, rpm=60, mu=1000, R_die=.004, L_die=.04)
r = solve(**base)
assert abs(r["Q"] - (r["Qd"] - r["a"] * r["dP"])) < 1e-12           # screw and die agree
thick = solve(**{**base, "mu": 2000})
assert abs(thick["Q"] - r["Q"]) < 1e-12                             # Newtonian: same output
assert abs(thick["dP"] - 2 * r["dP"]) < 1e-3                        # double pressure
assert abs(solve(**{**base, "rpm": 120})["Q"] - 2 * r["Q"]) < 1e-12  # output follows speed
print("pass", r["Q"]*900*3600, "kg/h", r["dP"]/1e6, "MPa")
