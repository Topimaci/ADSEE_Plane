import math as m
import functions.Gust as g
import variables.Vn as Vn
import variables.TLAR as tlar
import main as m

VEAS = g.EAS(Vn.rel_dens,tlar.M_cruise*295.1)
print("EAS", VEAS)

alleviation_in = g.alleviation(tlar.Wdes_kg*9.81,tlar.S, 1.225, 9.81,m.CMAC, Vn.Cla)

u_cruise = g.gust_velocity(Vn.gust_sl_cr, alleviation_in)
u_dive = g.gust_velocity(Vn.gust_sl_dive, alleviation_in)
u_aoa = g.gust_velocity(Vn.gust_sl_aoa, alleviation_in)

Vs = g.Vsn(1,tlar.Wdes_kg*9.81,1.225,1.1*Vn.CL_sl_max, tlar.S)
Vb = g.Vb(alleviation_in, Vs, tlar.Wdes_kg*9.81, tlar.S, u_aoa, VEAS, Vn.Cla)
Vd = g.Vd(VEAS)

nb = g.n(1.225, Vb, Vn.Cla, u_aoa, tlar.Wdes_kg*9.81, tlar.S)
nc = g.n(1.225,VEAS, Vn.Cla, u_cruise, tlar.Wdes_kg*9.81, tlar.S)
nd = g.n(1.225,Vd,Vn.Cla, u_dive, tlar.Wdes_kg*9.81, tlar.S)

n_ult = nc*1.5

print("Vs, Vb, Vd", Vs, Vb, Vd)
print("nb, nc, nd, nult", nb, nc, nd, n_ult)

