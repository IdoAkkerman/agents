import matplotlib
import matplotlib.pyplot as plt
import numpy as np

##plt.style.use("ggplot")
matplotlib.use("pgf")
matplotlib.rcParams.update({
    "pgf.texsystem": "pdflatex",
    'font.family': 'serif',
    'text.usetex': True,
    'pgf.rcfonts': False,
})



rho = np.arange(0.0, 1.0, 0.01)

#========================
# Plot
#========================
af = 1.0/(1.0 + rho)
gamma =  1.0/(1.0 + rho)
am = af + gamma - 1.0/2.0
fac=af*gamma/am

fig = plt.figure()
plt.plot(rho, af, "-", lw=1.0)
plt.plot(rho, am, "-", lw=1.0)
plt.plot(rho, fac, "-", lw=1.0)
plt.legend(["$\\alpha_f = \\gamma$","$\\alpha_m$", "$\\frac{\\alpha_f\\gamma}{\\alpha_m}$"])
plt.xlabel("$\\rho_{\\infty}$$  ")
#plt.ylabel("$\\alpha_f$, $\\alpha_m$ and $\\gamma$")
#plt.title("$\\lambda_1 = \\lambda_2 = -\\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,1.6))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-rho.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-rho-small.pgf', bbox_inches = "tight")




#========================
# 
#========================

l1 = np.arange(-1.0+0.001, 1.0-0.001, 0.02)
l2 = np.arange(-1.0+0.001, 1.0-0.001, 0.02)

lm1,lm2 = np.meshgrid(l1,l2)

#========================
# 
#========================
def cap(x):
   if (x > 5.0):
      return 5.0
   else:
      return x

af = 1.0/(1.0 - lm1)
gamma = 1.0/(1.0 - lm2)

am = af + gamma - 1.0/2.0
fac=af*gamma/am
print(am)
am = np.vectorize(cap)(af + gamma - 1.0/2.0)
print(am)



#foreach amm in am:
#   print(am)

af1 = 1.0/(1.0 - l1)
gamma1 = 1.0/(1.0 - l2)

#========================
# alpha_f
#========================
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_wireframe(lm1,lm2, af, rstride=5, cstride=5)
ax.set_xlabel("$\\lambda_{1}$")
ax.set_ylabel("$\\lambda_{2}$")
ax.set_zlabel("$\\alpha_f$")

plt.ylim((-1,1))
plt.xlim((-1,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-2p-af.pgf', bbox_inches = "tight")

textwidth=0.45*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-2p-af-small.pgf', bbox_inches = "tight")


fig = plt.figure()
plt.plot(l1, af1, "-", lw=1.0)
#plt.legend(["$\\alpha_f$"])
plt.ylabel("$\\alpha_f$")
plt.xlabel("$\\lambda_1$")
#plt.ylabel("$\\alpha_f$, $\\alpha_m$ and $\\gamma$")
#plt.title("$\\lambda_1 = \\lambda_2 = -\\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,2))
plt.xlim((-1,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-2p-af-2d.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-2p-af-2d-small.pgf', bbox_inches = "tight")


#========================
# gamma
#========================
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_wireframe(lm1,lm2, gamma, rstride=5, cstride=5)
ax.set_xlabel("$\\lambda_{1}$")
ax.set_ylabel("$\\lambda_{2}$")
ax.set_zlabel("$\\gamma$")

plt.ylim((-1,1))
plt.xlim((-1,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-2p-gm.pgf', bbox_inches = "tight")

textwidth=0.45*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-2p-gm-small.pgf', bbox_inches = "tight")

fig = plt.figure()
plt.plot(l2, gamma1, "-", lw=1.0)
#plt.legend(["$\\gamma$"])
plt.ylabel("$\\gamma$")
plt.xlabel("$\\lambda_2$")
#plt.ylabel("$\\alpha_f$, $\\alpha_m$ and $\\gamma$")
#plt.title("$\\lambda_1 = \\lambda_2 = -\\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,2))
plt.xlim((-1,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-2p-gm-2d.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-2p-gm-2d-small.pgf', bbox_inches = "tight")


#========================
# alpha_m
#========================
fig = plt.figure()
ax = fig.add_subplot(projection='3d')
ax.plot_wireframe(lm1,lm2, am, rstride=5, cstride=5)
ax.set_xlabel("$\\lambda_{1}$")
ax.set_ylabel("$\\lambda_{2}$")
ax.set_zlabel("$\\alpha_m$")

ax.set_ylim((-1,0.5))
ax.set_xlim((-1,0.5))
ax.set_zlim((0.5,1.5))
#plt.tight_layout()
#lt.subplots_adjust( left =0.1,bottom=0.1, right=0.1)

ax.set_box_aspect(aspect=None, zoom=0.9)

textwidth=1.0*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-2p-am.pgf')#,,bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-2p-am-small.pgf')#, bbox_inches = "tight")


#========================
# frac
#========================
fig = plt.figure()
ax = fig.add_subplot(projection='3d')
ax.plot_wireframe(lm1,lm2, fac, rstride=5, cstride=5)
ax.set_xlabel("$\\lambda_{1}$")
ax.set_ylabel("$\\lambda_{2}$")
ax.set_zlabel("$\\frac{\\alpha_f\\gamma}{\\alpha_m}$")

ax.set_ylim((-1,1))
ax.set_xlim((-1,1))
ax.set_zlim((0.5,1.5))
#plt.tight_layout()
#lt.subplots_adjust( left =0.1,bottom=0.1, right=0.1)

ax.set_box_aspect(aspect=None, zoom=0.9)

textwidth=1.0*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-2p-fac.pgf')#,,bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-2p-fac-small.pgf')#, bbox_inches = "tight")



