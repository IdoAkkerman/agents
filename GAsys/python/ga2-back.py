
from sympy import *
from sympy.printing.mathml import mathml

dt = symbols("dt", real=True)
k= symbols("k", real=True)
c  = symbols("c", real=True)
m    = symbols("m", real=True)

lm = symbols("lambda", real=True)
am = symbols("alpha_m", real=True)
af = symbols("alpha_f", real=True)
beta = symbols("beta", real=True)
gamma = symbols("gamma", real=True)


A = Matrix([[k*dt*dt*af, c*dt*af,m*am],
            [1,0,-beta],
            [0,1,-gamma]])

pprint(A)

B = Matrix([[k*dt*dt*(1-af), c*dt*(1-af),m*(1-am)],
            [1,1,0.5-beta],
            [0,1,1-gamma]])


pprint(B)


C = simplify(A.inv()*B)
pprint(C)
print_latex(C)
print_latex(simplify(C*(af*beta*dt*dt*k  + af*gamma*dt*c + am*m)))
#pprint(simplify(C.eigenvals()))




Clim = simplify(C.limit(dt, oo))
pprint(Clim)
print_latex(Clim)

ev = simplify(Clim.eigenvals())
pprint(ev)
print_latex(ev)




