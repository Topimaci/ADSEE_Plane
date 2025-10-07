import math as mt

def CMAC(chord_root, taper_ratio):

    CMGC = 2/3 * chord_root * ((1 + taper_ratio + taper_ratio**2)/(1 + taper_ratio))

    return CMGC

def MACLE(span, taper_ratio, sweep_LE):

    y = span/6*((1+taper_ratio*2)/(1+taper_ratio))
    x = mt.tan(sweep_LE/180*mt.pi)*y

    return y, x