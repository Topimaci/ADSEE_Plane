import math as mt

def sweep_LE (sweep, pos, chord_root, span, taper_ratio):

    sweep = mt.atan(mt.tan(sweep/180 * mt.pi)+pos*2*chord_root/span*(1-taper_ratio))/mt.pi*180

    return sweep