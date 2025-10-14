import matplotlib.pyplot as plt
import variables.airfoil_data as ad

plt.figure()
plt.plot(ad.x,ad.y, '-k')
plt.scatter(ad.x,ad.y, marker=".")
plt.axis("equal")
plt.title('NACA 64A-410 Airfoil')
plt.xlabel('x/c')
plt.ylabel('y/c')
plt.grid(True)

plt.savefig('naca_64A-410_airfoil.png', dpi=300, bbox_inches='tight')

plt.show()