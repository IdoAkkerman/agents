
from sympy import *
from sympy.printing.mathml import mathml
from sympy.plotting import plot
import numpy as np
import matplotlib.pyplot as plt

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
A = Matrix([[-af*lmdt*I, am],[1,-gm]])
B = Matrix([[lmdt*I*(1-af), am-1],[1,1-gm]])

pprint(A)
print()
pprint(B)

# Final amplification matrix
C = simplify(A.inv()*B)
print()
pprint(C)
#pprint(simplify(C.eigenvals()))


print("-------------------" )
print("   limit 0")
print("-------------------" )
Clim = C.limit(lmdt, 0)
pprint(Clim)
evlim = simplify(Clim.eigenvals())
print()
pprint(evlim)



print("-------------------" )
print("   limit infty")
print("-------------------" )
Clim = C.limit(lmdt, oo)
pprint(Clim)
evlim = simplify(Clim.eigenvals())
print()
pprint(evlim)

print("-------------------" )
print("   Force 2nd-order")
print("-------------------" )
# Force 2nd-order
A2=A.subs({am: gm + af - 1/2})
B2=B.subs({am: gm + af - 1/2})

pprint(A2)
print()
pprint(B2)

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
pprint(Cr)
print_latex(Cr)

print()
pprint(simplify(Cr))
print_latex(simplify(Cr))

#print("-------------------" )
#print("   limit 0")
#print("-------------------" )
#Crlim = Cr.limit(lmdt, 0)
#pprint(Crlim)
#evlim = simplify(Crlim.eigenvals())
#print()
#pprint(evlim)

#print("-------------------" )
#print("   limit infty")
#print("-------------------" )
#Crlim = Cr.limit(lmdt, oo)
#pprint(Crlim)
#evlim = simplify(Crlim.eigenvals())
#print()
#pprint(evlim)


print("-------------------" )
print("   eigenvalues")
print("-------------------" )
ev = symbols("ev")
CC = Br - ev * Ar
ch = CC.det()
evr = solve(ch, ev)


pprint(evr)

for ev in evr:
   print("-------------------------------------")
   pprint(ev)
   print()
   #pprint(simplify(ev))
   print("gnuplot format")
   print(ev.subs({lmdt: x})) 
   print()
   #print(simplify(ev.subs({lmdt: x})))
   print("latex format")
   print_latex(ev.subs({lmdt: x}))

for ev in evr:
   print("-------------------------------------")
   pprint(functions.elementary.complexes.Abs(ev))
   pprint(functions.elementary.complexes.arg(ev))

for ev in evr:
   print("-------------------------------------")
   print("latex format")
   print_latex(functions.elementary.complexes.Abs(ev))
   print_latex(functions.elementary.complexes.arg(ev))

#evr = simplify(Cr.eigenvals())
#pprint(evr)

#for ev in evr:
#   print("-------------------------------------")
#   pprint(ev)
#   print()
#   #pprint(simplify(ev))
#   print("gnuplot format")
#   print(ev.subs({lmdt: x})) 
#   print()
#   #print(simplify(ev.subs({lmdt: x})))
#   print("latex format")
#   print_latex(ev.subs({lmdt: x}))
#for ev in evr:
#   ev0o75 = functions.elementary.complexes.Abs(ev.subs({rho: 0.75}))
#   p2 = plot(ev0o75 , show=False, xlim=[0,20], ylim=[0,1])
#   p2.show()


for r in np.linspace(0,1,5):
   print(r)
   samples = 401
   X = np.zeros((samples,5))
   i = 0
   for lm in np.logspace(-2,4,samples):
      rr = r
      if (r==0):
         rr=1e-8
      if (r==1):
         rr=1 - 1e-8
      X[i,0] = lm
      lmm = lm
      if (lm==0):
         lmm=1e-3

      Crr = simplify(Cr.subs({rho: rr, lmdt: lmm}))
      evr = simplify(Crr.eigenvals())

      ev0 = simplify(functions.elementary.complexes.Abs(list(evr)[0]))
      ev1 = simplify(functions.elementary.complexes.Abs(list(evr)[1]))
      if (ev0 > ev1):
         X[i,1] = ev0
         X[i,2] = ev1
         X[i,3] = simplify(functions.elementary.complexes.arg(list(evr)[0])).subs({pi: 3.1415})
         X[i,4] = simplify(functions.elementary.complexes.arg(list(evr)[1])).subs({pi: 3.1415})
      else:
         X[i,2] = ev0
         X[i,1] = ev1
         X[i,4] = simplify(functions.elementary.complexes.arg(list(evr)[0])).subs({pi: 3.1415})
         X[i,3] = simplify(functions.elementary.complexes.arg(list(evr)[1])).subs({pi: 3.1415})

      i = i+1

   print(X)
   np.savetxt("rho"+ str(r) + ".dat",X)
