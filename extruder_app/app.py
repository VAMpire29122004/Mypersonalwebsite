import numpy as np, pandas as pd, streamlit as st
from model import solve

st.title("Single-screw extruder: metering zone")
s = st.sidebar
D = s.number_input("Screw diameter (mm)", 20.0, 200.0, 60.0) / 1000
H = s.number_input("Channel depth (mm)", 0.5, 15.0, 3.0) / 1000
phi = s.slider("Helix angle (degrees)", 10.0, 30.0, 17.7)
e = s.number_input("Flight width (mm)", 1.0, 25.0, 6.0) / 1000
L = s.number_input("Metering length (mm)", 50.0, 3000.0, 600.0) / 1000
rpm = s.slider("Screw speed (rpm)", 5, 200, 60)
mu = s.number_input("Melt viscosity (Pa·s)", 50.0, 20000.0, 1000.0)
rho = s.number_input("Melt density (kg/m³)", 600.0, 1600.0, 900.0)
R = s.number_input("Die radius (mm)", 0.5, 30.0, 4.0) / 1000
Ld = s.number_input("Die length (mm)", 5.0, 300.0, 40.0) / 1000

try:
    r = solve(D, H, phi, e, L, rpm, mu, R, Ld)
except ValueError as err:
    st.error(str(err)); st.stop()

c = st.columns(3)
c[0].metric("Output (kg/h)", f"{r['Q']*rho*3600:.1f}")
c[1].metric("Die pressure (MPa)", f"{r['dP']/1e6:.1f}")
c[2].metric("Channel shear rate (1/s)", f"{r['shear']:.0f}")

P = np.linspace(0, r["Qd"] / r["a"], 100)
st.line_chart(pd.DataFrame({"Pressure (MPa)": P / 1e6,
    "Screw (kg/h)": (r["Qd"] - r["a"] * P) * rho * 3600,
    "Die (kg/h)": r["k"] * P * rho * 3600}), x="Pressure (MPa)", y_label="Output (kg/h)")
st.caption("The operating point is where the lines cross. Assumes an isothermal Newtonian melt, "
           "constant channel depth and no leakage. Not validated against a real extruder, "
           "and not a twin-screw model.")
