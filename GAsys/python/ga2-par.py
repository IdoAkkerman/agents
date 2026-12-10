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
# Option 1
#========================
af = 1.0/(1.0 - rho)
gamma = (3.0+rho)/(2*(1.0-rho))

beta = (4.0*rho**2 + 4.0*rho  + 1.0)/16.0
am = af + gamma - 1.0/2.0
op1a=af*gamma/am
op1b=af*beta/am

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

plt.ylim((0,5))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-op1.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-op1-small.pgf', bbox_inches = "tight")

#========================
# Option 2
#========================
af = 1.0/(1.0 + rho)
gamma = (3.0+rho)/(2*(1.0-rho))

beta = (4.0*rho**2 + 4.0*rho  + 1.0)/16.0
am = af + gamma - 1.0/2.0
op2a=af*gamma/am
op2b=af*beta/am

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

plt.ylim((0,5))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-op2.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-op2-small.pgf', bbox_inches = "tight")

#========================
# Option 3
#========================
af = 1.0/(1.0 - rho)
gamma = (3.0-rho)/(2*(1.0+rho))

beta = (4.0*rho**2 + 4.0*rho  + 1.0)/16.0
am = af + gamma - 1.0/2.0
op3a=af*gamma/am
op3b=af*beta/am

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

plt.ylim((0,5))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-op3.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-op3-small.pgf', bbox_inches = "tight")

#========================
# Option 4
#========================
af = 1.0/(1.0 + rho)
gamma = (3.0-rho)/(2*(1.0+rho))


beta = (4.0*rho**2 + 4.0*rho  + 1.0)/16.0
am = af + gamma - 1.0/2.0
op4a=af*gamma/am
op4b=af*beta/am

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
plt.savefig('ga2-op4.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-op4-small.pgf', bbox_inches = "tight")

#========================
# Compare
#========================

fig = plt.figure()
plt.plot(rho, op1a, "-", lw=1.0)
plt.plot(rho, op2a, "-", lw=1.0)
plt.plot(rho, op3a, "-", lw=1.0)
plt.plot(rho, op4a, "-", lw=1.0)
plt.legend(["$\\lambda_{1,2} = \\lambda_3 = \\rho_{\\infty}$",
            "$\\lambda_{1,2} = \\rho_{\\infty}$, $\\lambda_2 = -\\rho_{\\infty}$" + "\n" +  
            "$\\lambda_{1,2} = -\\rho_{\\infty}$, $\\lambda_2 = \\rho_{\\infty}$",
            "$\\lambda_{1,2} = \\lambda_3 = -\\rho_{\\infty}$"])
plt.xlabel("$\\rho_{\\infty}$$  ")
plt.ylabel("$\\frac{\\alpha_f\\gamma}{\\alpha_m}$")
#plt.title("$\\lambda_1 = -rho_{\\infty}$ \\& $\\lambda_2 = \\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,2.5))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-comp-a.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-comp-a-small.pgf', bbox_inches = "tight")

fig = plt.figure()
plt.plot(rho, op1b, "-", lw=1.0)
plt.plot(rho, op2b, "-", lw=1.0)
plt.plot(rho, op3b, "-", lw=1.0)
plt.plot(rho, op4b, "-", lw=1.0)
plt.legend(["$\\lambda_{1,2} = \\lambda_3 = \\rho_{\\infty}$",
            "$\\lambda_{1,2} = \\rho_{\\infty}$, $\\lambda_2 = -\\rho_{\\infty}$" + "\n" +  
            "$\\lambda_{1,2} = -\\rho_{\\infty}$, $\\lambda_2 = \\rho_{\\infty}$",
            "$\\lambda_{1,2} = \\lambda_3 = -\\rho_{\\infty}$"])
plt.xlabel("$\\rho_{\\infty}$$  ")
plt.ylabel("$\\frac{\\alpha_f\\gamma}{\\alpha_m}$")
#plt.title("$\\lambda_1 = -rho_{\\infty}$ \\& $\\lambda_2 = \\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,1))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-comp-b.pgf', bbox_inches = "tight")


textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga2-comp-b-small.pgf', bbox_inches = "tight")
