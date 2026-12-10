
from sympy import *
from sympy.printing.mathml import mathml
from sympy.plotting import plot
from sympy.solvers.inequalities import reduce_abs_inequality

def radius(C):
   am = symbols("alpha_m", real=True)

def radius3(C):

   am = symbols("alpha_m", real=True)
   af = symbols("alpha_f", real=True)
   gm = symbols("gamma", real=True)
   evs= simplify(C.eigenvals())

   for ev in evs:
      print("-------------------------------------")
      pprint(ev)
      absev = functions.elementary.complexes.Abs(ev)
      pprint(functions.elementary.complexes.Abs(ev))
      pprint(functions.elementary.complexes.arg(ev))
      afs = solveset(LessThan(absev,1), af, domain=S.Reals)
      pprint(afs)
      ams = solveset(LessThan(absev,1), am, domain=S.Reals)
      pprint(ams)
      gs = solveset(LessThan(absev,1), gm, domain=S.Reals)
      pprint(gs)
      lmdts = solveset(LessThan(absev,1), lmdt, domain=S.Reals)
      pprint(lmdts)

def radius2(C):

   am = symbols("alpha_m", real=True)
   af = symbols("alpha_f", real=True)
   gm = symbols("gamma", real=True)
   evs= simplify(C.eigenvals())

   for ev in evs:
      print("-------------------------------------")
      pprint(ev)
      absev = functions.elementary.complexes.Abs(ev)
      pprint(functions.elementary.complexes.Abs(ev))
      pprint(functions.elementary.complexes.arg(ev))
      lmdts = solveset(LessThan(absev,1), lmdt, domain=S.Reals)
      pprint(lmdts)



# Variables
lmdt = symbols("lambda.dt", complex=True)

am = symbols("alpha_m", real=True)
af = symbols("alpha_f", real=True)
gm = symbols("gamma", real=True)

x = symbols("x", real=True)
rho = symbols("rho", real=True)

# Matrices
print("-------------------" )
print("   Matrices")
print("-------------------" )
A = Matrix([[-af*lmdt, am],[1,-gm]])
B = Matrix([[lmdt*(1-af), am-1],[1,1-gm]])

pprint(A)
print()
pprint(B)

C = simplify(A.inv()*B)



tr = simplify(C.trace())
det = simplify(C.det())

pprint(tr)
pprint(det)

print_latex(tr)
print_latex(det)

bla = (1+lmdt + lmdt**2/2) - tr  + det*(1-lmdt + lmdt**2/2)
print("eq")
#pprint(simplify(bla))
#pprint(expand(bla))

#pprint(simplify(bla*(af*gm*lmdt - am)))
pprint(expand(simplify(bla*(af*gm*lmdt - am))))
pprint(collect(expand(simplify(bla*(af*gm*lmdt - am))),lmdt))
#pprint(expand(bla*(af*gm*lmdt - am)))

pprint(collect(expand(simplify(bla)),lmdt))
exit()
gm2=solve((1+lmdt + lmdt**2/2) - tr  + det*(1-lmdt + lmdt**2/2), gm)
print("eq end")

pprint(gm2)
pprint(simplify(gm2[0]))

pprint(gm2[0].subs({lmdt: 0}))

print("-------------------" )
print("  Limit 0")
print("-------------------" )
C0=C.subs({lmdt: 0})
pprint(C0)

tr0 = simplify(C0.trace())
det0 = simplify(C0.det())

pprint(simplify(tr.subs({lmdt: 0})))
pprint(tr0)
pprint(simplify(det.subs({lmdt: 0})))
pprint(det0)

gm02=solve(1 - tr0  + det0, gm)
pprint(gm02)


gm02=solve((1+lmdt + lmdt**2/2) - tr0  + det0*(1-lmdt + lmdt**2/2), gm)
pprint(gm02)
#pprint(simplify(gm02[0]))



#exit()
evs= simplify(C.eigenvals())
evsl= list(evs.keys())
pprint(evs)
pprint(evsl)
pprint(evsl[0])
pprint(evsl[1])

p = (evsl[0]+evsl[1])/2
q = (-evsl[0]+evsl[1])/2

print()
pprint(p)
print()
pprint(q)
print()

absp = functions.elementary.complexes.Abs(p)
absq = functions.elementary.complexes.Abs(q)
pprint(absp)
pprint(absq)

lmdts = solveset(LessThan(absp,1), lmdt)#, domain=S.Reals)
pprint(lmdts)
lmdts = solveset(LessThan(absq,1), lmdt)#, domain=S.Reals)
pprint(lmdts)

for ev in evs:
   pprint(ev)

radius(C)
#exit()

print("-------------------" )
print("   limit 0")
print("-------------------" )
Clim = C.limit(lmdt, 0)
radius(Clim)

print("-------------------" )
print("   1")
print("-------------------" )
Clim=C.subs({lmdt: 1})
radius(Clim)

#print("-------------------" )
#print("   2")
#print("-------------------" )
#Clim=C.subs({lmdt: 2})
#radius(Clim)

#print("-------------------" )
#print("   4")
#print("-------------------" )
#Clim=C.subs({lmdt: 4})
#radius(Clim)

print("-------------------" )
print("   8")
print("-------------------" )
Clim=C.subs({lmdt: 8})
radius(Clim)

print("-------------------" )
print("   limit infty")
print("-------------------" )
Clim = C.limit(lmdt, oo)
radius(Clim)




print("-------------------" )
print("   Force 2nd-order")
print("-------------------" )
# Force 2nd-order
A2=A.subs({am: gm + af - 1/2})
B2=B.subs({am: gm + af - 1/2})

pprint(A2)
print()
pprint(B2)

C2 = simplify(A2.inv()*B2)
#radius(C2)
print()
pprint(C2)

evlim = simplify(C2.eigenvals())
print()
pprint(evlim)

print("-------------------" )
print("   limit 0")
print("-------------------" )
Clim = C2.limit(lmdt, 0)
radius(Clim)

print("-------------------" )
print("   limit infty")
print("-------------------" )
Clim = C2.limit(lmdt, oo)
radius(Clim)



print("-------------------" )
print("   Introduce rho")
print("-------------------" )
# Use rho
Ar=A2.subs({gm: 1/(1+rho), af: 1/(1+rho)})
Br=B2.subs({gm: 1/(1+rho), af: 1/(1+rho)})

pprint(Ar)
print()
pprint(Br)
Cr = simplify(Ar.inv()*Br)
print()
pprint(simplify(Cr))


Cr = Matrix([
[(-4*lmdt*rho + 2*rho**2 - 4*rho -6)/(4*lmdt + 2*rho**2 - 4*rho -6), (rho**2-1)/(2*lmdt + rho**2 - 2*rho - 3)],
[(-4*lmdt*rho**2 -8*lmdt*rho - 4*lmdt)/(4*lmdt + 2*rho**2 - 4*rho -6),(-2*lmdt*rho  + 3*rho**2 + 2*rho - 1)/(2*lmdt + rho**2 - 2*rho - 3)]
])

print()
pprint(Cr)
print_latex(Cr)

print()
pprint(simplify(Cr))
print_latex(simplify(Cr))
radius3(Cr)

print("-------------------" )
print("   limit 0")
print("-------------------" )
Crlim = Cr.limit(lmdt, 0)
radius(Crlim)
pprint(Crlim)
evlim = simplify(Crlim.eigenvals())
print()
pprint(evlim)
print("-------------------" )
print("   limit infty")
print("-------------------" )
Crlim = Cr.limit(lmdt, oo)
pprint(Crlim)
evlim = simplify(Crlim.eigenvals())
print()
pprint(evlim)
radius(Crlim)
print("-------------------" )
print("   eigenvalues")
print("-------------------" )
evr = simplify(Cr.eigenvals())
pprint(evr)


ev = symbols("ev")
CC = Br - ev * Ar
ch = CC.det()
evr2 = solve(ch, ev)

pprint(evr2)

for ev, ev2  in zip(evr,evr2):
   print("-------------------------------------")
   pprint(ev)
   pprint(ev2)
   pprint(simplify(ev-ev2))
   print()
   #pprint(simplify(ev))
   print("gnuplot format")
   print(ev.subs({lmdt: x})) 
   print(ev2.subs({lmdt: x})) 
   print()
   #print(simplify(ev.subs({lmdt: x})))
   print("latex format")
   print_latex(ev.subs({lmdt: x}))
   print_latex(ev2.subs({lmdt: x}))
