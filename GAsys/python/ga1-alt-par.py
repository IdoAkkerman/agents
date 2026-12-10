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



rho = np.arange(-0.99, 1.0, 0.01)




#========================
# Option 1
#========================
af = 1.0/(1.0 - rho)
gamma = 1.0/(1.0 - rho)
am = af + gamma - 1.0/2.0
op1=af*gamma/am

fig = plt.figure()
plt.plot(rho, af, "-", lw=1.0)
#plt.plot(rho, gamma, "-", lw=1.0)
plt.plot(rho, am, "-", lw=1.0, color='C2')
plt.legend(["$\\alpha_f=\\gamma$","$\\alpha_m$"])
plt.xlabel("$\\rho_{\\infty}$")
#plt.ylabel("$\\alpha_f$, $\\alpha_m$ and $\\gamma$")
#plt.title("$\\lambda_1 = \\lambda_2 = \\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,5))
plt.xlim((-1,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-pp.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-pp-small.pgf', bbox_inches = "tight")

#========================
# Option 2
#========================
af = 1.0/(1.0 - rho)
gamma = 1.0/(1.0 + rho)
am = af + gamma - 1.0/2.0
op2=af*gamma/am

fig = plt.figure()
plt.plot(rho, af, "-", lw=1.0)
plt.plot(rho, gamma, "-", lw=1.0)
plt.plot(rho, am, "-", lw=1.0)
plt.legend(["$\\alpha_f$", "$\\gamma$","$\\alpha_m$"])
plt.xlabel("$\\rho_{\\infty}$")
#plt.ylabel("$\\alpha_f$, $\\alpha_m$ and $\\gamma$")
#plt.title("$\\lambda_1 = \\lambda_2 = \\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,5))
plt.xlim((-1,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-pm.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-pm-small.pgf', bbox_inches = "tight")


#========================
# Compare
#========================

fig = plt.figure()
plt.plot(rho, op1, "-", lw=1.0)
plt.plot(rho, op2, "-", lw=1.0)
plt.legend(["$\\lambda_1 =  \\lambda_2$",
            "$\\lambda_1 = -\\lambda_2$"])
plt.xlabel("$\\rho_{\\infty}$$")
plt.ylabel("$\\frac{\\alpha_f\\gamma}{\\alpha_m}$")
#plt.title("$\\lambda_1 = -rho_{\\infty}$ \\& $\\lambda_2 = \\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,2))
plt.xlim((-1,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-comp-pppm.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-comp1-pppm-small.pgf', bbox_inches = "tight")







#========================
# Option 1
#========================
af = 1.0/(1.0 - rho)
gamma = 1.0+ 0*rho
am = af + gamma - 1.0/2.0
op1=af*gamma/am

fig = plt.figure()
plt.plot(rho, af, "-", lw=1.0)
plt.plot(rho, gamma, "-", lw=1.0)
plt.plot(rho, am, "-", lw=1.0)
plt.legend(["$\\alpha_f$", "$\\gamma$","$\\alpha_m$"])
plt.xlabel("$\\rho_{\\infty}$")
#plt.ylabel("$\\alpha_f$, $\\alpha_m$ and $\\gamma$")
#plt.title("$\\lambda_1 = \\lambda_2 = \\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,5))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-p0.pgf', bbox_inches = "tight")



textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-p0-small.pgf', bbox_inches = "tight")




#========================
# Option 2
#========================
af = 1.0/(1.0 + rho)
gamma = 1.0 + 0*rho
am = af + gamma - 1.0/2.0
op2=af*gamma/am

fig = plt.figure()
plt.plot(rho, af, "-", lw=1.0)
plt.plot(rho, gamma, "-", lw=1.0)
plt.plot(rho, am, "-", lw=1.0)

plt.legend(["$\\alpha_f$","$\\gamma$","$\\alpha_m$"])
plt.xlabel("$\\rho_{\\infty}$")
#plt.ylabel("$\\alpha_f$, $\\alpha_m$ and $\\gamma$")
#plt.title("$\\lambda_1 = -\\rho_{\\infty}$, $\\lambda_2 = \\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,1.6))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-m0.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-m0-small.pgf', bbox_inches = "tight")


#========================
# Option 3
#========================
af = 1.0/(1.0 - rho)
gamma =  0.5+ 0*rho
am = af + gamma - 1.0/2.0
op3=af*gamma/am

fig = plt.figure()
plt.plot(rho, af, "-", lw=1.0)
plt.plot(rho, gamma, "-", lw=1.0)
#plt.plot(rho, am, "-", lw=1.0)
plt.legend(["$\\alpha_f=\\alpha_m$", "$\\gamma$"])
plt.xlabel("$\\rho_{\\infty}$")
#plt.ylabel("$\\alpha_f$, $\\alpha_m$ and $\\gamma$")
#plt.title("$\\lambda_1 = \\rho_{\\infty}$, $\\lambda_2 = -\\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,5))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-p1.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-p1-small.pgf', bbox_inches = "tight")

#========================
# Option 4
#========================
af = 1.0/(1.0 + rho)
gamma =  0.5+ 0*rho
am = af + gamma - 1.0/2.0
op4=af*gamma/am

fig = plt.figure()
plt.plot(rho, af, "-", lw=1.0)
plt.plot(rho, gamma, "-", lw=1.0)
#plt.plot(rho, am, "-", lw=1.0)
plt.legend(["$\\alpha_f=\\alpha_m$", "$\\gamma$"])
plt.xlabel("$\\rho_{\\infty}$$  ")
#plt.ylabel("$\\alpha_f$, $\\alpha_m$ and $\\gamma$")
#plt.title("$\\lambda_1 = \\lambda_2 = -\\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,1))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-m1.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-m1-small.pgf', bbox_inches = "tight")

#========================
# Compare
#========================

fig = plt.figure()
plt.plot(rho, op1, "-", lw=1.0)
plt.plot(rho, op2, "-", lw=1.0)
plt.legend(["$\\lambda_1 = \\rho_{\\infty}$, $\\lambda_2 = 0$",
            "$\\lambda_1 = -\\rho_{\\infty}$, $\\lambda_2 = 0$"])
plt.xlabel("$\\rho_{\\infty}$$  ")
plt.ylabel("$\\frac{\\alpha_f\\gamma}{\\alpha_m}$")
#plt.title("$\\lambda_1 = -rho_{\\infty}$ \\& $\\lambda_2 = \\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,1))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-comp0.pgf', bbox_inches = "tight")

fig = plt.figure()
plt.plot(rho, op3, "-", lw=1.0)
plt.plot(rho, op4, "-", lw=1.0)
plt.legend(["$\\lambda_1 = \\rho_{\\infty}$, $\\lambda_2 = 1$",
            "$\\lambda_1 = -\\rho_{\\infty}$, $\\lambda_2 = 1$"])
plt.xlabel("$\\rho_{\\infty}$$  ")
plt.ylabel("$\\frac{\\alpha_f\\gamma}{\\alpha_m}$")
#plt.title("$\\lambda_1 = -rho_{\\infty}$ \\& $\\lambda_2 = \\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,1))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-comp1.pgf', bbox_inches = "tight")



fig = plt.figure()
plt.plot(rho, op1, "-", lw=1.0)
plt.plot(rho, op2, "-", lw=1.0)
plt.plot(rho, op3, "-", lw=1.0)
#plt.plot(rho, op4, "-", lw=1.0)
plt.legend(["$\\lambda_1 = \\rho_{\\infty}$, $\\lambda_2 = 0$",
            "$\\lambda_1 = -\\rho_{\\infty}$, $\\lambda_2 = 0$",
            "$\\lambda_1 = \\rho_{\\infty}$, $\\lambda_2 = 1$" + "\n" +
            "$\\lambda_1 = -\\rho_{\\infty}$, $\\lambda_2 = 1$"])
plt.xlabel("$\\rho_{\\infty}$$  ")
plt.ylabel("$\\frac{\\alpha_f\\gamma}{\\alpha_m}$")
#plt.title("$\\lambda_1 = -rho_{\\infty}$ \\& $\\lambda_2 = \\rho_{\\infty}$")
plt.grid(True)

plt.ylim((0,1))
plt.xlim((0,1))

textwidth=0.8*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-comp.pgf', bbox_inches = "tight")

textwidth=0.5*6.47
fig.set_size_inches(w=textwidth, h=(2.5/5.0)*textwidth)
plt.savefig('ga1-alt-comp-small.pgf', bbox_inches = "tight")
