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


rho = np.arange(0.0, 1.03, 0.01)

#========================
# Parameters
#=======================
af = 1.0/(1.0 + rho)
gamma = (3.0-rho)/(2*(1.0+rho))
beta = 1.0/((1.0 + rho)*(1.0 + rho))
am = af + gamma - 1.0/2.0
fac1=af*beta/am
fac2=af*gamma/am


fig = plt.figure()
plt.plot(rho, af, "-", lw=1.0)
plt.plot(rho, am, "-", lw=1.0)
plt.plot(rho, beta, "-", lw=1.0)
plt.plot(rho, gamma, "-", lw=1.0)
plt.legend(["$\\alpha_f$","$\\alpha_m$","$\\beta$", "$\\gamma$"])
plt.xlabel("$\\rho_{\\infty}$$  ")
#plt.ylabel("$\\alpha_f$, $\\alpha_m$ and $\\gamma$")
#plt.title("$\\lambda_1 = \\lambda_2 = \\rho_{\\infty}$")
plt.grid(True)
plt.ylim((0,2))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-rho.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-rho-small.pgf', bbox_inches = "tight")

#========================
# Factors
#========================

fig = plt.figure()
plt.plot(rho, fac1, "-", lw=1.0)
plt.plot(rho, fac2, "-", lw=1.0)
plt.legend(["$\\frac{\\alpha_f\\beta}{\\alpha_m}$",
            "$\\frac{\\alpha_f\\gamma}{\\alpha_m}$"])
plt.xlabel("$\\rho_{\\infty}$$  ")
plt.ylabel("")
#plt.title("$\\lambda_1 = -rho_{\\infty}$ \\& $\\lambda_2 = \\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,1))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-rho-fac.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-rho-fac-small.pgf', bbox_inches = "tight")


#========================
#
#========================
l1 = np.arange(-1.0+0.4, 1.0-0.001, 0.02)
l2 = np.arange(-1.0+0.4, 1.0-0.001, 0.02)

lm1,lm2 = np.meshgrid(l1,l2)

#========================
# 
#========================
def cap(x,y):
   if (x > y):
      return y
   else:
      return x


af = 1.0/(1.0 + lm2)
af1 = 1.0/(1.0 + l2)
gamma = (3.0-lm1)/(2*(1.0+lm1))
gamma1 = (3.0-l1)/(2*(1.0+l1))
beta = 1.0/((1.0 + lm1)*(1.0 + lm1))
beta1 = 1.0/((1.0 + l1)*(1.0 + l1))
am = np.vectorize(cap)(af + gamma - 1.0/2.0,5.0)
fac1=np.vectorize(cap)(af*beta/am,5.0)
fac2=np.vectorize(cap)(af*gamma/am,5.0)


#========================
# beta/gamma
#========================
fig = plt.figure()
plt.plot(l1, beta1, "-", lw=1.0)
plt.plot(l1, gamma1, "-", lw=1.0)
plt.legend(["$\\beta$","$\\gamma$"])
#plt.ylabel("$\\alpha_f$")
plt.xlabel("$\\lambda_1$")
#plt.ylabel("$\\alpha_f$, $\\alpha_m$ and $\\gamma$")
#plt.title("$\\lambda_1 = \\lambda_2 = -\\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,2.5))
plt.xlim((-0.75,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-bg-2d.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-bg-2d-small.pgf', bbox_inches = "tight")

#========================
# alpha_f
#========================
fig = plt.figure()
plt.plot(l1, af1, "-", lw=1.0)
plt.legend(["$\\alpha_f$"])
#plt.ylabel("$\\alpha_f$")
plt.xlabel("$\\lambda_2$")
#plt.ylabel("$\\alpha_f$, $\\alpha_m$ and $\\gamma$")
#plt.title("$\\lambda_1 = \\lambda_2 = -\\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,2.5))
plt.xlim((-0.75,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-af-2d.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-af-2d-small.pgf', bbox_inches = "tight")

#========================
# alpha_m
#========================
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_wireframe(lm1,lm2, am, rstride=5, cstride=5)
ax.set_xlabel("$\\lambda_{1}$")
ax.set_ylabel("$\\lambda_{2}$")
#ax.set_zlabel("$\\alpha_m$")

ax.set_ylim((-0.5,1))
ax.set_xlim((-0.5,1))
ax.set_zlim((0,2.5))
ax.view_init(azim=30)
ax.set_box_aspect(aspect=None, zoom=0.9)

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga2-am.pgf', bbox_inches = "tight")

textwidth=0.45*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga2-am-small.pgf', bbox_inches = "tight")

#========================
# fac1
#========================
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_wireframe(lm1,lm2, fac1, rstride=5, cstride=5)
ax.set_xlabel("$\\lambda_{1}$")
ax.set_ylabel("$\\lambda_{2}$")
#ax.set_zlabel("$\\frac{\\alpha_f\\beta}{\\alpha_m}$")

ax.set_ylim((-0.5,1))
ax.set_xlim((-0.5,1))
ax.set_zlim((0,1))
ax.view_init(azim=30)
ax.set_box_aspect(aspect=None, zoom=0.9)

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga2-f1.pgf', bbox_inches = "tight")

textwidth=0.45*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga2-f1-small.pgf', bbox_inches = "tight")

#========================
# fac2
#========================
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_wireframe(lm1,lm2, fac2, rstride=5, cstride=5)
ax.set_xlabel("$\\lambda_{1}$")
ax.set_ylabel("$\\lambda_{2}$")
#ax.set_zlabel("$\\frac{\\alpha_f\\gamma}{\\alpha_m}$")

ax.set_ylim((-0.5,1))
ax.set_xlim((-0.5,1))
ax.set_zlim((0,1.5))
ax.view_init(azim=30)
ax.set_box_aspect(aspect=None, zoom=0.9)

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga2-f2.pgf', bbox_inches = "tight")

textwidth=0.45*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga2-f2-small.pgf', bbox_inches = "tight")

