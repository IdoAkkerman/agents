
from sympy import *
from sympy.printing.mathml import mathml
from sympy.plotting import plot




# Variables
lmdt = symbols("lambda.dt", real=True)

am = symbols("alpha_m", real=True)
af = symbols("alpha_f", real=True)
gm = symbols("gamma", real=True)


# Matrices
print()
print("-------   Matrices   ------------")
print()
A = Matrix([[-af*lmdt, am],[1,-gm]])
B = Matrix([[lmdt*(1-af), am-1],[1,1-gm]])

pprint(A)
print()
pprint(B)

# Final amplification matrix
C = simplify(A.inv()*B)
pprint(C)
#pprint(simplify(C.eigenvals()))

# Eigenvalues in the limit
print()
print("-------  Eigenvalues in the limit  ------------")
print()
Clim = C.limit(lmdt, oo)
print()
pprint(Clim)
print()
pprint(simplify(Clim.eigenvals()))


# Use rho
print("-------   rho   ------------")
rho = symbols("rho", real=True)

afr = Eq(af, 1/(1+rho))
amr = Eq(am, (2/(1+rho)) - (1/2))
gmr = Eq(gm, 1/(1+rho))

print()
pprint(afr)
pprint(amr)
pprint(gmr)
print()

Ar2=A.subs({af: 1/(1+rho),gm: 1/(1+rho), am:(2/(1+rho)) - (1/2)})
Br2=B.subs({af: 1/(1+rho),gm: 1/(1+rho), am:(2/(1+rho)) - (1/2)})
pprint(Ar2)
print()
#pprint(Ar2.inv())
#print()
pprint(Br2)
Cr2 = simplify(Ar2.inv()*Br2)
print()
pprint(Cr2)
ev2 = simplify(Cr2.eigenvals())
print()
pprint(simplify(Cr2.eigenvals()))

print("-------   limit   ------------")


Cr2lim = Cr2.limit(lmdt, oo)
pprint(Cr2lim)
ev2lim = simplify(Cr2lim.eigenvals())
pprint(ev2lim )

#print(ev2[0])
#ev0o75 = ev2[0][0].subs(rho, 0.75)

print("-------   plot   ------------")
x = symbols("x", real=True)
for ev in ev2:
   print(simplify(ev.subs({lmdt: x})))

   ##ev0o75 = ev.subs({rho: 0.75})
   print(simplify(ev.subs({rho: 0},{lmdt: x})))
   print(simplify(ev.subs({rho: 0.5},{lmdt: x})))
   print(simplify(ev.subs({rho: 1},{lmdt: x})))
   #p2 = plot(ev0o75 , show=False, xlim=[30,100], ylim=[-1,1])
   #p2.show()

