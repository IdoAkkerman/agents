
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


def truncation(C):

   print("C = ")
   pprint(C)

   tr = simplify(C.trace())
   det = simplify(C.det())

   print()
   print("tr(C) = ")
   pprint(tr)

   print()
   print("det(C) = ")
   pprint(det)

   tau = (1+lmdt + lmdt**2/2) - tr  + det*(1-lmdt + lmdt**2/2)

   print("Truncation error = ")
   pprint(collect(expand(simplify(tau)),lmdt))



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

print()
print("A = ")
pprint(A)

print()
print("B = ")
pprint(B)

C = simplify(A.inv()*B)
print()
print("C = ")
pprint(B)

print("-------------------" )
print("  2nd order")
print("-------------------" )
truncation(C)

am2=af+gm-1/2
print("am =")
pprint(am2)
truncation(C.subs({am:am2}))

print("-------------------" )
print("   limit 0")
print("-------------------" )
Clim = C.limit(lmdt, 0)
print("C0 = ")
pprint(Clim)
evlim = simplify(Clim.eigenvals())
print()
pprint(evlim)
print()

print("-------------------" )
print("   limit infty")
print("-------------------" )
Clim = C.limit(lmdt, oo)
print("Cinf = ")
pprint(simplify(Clim))
evlim = simplify(Clim.eigenvals())
print()
pprint(evlim)
print()

print("-------------------" )
print("   Reparam")
print("-------------------" )

ev= list(evlim.keys())

print("-------------------" )
print("   Reparam: ++")
print("-------------------" )
afr = solve(-ev[0] + rho, af)[0]
gmr = solve(-ev[1] + rho, gm)[0]

print("alpha_f = ")
pprint(simplify(afr))
print("gamma = ")
pprint(simplify(gmr))

amr = afr+gmr - 1/2
print("alpha_m = ")
pprint(simplify(amr))

fac = afr*gmr/amr
print("fac = ")
pprint(simplify(fac))

print("-------------------" )
print("   Reparam: -+")
print("-------------------" )
afr = solve(-ev[0] - rho, af)[0]
gmr = solve(-ev[1] + rho, gm)[0]

print("alpha_f = ")
pprint(simplify(afr))
print("gamma = ")
pprint(simplify(gmr))

amr = afr+gmr - 1/2
print("alpha_m = ")
pprint(simplify(amr))

fac = afr*gmr/amr
print("fac = ")
pprint(simplify(fac))

print("-------------------" )
print("   Reparam: +-")
print("-------------------" )
afr = solve(-ev[0] + rho, af)[0]
gmr = solve(-ev[1] - rho, gm)[0]

print("alpha_f = ")
pprint(simplify(afr))
print("gamma = ")
pprint(simplify(gmr))

amr = afr+gmr - 1/2
print("alpha_m = ")
pprint(simplify(amr))

fac = afr*gmr/amr
print("fac = ")
pprint(simplify(fac))

print("-------------------" )
print("   Reparam: --")
print("-------------------" )
afr = solve(-ev[0] - rho, af)[0]
gmr = solve(-ev[1] - rho, gm)[0]

print("alpha_f = ")
pprint(simplify(afr))
print("gamma = ")
pprint(simplify(gmr))

amr = afr+gmr - 1/2
print("alpha_m = ")
pprint(simplify(amr))

fac = afr*gmr/amr
print("fac = ")
pprint(simplify(fac))

exit()


