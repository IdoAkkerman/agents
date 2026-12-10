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
    'font.size': 9,
})



r1 = np.arange(-0.0, 1.0, 0.02)
r2 = np.arange(-0.0, 1.0, 0.02)

rho1,rho2 = np.meshgrid(r1,r2)

#========================
# 
#========================
af = 1.0/(1.0 + rho1)
gamma = 1.0/(1.0 + rho2)
am = af + gamma - 1.0/2.0
op1=af*gamma/am

#========================
# alpha_f
#========================
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_wireframe(rho1,rho2, af, rstride=5, cstride=5)
ax.set_xlabel("$\\rho_{1}$")
ax.set_ylabel("$\\rho_{2}$")
ax.set_zlabel("$\\alpha_f$")

plt.ylim((0,1))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-alt-2p-af.pgf', bbox_inches = "tight")

textwidth=0.45*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-alt-2p-af-small.pgf', bbox_inches = "tight")

#========================
# gamma
#========================
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_wireframe(rho1,rho2, gamma, rstride=5, cstride=5)
ax.set_xlabel("$\\rho_{1}$")
ax.set_ylabel("$\\rho_{2}$")
ax.set_zlabel("$\\gamma$")

plt.ylim((0,1))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-alt-2p-gm.pgf', bbox_inches = "tight")

textwidth=0.45*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-alt-2p-gm-small.pgf', bbox_inches = "tight")


#========================
# alpha_m
#========================
fig = plt.figure()
ax = fig.add_subplot(projection='3d')
ax.plot_wireframe(rho1,rho2, am, rstride=5, cstride=5)
ax.set_xlabel("$\\rho_{1}$")
ax.set_ylabel("$\\rho_{2}$")
ax.set_zlabel("$\\alpha_m$")

ax.set_ylim((0,1))
ax.set_xlim((0,1))
ax.set_zlim((0.5,1.5))
#plt.tight_layout()
#lt.subplots_adjust( left =0.1,bottom=0.1, right=0.1)

ax.set_box_aspect(aspect=None, zoom=0.9)

textwidth=1.0*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-alt-2p-am.pgf')#,,bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-alt-2p-am-small.pgf')#, bbox_inches = "tight")


#========================
# Compare
#========================
fig = plt.figure()
ax = fig.add_subplot(projection='3d')
ax.plot_wireframe(rho1,rho2, op1, rstride=5, cstride=5)

ax.set_xlabel("$\\rho_{1}$")
ax.set_ylabel("$\\rho_{2}$")
ax.set_zlabel("$\\frac{\\alpha_f\\gamma}{\\alpha_m}$")

ax.set_ylim((-0,1))
ax.set_xlim((-0,1))
#ax.set_zlim((0.5,0.7))
#plt.tight_layout()
#plt.subplots_adjust(bottom=0.1, right=-0.1)
ax.set_box_aspect(aspect=None, zoom=0.9)

textwidth=1.0*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-alt-2p-comp.pgf')#, bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-alt-2p-comp-small.pgf')#, bbox_inches = "tight")

#========================
# Combine
#========================
fig = plt.figure()
ax = fig.add_subplot(projection='3d')
ax.plot_wireframe(rho1,rho2, am, rstride=5, cstride=5, color='C0')
ax.plot_wireframe(rho1,rho2, op1, rstride=5, cstride=5, color='C1')
ax.set_xlabel("$\\rho_{1}$")
ax.set_ylabel("$\\rho_{2}$")
ax.set_zlabel("$\\frac{\\alpha_f\\gamma}{\\alpha_m}$")

ax.set_ylim((-0,1))
ax.set_xlim((-0,1))
ax.set_zlim((0.5,0.7))
#plt.tight_layout()
#plt.subplots_adjust(bottom=0.1, right=-0.1)
ax.set_box_aspect(aspect=None, zoom=0.9)
ax.legend(["$\\alpha_m$","$\\frac{\\alpha_f\\gamma}{\\alpha_m}$"])
textwidth=1.0*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-alt-2p-comb.pgf')#, bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(5.0/5.0)*textwidth)
plt.savefig('ga1-alt-2p-comb-small.pgf')#, bbox_inches = "tight")





