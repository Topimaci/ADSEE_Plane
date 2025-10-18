import math

n_ult = 4.296179218740928

k_w = 6.667 * 10 ** -3

b_ref = 1.905
L_halfc = 3.7470422131 * math.pi/180
C_r = 5.015
b = 31.6
S = 92.9
t_r = 0.1 * C_r

b_s = b * math.cos(L_halfc)

K = k_w * (b_s ** 0.75) * (1 + math.sqrt(b_ref/b_s)) * (n_ult ** 0.55) * (((S * b_s)/ t_r) ** 0.3)

ZFW = 7610

W_w = K * (ZFW ** 0.7)

NWW = ZFW - W_w

print(W_w, "\n", NWW)



# iteration
n_ult *= 0.7 
K = k_w * (b_s ** 0.75) * (1 + math.sqrt(b_ref/b_s)) * (n_ult ** 0.55) * (((S * b_s)/ t_r) ** 0.3)

W_wlast = -1
i = 0

while W_w != W_wlast and i < 100000:
    W_wlast = W_w
    W_w = K * ((W_w + NWW) ** 0.7)
    i += 1

print(W_w, W_wlast, i)