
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

print("-------------------" )
print("   Matrices")
print("-------------------" )
A = Matrix([[w*w*dt*dt*af, 2*w*xi*dt*af,am],
            [1,0,-beta],
            [0,1,-gamma]])

pprint(A)
B = Matrix([[w*w*dt*dt*(af-1), 2*w*xi*dt*(af-1),(am-1)],
            [1,1,1/2-beta],
            [0,1,1-gamma]])
print()
pprint(B)

C = simplify(A.inv()*B)
print("C")
pprint(C)
print_latex(C)
print


print("-------------------" )
print("   limit 0")
print("-------------------" )
Clim = C.limit(dt, 0)
pprint(Clim)
evlim = simplify(Clim.eigenvals())
print()
pprint(evlim)

print("-------------------" )
print("   limit infty")
print("-------------------" )
Clim = C.limit(dt, oo)
pprint(simplify(Clim))
evlim = simplify(Clim.eigenvals())
print()
pprint(evlim)




tr = simplify(C.trace())
CC = simplify(C*C)
tr2 = simplify(CC.trace())
det = simplify(C.det())
#print("Poly ")
#pprint(tr)
#pprint(tr**2 - tr2)
#pprint(det)

#print("Poly latex")
#print_latex(tr)
#print_latex(tr**2 - tr2)
#print_latex(det)

#print("Poly latex2")
#print_latex(collect(expand(simplify(tr)),dt))
#print_latex(collect(expand(simplify(tr**2 - tr2)),dt))
#print_latex(collect(expand(simplify(det)),dt))

d = af*beta*dt*dt*w*w + 2*af*dt*gamma*w*xi + am
#print_latex(d)
print
print("Poly latex23")
print
#print_latex(collect(expand(simplify(d*tr)),dt))
#print_latex(collect(expand(simplify(d*(tr**2 - tr2))),dt))
#print_latex(collect(expand(simplify(d*det)),dt))


lmdt=(w*xi + w*I*sqrt(1-xi**2))*dt
pprint(lmdt)

dnp1 = 1+lmdt + (lmdt**2)/2 + (lmdt**3)/6
dn0 = 1
dnm1 = 1-lmdt + (lmdt**2)/2 - (lmdt**3)/6
dnm2 = 1-2*lmdt + 2*lmdt**2 -  8*(lmdt**3)/6


bla = dnp1 - tr*dn0 + ((tr**2 - tr2)*dnm1/2) - det*dnm2

print("eq expand")
#pprint(expand(simplify(bla),lmdt))


print("eq expand reduced ")
lmdt_red = lmdt.subs({xi:0})
bla_red = bla.subs({xi:0})
print("1")
pprint(collect(expand(simplify(bla_red)),w*dt))
print("2")
pprint(collect(expand(simplify(bla_red*(af*beta*dt*dt*w*w  + am)*(af*beta*dt*dt*w*w  + am))),w*dt))
#print("3")
#pprint(simplify(collect(expand(simplify(bla_red*(af*beta*dt*dt*w*w  + am))),w*dt)))

exit()
print("eq expand reduced")
lmdt_red = lmdt.subs({w:0})
bla_red = bla.subs({w:0})
pprint(collect(expand(simplify(bla_red*(af*beta*dt*w  + am))),dt))

##exit()

print("eq expand")
pprint(collect(expand(simplify(bla)),lmdt))


pprint(expand(simplify(bla*(af*gm*lmdt - am))))

am2=solve((1+lmdt + lmdt**2/2) - tr + 0.5*(tr**2 - tr2)*(1-lmdt + lmdt**2/2)- det*(1-2*lmdt + 2*lmdt**2), am)
print("eq end")

pprint(am2)
pprint(simplify(am2[0]))

pprint(am2[0].subs({lmdt: 0}))






##exit()









print("-------------------" )
print("   Force vanishing discriminant")
print("-------------------" )
AD=A.subs({ beta:(1/16)*(4*gamma**2 + 4*gamma +1)})
BD=B.subs({ beta:(1/16)*(4*gamma**2 + 4*gamma +1)})

pprint(AD)
print()
pprint(BD)

CD = simplify(AD.inv()*BD)
print("C")
pprint(CD)
print_latex(CD)


print("-------------------" )
print(" Disc = 0 :  limit 0")
print("-------------------" )
Clim = CD.limit(dt, 0)
pprint(Clim)
evlim = simplify(Clim.eigenvals())
print()
pprint(evlim)

print("-------------------" )
print("  Disc = 0:  limit infty")
print("-------------------" )
Clim = CD.limit(dt, oo)
pprint(Clim)
evlim = simplify(Clim.eigenvals())
print()
pprint(evlim)



print("-------------------" )
print("   Force 2nd-order")
print("-------------------" )
# Force 2nd-order
A2=A.subs({ gamma:1/2 - af + am})
B2=B.subs({ gamma:1/2 - af + am})

pprint(A2)
print()
pprint(B2)

C2 = simplify(A2.inv()*B2)
print("C")
pprint(C2)
print_latex(C2)


print("-------------------" )
print(" 2nd:  limit 0")
print("-------------------" )
Clim = C2.limit(dt, 0)
pprint(Clim)
evlim = simplify(Clim.eigenvals())
print()
pprint(evlim)

print("-------------------" )
print("  2nd:  limit infty")
print("-------------------" )
Clim = C2.limit(dt, oo)
pprint(Clim)
evlim = simplify(Clim.eigenvals())
print()
pprint(evlim)


for ev in evlim:
   print("-------------------------------------")
   sol = solveset(ev,beta)
   pprint(sol)


print("-------------------" )
print("   Force vanishing discriminant")
print("-------------------" )
# Force 2nd-order
A2D=A2.subs({ beta:(1/4)*(1 - af + am)**2})
B2D=B2.subs({ beta:(1/4)*(1 - af + am)**2})

pprint(A2D)
print()
pprint(B2D)

C2D = simplify(A2D.inv()*B2D)
print("C")
pprint(C2D)
print_latex(C2D)


print("-------------------" )
print(" 2nd:  limit 0")
print("-------------------" )
Clim = C2D.limit(dt, 0)
pprint(Clim)
evlim = simplify(Clim.eigenvals())
print()
pprint(evlim)

print("-------------------" )
print("  2nd:  limit infty")
print("-------------------" )
Clim = C2D.limit(dt, oo)
pprint(Clim)
evlim = simplify(Clim.eigenvals())
print()
pprint(evlim)


for ev in evlim:
   print("-------------------------------------")
   sol = solveset(ev,beta)
   pprint(sol)



print("C -- reduced")
print_latex(simplify(C*(af*beta*dt*dt*w*w  + af*gamma*dt*2*w*xi + am)))
#pprint(simplify(C.eigenvals()))




Clim = simplify(C.limit(dt, oo))
print("Clim")
pprint(Clim)
print_latex(Clim)

ev = simplify(Clim.eigenvals())
print("ev")
pprint(ev)
print_latex(ev)




