
from sympy import *
from sympy.printing.mathml import mathml


def truncation(C, d, xi, w, am2):

   print("C = ")
   pprint(C)

   print("d = ")
   pprint(d)

   Cd = C*d

   # Characterisctic polynomial terms
   tr = simplify(collect(expand(simplify(Cd.trace())),dt))
   print("tr(C) = ")
   pprint(tr)

   CC = simplify(Cd*Cd)
   tr2 = simplify(collect(expand(simplify(CC.trace())),dt))
   print(" tr(C^2) = ")
   pprint(tr2)

   det = simplify(collect(expand(simplify(Cd.det())),dt))
   print("det(C) = ")
   pprint(det)

   # Taylor series of analytical solution
   lmdt=(-xi + sqrt(xi**2 - w**2))*dt
   if (xi == 0) :
      lmdt = w*I*dt
   if (w == 0) :
      lmdt = -2*xi*dt
   pprint(lmdt)

   dnp1 = 1+lmdt + (lmdt**2)/2 + (lmdt**3)/6 #+ (lmdt**4)/24
   dn0 = 1
   dnm1 = 1-lmdt + (lmdt**2)/2 - (lmdt**3)/6 #+ (lmdt**4)/24
   dnm2 = 1-2*lmdt + 2*lmdt**2 -  8*(lmdt**3)/6 #+ 16*(lmdt**4)/24

   # Characterisctic polynomial correct for scaling of matrix
   tau = dnp1*d*d*d - (tr*dn0*d*d) + (((tr2**2 - tr2)/2)*dnm1*d) - det*dnm2+O(dt**4)

   print("Truncation error")
   tau_clean = collect(expand(simplify(tau)), dt)
   pprint(tau_clean)
   pprint(nsimplify(tau_clean, tolerance=1e-10, rational=True))

   print("2nd order requirement")
   pprint(am2)

   print("Check truncation error")
   tau2 = collect(expand(simplify(tau_clean.subs({am:am2})+O(dt**4))), dt)
   pprint(tau2)

dt = symbols("dt", real=True)
xi = symbols("xi", real=True)
w = symbols("omega", real=True)

lm = symbols("lambda", real=True)
am = symbols("alpha_m", real=True)
af = symbols("alpha_f", real=True)
av = symbols("alpha_v", real=True)
beta = symbols("beta", real=True)
gamma = symbols("gamma", real=True)

rho = symbols("rho", real=True)

print("-------------------" )
print("   Matrices")
print("-------------------" )
A = Matrix([[ am , 2*av*xi*dt,af*w*w*dt*dt],
            [-gamma,1,0],
            [0,-gamma,1]])

print()
print("A = ")
pprint(A)
B = Matrix([[ am-1 , 2*(av-1)*xi*dt,(af-1)*w*w*dt*dt],
            [1-gamma,1,0],
            [0,1-gamma,1]])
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
print("   RHO -- 1st order problem")
print("-------------------" )
Cr=simplify(C.subs({af:1/(1+rho), gamma:1/(1+rho), am: (3-rho)/(2 + 2*rho)}))


print("Cr = ")
pprint(Cr)

print("-------------------" )
print("   limit 0")
print("-------------------" )
Clim = Cr.limit(dt, 0)
print("C0 = ")
pprint(Clim)
evlim = simplify(Clim.eigenvals())
print()
pprint(evlim)
print()

print("-------------------" )
print("   limit infty")
print("-------------------" )
Clim = Cr.limit(dt, oo)
print("Cinf = ")
pprint(simplify(Clim))
evlim = simplify(Clim.eigenvals())
print()
pprint(evlim)
print()

#print("-------------------" )
#print("   Eigns")
#print("-------------------" )

#evlim = simplify(Cr.eigenvals())
#print()
#pprint(evlim)
#print()


print("-------------------" )
print("  2nd order")
print("-------------------" )
#d = af*beta*dt*dt*w*w + 2*af*dt*gamma*w*xi + am
#print("numerator = ")
#pprint(d)
# Scale matrix
#Cd =C*d

# Characterisctic polynomial terms
#tr = nsimplify(collect(expand(simplify(Cd.trace())),w*dt), tolerance=1e-10, rational = True)
#print(" tr(C) = ")
#pprint(tr)

#CC = simplify(Cd*Cd)
#tr2 = nsimplify(collect(expand(simplify(CC.trace())),w*dt), tolerance=1e-10, rational = True)
#print(" tr(C^2) = ")
#pprint(tr2)

#det = nsimplify(collect(expand(simplify(Cd.det())),w*dt), tolerance=1e-10, rational = True)
#print("det(C^2) = ")
#pprint(det)


print("-------------------" )
print("  2nd order: Pure convection")
print("-------------------" )
C0 = simplify(C.subs({xi:0}))
print("C0 = ")
pprint(C0)

d0 = af*af*gamma*gamma*dt*dt*w*w + am*am
d0 = af*gamma*gamma*dt*dt*w*w + am

##truncation(C0, d0, 0, w, af + 2*gamma -1)

print("numerator = ")
pprint(d0)
# Scale matrix
C0d =C0*d0

# Characterisctic polynomial terms
tr0 = nsimplify(collect(expand(simplify(C0d.trace())),w*dt), tolerance=1e-10, rational = True)
print(" tr(C0) = ")
pprint(tr0)

C0C0 = simplify(C0d*C0d)
tr20 = nsimplify(collect(expand(simplify(C0C0.trace())),w*dt), tolerance=1e-10, rational = True)
print(" tr(C0^2) = ")
pprint(tr20)

det0 = nsimplify(collect(expand(simplify(C0d.det())),w*dt), tolerance=1e-10, rational = True)
print("det(C^2) = ")
pprint(det0)

# Taylor series of analytical solution
lmdt = w*I*dt
dnp1 = 1+lmdt + (lmdt**2)/2 + (lmdt**3)/6 #+ (lmdt**4)/24
dn0 = 1
dnm1 = 1-lmdt + (lmdt**2)/2 - (lmdt**3)/6 #+ (lmdt**4)/24
dnm2 = 1-2*lmdt + 2*lmdt**2 -  8*(lmdt**3)/6 #+ 16*(lmdt**4)/24

# Characterisctic polynomial correct for scaling of matrix
tau = dnp1*d0*d0*d0 - (tr0*dn0*d0*d0) + (((tr0**2 - tr20)/2)*dnm1*d0) - det0*dnm2

print("Truncation error")
tau_clean = collect(expand(simplify(tau+O(dt**4))), dt)
pprint(tau_clean )

print("2nd order requirement")
am2 = af + 2*gamma -1
pprint(am2)
print("Check truncation error")
tau2 = collect(expand(simplify(tau_clean.subs({am:am2})+O(dt**4))), dt)
pprint(tau2 )

print("-------------------" )
print("  2nd order: PC - Verify")
print("-------------------" )
C2 = simplify(C0.subs({am:am2}))
print("C2 = ")
pprint(C2)
d2 = af*gamma*gamma*dt*dt*w*w  + af +2*gamma - 1
print("numerator = ")
pprint(d2)


#truncation(C2, d2, 0, w)

# Scale matrix
C2d =C2*d2

# Characterisctic polynomial terms
tr2 = simplify(collect(expand(simplify(C2d.trace())),w*dt))
print("tr(C2) = ")
pprint(tr2)

C2C2 = simplify(C2d*C2d)
tr22 = simplify(collect(expand(simplify(C2C2.trace())),w*dt))
print(" tr(C2^2) = ")
pprint(tr22)

det2 = simplify(collect(expand(simplify(C2d.det())),w*dt))
print("det(C2) = ")
pprint(det2)

# Taylor series of analytical solution
lmdt = w*I*dt

dnp1 = 1+lmdt + (lmdt**2)/2 + (lmdt**3)/6 #+ (lmdt**4)/24
dn0 = 1
dnm1 = 1-lmdt + (lmdt**2)/2 - (lmdt**3)/6 #+ (lmdt**4)/24
dnm2 = 1-2*lmdt + 2*lmdt**2 -  8*(lmdt**3)/6 #+ 16*(lmdt**4)/24

# Characterisctic polynomial correct for scaling of matrix
tau = dnp1*d2*d2*d2 - (tr2*dn0*d2*d2) + (((tr2**2 - tr22)/2)*dnm1*d2) - det2*dnm2

print("Truncation error")
tau_clean = collect(expand(simplify(tau+O(dt**4))), w*dt)
pprint(tau_clean )


print("-------------------" )
print("  2nd order: Pure diffusion")
print("-------------------" )
C0 = simplify(C.subs({w:0}))
print("C0 = ")
pprint(C0)

d0 = 2*av*gamma*dt*xi + am

print("numerator = ")
pprint(d0)
# Scale matrix
C0d =C0*d0

# Characterisctic polynomial terms
tr0 = nsimplify(collect(expand(simplify(C0d.trace())),xi*dt), tolerance=1e-10, rational = True)
print(" tr(C0) = ")
pprint(tr0)

C0C0 = simplify(C0d*C0d)
tr20 = nsimplify(collect(expand(simplify(C0C0.trace())),xi*dt), tolerance=1e-10, rational = True)
print(" tr(C0^2) = ")
pprint(tr20)

det0 = nsimplify(collect(expand(simplify(C0d.det())),xi*dt), tolerance=1e-10, rational = True)
print("det(C^2) = ")
pprint(det0)

# Taylor series of analytical solution
lmdt = -2*xi*dt
dnp1 = 1+lmdt + (lmdt**2)/2 + (lmdt**3)/6 #+ (lmdt**4)/24
dn0 = 1
dnm1 = 1-lmdt + (lmdt**2)/2 - (lmdt**3)/6 #+ (lmdt**4)/24
dnm2 = 1-2*lmdt + 2*lmdt**2 -  8*(lmdt**3)/6 #+ 16*(lmdt**4)/24

# Characterisctic polynomial correct for scaling of matrix
tau = dnp1*d0*d0*d0 - (tr0*dn0*d0*d0) + (((tr0**2 - tr20)/2)*dnm1*d0) - det0*dnm2

print("Truncation error")
tau_clean = collect(expand(simplify(tau+O(dt**4))), dt)
pprint(tau_clean )

print("2nd order requirement")
am2 = af + 2*gamma -1
pprint(am2)
print("Check truncation error")
tau2 = collect(expand(simplify(tau_clean.subs({am:am2})+O(dt**4))), dt)
pprint(tau2 )

print("2nd order requirement")
am2 = av + gamma -1/2
pprint(am2)
print("Check truncation error")
tau2 = collect(expand(simplify(tau_clean.subs({am:am2})+O(dt**4))), dt)
pprint(tau2 )



print("-------------------" )
print("  2nd order: Verify")
print("-------------------" )
av2 = af + gamma -1/2
am2 = af + 2*gamma -1
Ctmp = simplify(C.subs({am:am2, av:av2}))
C2=simplify(Ctmp.subs({af:1/(1+rho), gamma:1/(1+rho)}))

print("C2 = ")
pprint(C2)

d2 = af*gamma*gamma*dt*dt*w*w + 2**dt*gamma*xi*av2 + af +2*gamma - 1
d2 =dt*dt*w*w - xi*dt*(rho - 3)*(rho+1) - (rho+1)**3 + 3*(rho+1)**2
print("numerator = ")
pprint(d2)

#truncation(C2.subs({xi:0}), d2.subs({xi:0}), 0, w)
#truncation(C2.subs({w:0}), d2.subs({w:0}), xi,0)

#truncation(C2, d2, xi, w)



C2=C2.subs({rho:3/4})
d2=d2.subs({rho:3/4})

# Scale matrix
C2d =C2*d2

# Characterisctic polynomial terms
tr2 = simplify(collect(expand(simplify(C2d.trace())),dt))
print("tr(C2) = ")
#pprint(tr2)

C2C2 = simplify(C2d*C2d)
tr22 = simplify(collect(expand(simplify(C2C2.trace())),dt))
print(" tr(C2^2) = ")
#pprint(tr22)

det2 = simplify(collect(expand(simplify(C2d.det())),dt))
print("det(C2) = ")
#pprint(det2)

# Taylor series of analytical solution
lmdt=(-xi + sqrt(xi**2 - w**2))*dt

dnp1 = 1+lmdt + (lmdt**2)/2 + (lmdt**3)/6 #+ (lmdt**4)/24
dn0 = 1
dnm1 = 1-lmdt + (lmdt**2)/2 - (lmdt**3)/6 #+ (lmdt**4)/24
dnm2 = 1-2*lmdt + 2*lmdt**2 -  8*(lmdt**3)/6 #+ 16*(lmdt**4)/24

# Characterisctic polynomial correct for scaling of matrix
tau = dnp1*d2*d2*d2 - (tr2*dn0*d2*d2) + (((tr2**2 - tr22)/2)*dnm1*d2) - det2*dnm2+O(dt**4)

print("Truncation error")
tau_clean = collect(expand(simplify(tau)), dt)
#pprint(tau_clean)
pprint(nsimplify(tau_clean, tolerance=1e-10, rational=True))
exit()




tr = simplify(Cd.trace())
print("tr = ")
#pprint(collect(expand(simplify(tr)),{w*w*dt*dt, xi*w*dt}))
trn = collect(expand(nsimplify(tr,tolerance=1e-10, rational=True)),{w*w*dt*dt, xi*w*dt})
pprint(trn)

#pprint(collect(expand(simplify(d*tr)),dt))

CC = simplify(Cd*Cd)
tr2 = simplify(CC.trace())
print("tr^2 - tr2 = ")

#pprint(collect(expand(simplify((tr**2 - tr2))),{w*w*dt*dt, xi*w*dt}))
#pprint(simplify(collect(expand(simplify(tr**2 - tr2)),{w*w*dt*dt, xi*w*dt})))
print("tr^2 - tr2 =   2-->")
tr2n = collect(expand(simplify((tr**2 - tr2))),{w*w*dt*dt, xi*w*dt})
pprint(tr2n)


##pprint(collect(expand(simplify(d*d*(tr**2 - tr2))),dt))

det = simplify(Cd.det())
print("det = ")
#pprint(collect(expand(simplify(det)),{w*w*dt*dt, xi*w*dt}))
#pprint(simplify(collect(expand(simplify(det)),{w*w*dt*dt, xi*w*dt})))
detn = simplify(collect(expand(simplify(det)),{w*w*dt*dt, xi*w*dt}))
pprint(detn)
#pprint(collect(expand(simplify(d*det)),dt))

print
print("Latex: char poly")
print
print_latex(collect(expand(simplify(d*tr)),{w*w*dt*dt, xi*w*dt}))
print_latex(collect(expand(simplify(d*(tr**2 - tr2))),{w*w*dt*dt, xi*w*dt}))
print_latex(collect(expand(simplify(d*det)),{w*w*dt*dt, xi*w*dt}))


lmdt=(w*xi + w*I*sqrt(1-xi**2))*dt
lmdt=(-w*xi + w*I*sqrt(1 - xi**2))*dt
pprint(lmdt)

dnp1 = 1+lmdt + (lmdt**2)/2 + (lmdt**3)/6 #+ (lmdt**4)/24
dn0 = 1
dnm1 = 1-lmdt + (lmdt**2)/2 - (lmdt**3)/6 #+ (lmdt**4)/24
dnm2 = 1-2*lmdt + 2*lmdt**2 -  8*(lmdt**3)/6 #+ 16*(lmdt**4)/24


bla = dnp1 - (trn*dn0/d) + ((tr2n/(2*d*d))*dnm1) - (detn/(d*d*d))*dnm2

print("eq expand")
pprint(collect(expand(simplify(bla*d*d*d)),{w*w*dt*dt, xi*w*dt}))


print("eq expand reduced ")
lmdt_red = lmdt.subs({xi:0})
bla_red = bla.subs({xi:0})
d0 = d.subs({xi:0})
#print("1")
#pprint(collect(expand(simplify(bla_red)),w*dt))
print("tau")
pprint(collect(expand(simplify(bla_red*d0*d0*d0)),w*dt))

print("eq expand reduced ")
lmdt_red = lmdt.subs({am:af +gamma - 1/2})
bla_red = bla.subs({am:af +gamma - 1/2})
d0 = d.subs({am:af +gamma - 1/2})
#print("1")
#pprint(collect(expand(simplify(bla_red)),w*dt))
print("tau")
pprint(collect(expand(simplify(bla_red*d0*d0*d0)),w*dt))
pprint(collect(expand(nsimplify(bla_red*d0*d0*d0,tolerance=1e-10, rational=True)),w*dt))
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




