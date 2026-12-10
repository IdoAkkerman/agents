
from sympy import *
from sympy.printing.mathml import mathml

dt = symbols("dt", real=True)
xi = symbols("xi", real=True)
w = symbols("omega", real=True)

lm = symbols("lambda", real=True)
am = symbols("alpha_m", real=True)
af = symbols("alpha_f", real=True)
beta = symbols("beta", real=True)
gamma = symbols("gamma", real=True)

rho = symbols("rho", real=True)


print("-------------------" )
print("   Matrices")
print("-------------------" )
A = Matrix([[w*w*dt*dt*af, 2*w*xi*dt*af,am],
            [1,0,-beta],
            [0,1,-gamma]])

print()
print("A = ")
pprint(A)
B = Matrix([[w*w*dt*dt*(af-1), 2*w*xi*dt*(af-1),(am-1)],
            [1,1,1/2-beta],
            [0,1,1-gamma]])
print()
print("B = ")
pprint(B)

C = simplify(A.inv()*B)
print("C = ")
pprint(C)

print("-------------------" )
print("   limit 0")
print("-------------------" )
Clim = C.limit(dt, 0)
print("C0 = ")
pprint(Clim)
evlim = simplify(Clim.eigenvals())
print()
pprint(evlim)
print()

print("-------------------" )
print("   limit infty")
print("-------------------" )
Clim = C.limit(dt, oo)
print("Cinf = ")
pprint(simplify(Clim))
evlim = simplify(Clim.eigenvals())
print()
pprint(evlim)
print()


print("-------------------" )
print("  Reparam")
print("-------------------" )

print()
pprint(evlim)
print()

ev= list(evlim.keys())


disc =(ev[2]-ev[1])**2
print("disc = ")
pprint(simplify(disc))

beta_disc0 = solve(disc, beta)[0]
print("beta_disc0 = ")
pprint(simplify(beta_disc0))

ev0 = simplify(ev[0])
ev1 = simplify(ev[1].subs({beta:beta_disc0}))

print("evs = ")
pprint({ev0,ev1})
print()


print("-------------------" )
print("   Op1: ++")
print("-------------------" )
afr = solve(-ev0 + rho, af)[0]
gmr = solve(-ev1 + rho, gamma)[0]

print("alpha_f = ")
pprint(simplify(afr))
print("gamma = ")
pprint(simplify(gmr))

amr = afr+gmr - 1/2
print("alpha_m = ")
pprint(simplify(amr))

br = simplify(beta_disc0.subs({gamma:gmr}))
print("beta = ")
pprint(simplify(br))

fac1 = simplify(afr*gmr/amr)
fac2 = simplify(afr*br/amr)
print("fac = ")
pprint({fac1,fac2})
print("-------------------" )
print("   Op2: +-")
print("-------------------" )
gmr = solve(-ev1 + rho, gamma)[0]
afr = solve(-ev0 - rho, af)[0]

print("alpha_f = ")
pprint(simplify(afr))
print("gamma = ")
pprint(simplify(gmr))

amr = afr+gmr - 1/2
print("alpha_m = ")
pprint(simplify(amr))

br = simplify(beta_disc0.subs({gamma:gmr}))
print("beta = ")
pprint(simplify(br))

fac1 = simplify(afr*gmr/amr)
fac2 = simplify(afr*br/amr)
print("fac = ")
pprint({fac1,fac2})



print("-------------------" )
print("   Op3: -+")
print("-------------------" )
gmr = solve(-ev1 - rho, gamma)[0]
afr = solve(-ev0 + rho, af)[0]

print("alpha_f = ")
pprint(simplify(afr))
print("gamma = ")
pprint(simplify(gmr))

amr = afr+gmr - 1/2
print("alpha_m = ")
pprint(simplify(amr))

fac1 = simplify(afr*gmr/amr)
fac2 = simplify(afr*br/amr)
print("fac = ")
pprint({fac1,fac2})



print("-------------------" )
print("   Op4: --")
print("-------------------" )
afr = solve(-ev0 - rho, af)[0]
gmr = solve(-ev1 - rho, gamma)[0]

print("alpha_f = ")
pprint(simplify(afr))
print("gamma = ")
pprint(simplify(gmr))

amr = afr+gmr - 1/2
print("alpha_m = ")
pprint(simplify(amr))

br = simplify(beta_disc0.subs({gamma:gmr}))
print("beta = ")
pprint(simplify(br))

fac1 = simplify(afr*gmr/amr)
fac2 = simplify(afr*br/amr)
print("fac = ")
pprint({fac1,fac2})


exit()








exit()
