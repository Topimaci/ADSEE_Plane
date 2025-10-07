

# Inputs (units in comments)
MTOW_kg = 18144.0        # Maximum take-off weight [kg]
ZFW_kg  = 7610.0         # Zero fuel weight [kg]
EOW_kg  = 7250.0         # Empty operating weight [kg]
Wdes_kg = 13481.0        # Design weight? (you wrote Wdes) [kg]

b = 31.4                 # wing span [m]
S = 92.9                 # wing area [m^2]
Lambda_c4_deg = 0.0      # quarter-chord sweep [deg]
taper_ratio = 0.18       # lambda (c_tip / c_root)
L_fus = 19.2             # fuselage length [m]
#airfoil = "NACA 64-A410"
#high_lift_type = "Fowler"
flap_inboard_frac = 0.10 # inboard edge at 0.1 * (b/2) from root (fraction of half-span)
flap_outboard_frac = 0.75# outboard edge at 0.75 * (b/2) from root (fraction of half-span)
Cf_over_C = 0.3          # flap chord / wing chord (fraction)
V_approach_kmh = 145.0   # approach speed [km/h]
h_approach_m = 0.0       # approach altitude [m]
M_cruise = 0.68          # cruise Mach number
h_cruise_m = 19000.0     # cruise altitude [m]