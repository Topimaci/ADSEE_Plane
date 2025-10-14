import math as m

def EAS(relative_density, velocity):

    EAS = velocity*m.sqrt(relative_density)

    return EAS

def n(density, velocity, Cla, gust_velocity, weight, surface):

    delta_n = density*velocity*Cla*gust_velocity/(2*(weight/surface))
    n = 1+delta_n
    return n

def gust_velocity(statistical, alleviation):

    u = alleviation*statistical

    return u

def alleviation(weight, surface, density, grav, avg_chord, Cla):

    K = (0.88*(2*weight/surface/(density*grav*avg_chord*Cla)))/(5.3+(2*weight/surface/(density*grav*avg_chord*Cla)))

    return K

def Vsn(n, weight, density, Cn, surface):

    Vs = m.sqrt((2*n*weight)/(density*Cn*surface))

    return Vs

def Vb(alleviation, Vs1, weight, surface, gust, velocity_cruise, Cla):

    Vb = Vs1*m.sqrt(1+alleviation*gust*velocity_cruise*Cla/(498*weight/surface))

    return Vb

def Vd(Vc):

    Vd = 1.5*Vc
    
    return Vd