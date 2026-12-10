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
# Option 1
#========================
af = 1.0/(1.0 - rho)
gamma = af
am = af + gamma - 1.0/2.0
op1=af*gamma/am

fig = plt.figure()
plt.plot(rho, af, "-", lw=1.0)
plt.plot(rho, am, "-", lw=1.0)
plt.legend(["$\\alpha_f = \\gamma$","$\\alpha_m$"])
plt.xlabel("$\\rho_{\\infty}$$  ")
#plt.ylabel("$\\alpha_f$, $\\alpha_m$ and $\\gamma$")
#plt.title("$\\lambda_1 = \\lambda_2 = \\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,5))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-op1.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-op1-small.pgf', bbox_inches = "tight")

#========================
# Option 2
#========================
af = 1.0/(1.0 + rho)
gamma =  1.0/(1.0 - rho)
am = af + gamma - 1.0/2.0
op2=af*gamma/am

fig = plt.figure()
plt.plot(rho, af, "-", lw=1.0)
plt.plot(rho, gamma, "-", lw=1.0)
plt.plot(rho, am, "-", lw=1.0)
plt.legend(["$\\alpha_f$", "$\\gamma$","$\\alpha_m$"])
plt.xlabel("$\\rho_{\\infty}$$  ")
#plt.ylabel("$\\alpha_f$, $\\alpha_m$ and $\\gamma$")
#plt.title("$\\lambda_1 = -\\rho_{\\infty}$, $\\lambda_2 = \\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,5))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-op2.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-op2-small.pgf', bbox_inches = "tight")

#========================
# Option 3
#========================
af = 1.0/(1.0 - rho)
gamma =  1.0/(1.0 + rho)
am = af + gamma - 1.0/2.0
op3=af*gamma/am

fig = plt.figure()
plt.plot(rho, af, "-", lw=1.0)
plt.plot(rho, gamma, "-", lw=1.0)
plt.plot(rho, am, "-", lw=1.0)
plt.legend(["$\\alpha_f$","$\\gamma$","$\\alpha_m$"])
plt.xlabel("$\\rho_{\\infty}$$  ")
#plt.ylabel("$\\alpha_f$, $\\alpha_m$ and $\\gamma$")
#plt.title("$\\lambda_1 = \\rho_{\\infty}$, $\\lambda_2 = -\\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,5))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-op3.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-op3-small.pgf', bbox_inches = "tight")

#========================
# Option 4
#========================
af = 1.0/(1.0 + rho)
gamma =  1.0/(1.0 + rho)
am = af + gamma - 1.0/2.0
op4=af*gamma/am

fig = plt.figure()
plt.plot(rho, af, "-", lw=1.0)
#plt.plot(rho, gamma, "-", lw=1.0)
plt.plot(rho, am, "-", lw=1.0)
plt.legend(["$\\alpha_f = \\gamma$","$\\alpha_m$"])
plt.xlabel("$\\rho_{\\infty}$$  ")
#plt.ylabel("$\\alpha_f$, $\\alpha_m$ and $\\gamma$")
#plt.title("$\\lambda_1 = \\lambda_2 = -\\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,1.6))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-op4.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-op4-small.pgf', bbox_inches = "tight")

#========================
# Compare
#========================

fig = plt.figure()
plt.plot(rho, op1, "-", lw=1.0)
plt.plot(rho, op2, "-", lw=1.0)
#plt.plot(rho, op3, "-", lw=1.0)
plt.plot(rho, op4, "-", lw=1.0)
plt.legend(["$\\lambda_1 = \\lambda_2 = \\rho_{\\infty}$",
            "$\\lambda_1 = -\\rho_{\\infty}$, $\\lambda_2 = \\rho_{\\infty}$" + "\n" +  
            "$\\lambda_1 = \\rho_{\\infty}$, $\\lambda_2 = -\\rho_{\\infty}$",
            "$\\lambda_1 = \\lambda_2 = -\\rho_{\\infty}$"])
plt.xlabel("$\\rho_{\\infty}$$  ")
plt.ylabel("$\\frac{\\alpha_f\\gamma}{\\alpha_m}$")
#plt.title("$\\lambda_1 = -rho_{\\infty}$ \\& $\\lambda_2 = \\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,2.5))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-comp.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-comp-small.pgf', bbox_inches = "tight")
