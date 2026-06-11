import numpy as np
import matplotlib.pyplot as plt

def calc_V_out(D,V_in):
    return D*V_in

def calc_dI_L(V_out,D,L,F_s):
    return (V_out*(1-D))/(L*F_s)

def calc_V_c(dI_L,C,F_s):
    return dI_L/(8*C*F_s)

def main():
    # Inputs
    V_in = int(input("Enter input voltage: "))
    D = float(input("Enter duty cycle: "))
    L = 47e-6
    C = 100e-6
    F_s = 100000
    R_load = int(input("Enter load reistance: "))
    V_out = calc_V_out(D,V_in)
    dI_L = calc_dI_L(V_out,D,L,F_s)

    print(f"Output voltage: ${round(V_out,3)} V")
    print(f"Inductor ripple current: ${round(dI_L,3)} A")
    print(f"Capacitor ripple voltage: ${round(calc_V_c(dI_L,C,F_s),3)} V")

if __name__ == "__main__":
    main()