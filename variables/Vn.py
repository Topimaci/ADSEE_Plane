import math as m

gust_19000_cr = 0.3048*25
gust_19000_aoa = 0.3048*38
gust_19000_dive = 0.3048*12.5

gust_sl_cr = 0.3048*66
gust_sl_aoa = 0.3048*50
gust_sl_dive = 0.3048*25

CL_sl_max = 1.52/m.sqrt(1-0.68**2)
rho_sl = 1.225
rel_dens = 0.08489
Cla = 0.1077/m.pi*180