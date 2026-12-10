
from sympy import *
from sympy.printing.mathml import mathml
from sympy.plotting import plot
from sympy.solvers.inequalities import reduce_abs_inequality

def radius(C):

   am = symbols("alpha_m", real=True)
   af = symbols("alpha_f", real=True)
   gm = symbols("gamma", real=True)
   evs= simplify(C.eigenvals())

   for ev in evs:
      print("-------------------------------------")
      pprint(ev)
      absev = functions.elementary.complexes.Abs(ev)
      #pprint(functions.elementary.complexes.Abs(ev))
      #pprint(functions.elementary.complexes.arg(ev))
      #afs = solveset(LessThan(absev,1), af, domain=S.Reals)
      #pprint(afs)
      #ams = solveset(LessThan(absev,1), am, domain=S.Reals)
      #pprint(ams)
      #gs = solveset(LessThan(absev,1), gm, domain=S.Reals)
      #pprint(gs)
      lmdts = solveset(LessThan(absev,1), lmdt)
      pprint(lmdts)


# Variables
lmdt = symbols("lambda.dt", real=True)

am = symbols("alpha_m", real=True)
af = symbols("alpha_f", real=True)
gm = symbols("gamma", real=True)

x = symbols("x", real=True)
rho = symbols("rho", real=True)

# Matrices
print("-------------------" )
print("   Matrices")
print("-------------------" )
A = Matrix([[-af*I*lmdt, am],[1,-gm]])
B = Matrix([[I*lmdt*(1-af), am-1],[1,1-gm]])

print("-------------------" )
print("   Force 2nd-order " )
print("-------------------" )
A2=A.subs({am: gm + af - 1/2})
B2=B.subs({am: gm + af - 1/2})

Cr = simplify(A2.inv()*B2)
print()
pprint(Cr)

ev = symbols("ev")
CC = B2 - ev * A2
ch = CC.det()
evr2 = solve(ch, ev)
pprint(simplify(evr2[0]))
pprint(simplify(evr2[1]))

print("-------------------" )
print("    1/2*pi" )
print("-------------------" )
A2i=A2.subs({lmdt:1/2*pi})
B2i=B2.subs({lmdt:1/2*pi})
C2i = simplify(A2i.inv()*B2i)

print()
pprint(C2i)


CC = B2i - ev * A2i
ch = CC.det()
evr2 = solve(ch, ev)
pprint(simplify(evr2[0]))
pprint(simplify(evr2[1]))

exit()

A2a=A.subs({af: 1/2 + am - gm})
B2a=B.subs({af: 1/2 + am - gm})

Cra = simplify(A2a.inv()*B2a)
print()
pprint(Cra)

A2b=A.subs({gm: 1/2 + am - af})
B2b=B.subs({gm: 1/2 + am - af})

Crb = simplify(A2b.inv()*B2b)
print()
pprint(Crb)

print("-------------------" )
print("   limit infty")
print("-------------------" )
Clim = Crb.limit(lmdt, oo)
pprint(Clim)
radius(Clim)

print("-------------------" )
print("   Introduce rho ++")
print("-------------------" )
Ar=A2.subs({gm: 1/(1+rho), af: 1/(1+rho)})
Br=B2.subs({gm: 1/(1+rho), af: 1/(1+rho)})

pprint(Ar)
print()
pprint(Br)


CC = Br - ev * Ar
ch = CC.det()
evr2 = solve(ch, ev)
pprint(evr2)

Cr = simplify(Ar.inv()*Br)

radius(Cr)


print("-------------------" )
print("   Introduce rho-+")
print("-------------------" )
Ar=A2.subs({gm: 1/(1-rho), af: 1/(1+rho)})
Br=B2.subs({gm: 1/(1-rho), af: 1/(1+rho)})

pprint(Ar)
print()
pprint(Br)
Cr = simplify(Ar.inv()*Br)

radius(Cr)



