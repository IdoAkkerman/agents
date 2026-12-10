import numpy as np
import matplotlib.pyplot as plt

for r in np.linspace(0,1,5):
   print(r)
   X = np.loadtxt("rho"+ str(r) + ".dat")

   plt.plot(X[:,0],X[:,1])
   plt.plot(X[:,0],X[:,2])
   plt.title("Magnitude - rho = " + str(r))
   plt.savefig("mag_rho"+ str(r) +".pdf", format="pdf",bbox_inches="tight")
   plt.xlim(1e-2,1e4)
   plt.xscale('log')
   plt.ylim(-0.01,1.01)
   plt.show()

   plt.plot(X[:,0],X[:,3])
   plt.plot(X[:,0],X[:,4])
   plt.xlim(1e-2,1e4)
   plt.xscale('log')
   plt.ylim(-3.2,3.2)
   plt.title("Argument - rho = " + str(r))
   plt.savefig("arg_rho"+ str(r) +".pdf", format="pdf",bbox_inches="tight")
   plt.show()
