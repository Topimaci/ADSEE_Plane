import math as mt
import variables.TLAR as TLAR
import functions.MAC as MAC
import functions.sweep as sweep


chord_root = 2*TLAR.S/(TLAR.b*(TLAR.taper_ratio+1))
print("chord root", chord_root)
sweep_LE = sweep.sweep_LE(TLAR.Lambda_c4_deg,0.25, chord_root, TLAR.b, TLAR.taper_ratio)
print(sweep_LE)
MAC_pos_y, MAC_pos_x = MAC.MACLE(TLAR.b, TLAR.taper_ratio, sweep_LE)
CMAC = MAC.CMAC(chord_root,TLAR.taper_ratio)

print("MAC y = ", MAC_pos_y, "MAC x = ", MAC_pos_x, "CMAC = ", CMAC)