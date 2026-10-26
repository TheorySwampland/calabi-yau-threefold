# First-jet control and normal-cone obstruction for ordinary residue contact

Date: 2026-10-27. Status: a sufficient first-jet criterion for ordinary-flop compensation when the exceptional restriction is reduced, together with two proved local families excluding either direction of a general normal-cone comparison. These deductions await independent mathematical review. Arbitrary ordinary compensation is proved separately by the [reflexive surface-charge theorem](general-reflexive-flop-discriminant.md); the present note records the jet criterion and the obstructions to a normal-cone shortcut.

## Result

Consider an ordinary Atiyah flop between smooth Calabi–Yau threefolds, with common blow-up

\[
p:W\longrightarrow X,\qquad q:W\longrightarrow X^+,
\qquad Q\simeq\mathbf P^1\times\mathbf P^1,
\qquad N_{Q/W}=\mathcal O_Q(-1,-1).
\]

Let \(E\) be a reduced divisor, let \(\widetilde E\) be its common strict transform, and put

\[
a=\operatorname{mult}_C E,\qquad b=\operatorname{mult}_{C^+}E^+,
\qquad EC=b-a.
\tag{1}
\]

Assume \(a,b>0\) and that

\[
D=\widetilde E|_Q\in|\mathcal O_Q(b,a)|
\tag{2}
\]

is reduced. The ordering in (2) uses the first factor for the old center: restricting \(p^*E=\widetilde E+aQ\) gives \(\mathcal O_Q(b-a,0)=\mathcal O_Q(D)\otimes\mathcal O_Q(-a,-a)\).

Write the intrinsic residue cycles as

\[
Z_E=z_-[C]+Z_{\mathrm{rem}},\qquad
Z_{E^+}=z_+[C^+]+Z_{\mathrm{rem}}^{\mathrm{str}},
\qquad m=Q\cdot\widetilde Z_{\mathrm{rem}}.
\tag{3}
\]

The [central residue note](general-central-residue-compensation.md) identifies each generic coefficient with the absolute Jacobian length; in particular differentiation along a residue curve is retained. The full ordinary-flop transport formula is

\[
\Theta_EP-\Theta_{E^+}P^+=\delta\kappa,
\qquad
\kappa=2-\frac23(b-a)^2+z_-+z_+-m,
\qquad PC=-\delta<0,
\tag{4}
\]

where \(\Theta_E=c_2(X)+2E^2/3-Z_E\). The contact term follows directly from \(p^*P=q^*P^++\delta Q\): pairing with \(\widetilde Z_{\mathrm{rem}}\) gives \(P^+Z_{\mathrm{rem}}^{\mathrm{str}}=PZ_{\mathrm{rem}}-\delta m\).

There is an intrinsic normal-derivative map

\[
\nu:N_{Q/W}|_D\longrightarrow\mathcal T_D^1,
\qquad
\mathcal T_D^1=\mathcal Ext^1_{\mathcal O_D}(\Omega_D^1,\mathcal O_D).
\tag{5}
\]

Define \(\tau_1=\ell(\operatorname{coker}\nu)\), and set

\[
q(1)=0,\qquad
q(r)=\left\lceil\frac{2r^2-r-4}{3}\right\rceil\quad(r\ge2).
\tag{6}
\]

Then

\[
\boxed{m\le\tau_1,\qquad
\kappa\ge2-\frac23(b-a)^2+q(a)+q(b)-\tau_1.}
\tag{7}
\]

Thus nonnegativity of the last expression is a sufficient compensation criterion. If it is positive, the step has strictly positive cost. This is an upper bound for full residue contact using the first normal jet, not an assertion that the first jet determines that contact.

## The saturated Jacobian section counts full contact

Near a point of \(Q\), choose smooth coordinates \((t,s,r)\), with \(Q=(r=0)\), and a local equation

\[
F=f_0(t,s)+r f_1(t,s)+r^2f_2(t,s)+\cdots
\tag{8}
\]

for \(\widetilde E\). Form

\[
I=(F,F_t,F_s,F_r),\qquad
A=I:r^\infty,\qquad
J_Q=(A+(r))/(r)\subset\mathcal O_Q.
\tag{9}
\]

These ideals glue: multiplying the defining equation by a unit preserves its Jacobian ideal, and a change of smooth coordinates changes the derivatives by an invertible matrix modulo the equation. Saturation is with respect to the exceptional Cartier divisor.

Outside \(Q\), the two blow-downs are isomorphisms. Consequently the one-dimensional cycle of \(\mathcal O_W/A\) is precisely \(\widetilde Z_{\mathrm{rem}}\); its generic lengths agree with the absolute Jacobian formula. This also shows why one may saturate the pullback of the old absolute Jacobian ideal in an explicit calculation: after inverting \(r\), it equals the Jacobian ideal of \(F\), and saturation retains exactly that localization.

There are two scheme-theoretic points in passing from this cycle to its section.

* The divisor \(\widetilde E\) is reduced, so its singular scheme has dimension at most one. Moreover, any point of its intersection with \(Q\) lies in \(\operatorname{Sing}D\), because the restrictions of \(F,F_t,F_s\) are \(f_0,(f_0)_t,(f_0)_s\). Since \(D\) is a reduced curve on a smooth surface, this singular set is finite.
* By construction \(A:r=A\). Hence \(r\) is a nonzerodivisor on \(\mathcal O_W/A\). At a point on \(Q\) where this module is nonzero, its dimension is at most one and its depth is at least one, so it is a Cohen–Macaulay module of dimension one. In particular saturation has removed every component or embedded point supported on \(Q\), and there is no residual zero-dimensional correction to the Cartier-section length.

For a one-dimensional Cohen–Macaulay module and a regular parameter \(r\), the length of its quotient by \(r\) is the intersection multiplicity of its one-dimensional cycle with \((r=0)\). Equivalently, the local Cartier-intersection formula has no \(\operatorname{Tor}_1\) term, since multiplication by \(r\) is injective. Applying this at every point of the finite section gives the exact identity

\[
\boxed{\ell(\mathcal O_Q/J_Q)=Q\cdot\widetilde Z_{\mathrm{rem}}=m.}
\tag{10}
\]

Thus (10) includes tangential contact, nonreduced generic residue multiplicity and several branches meeting the same point. Merely counting points of \(\operatorname{Sing}D\), or taking an unsaturated Jacobian section, would not justify the same equality.

## The intrinsic first-jet bound

The differential of \(F\) along \(D\) is a map

\[
dF:T_W|_D\longrightarrow\mathcal O_D(\widetilde E)
=\mathcal O_D(D).
\]

The image of \(T_Q|_D\) is the tangent Jacobian image of \(f_0\), whose cokernel is \(\mathcal T_D^1\). Therefore the composite to \(\mathcal T_D^1\) factors through

\[
T_W|_D/T_Q|_D=N_{Q/W}|_D,
\]

giving (5). Locally this is the normal derivative \(f_1\) modulo \((f_0,(f_0)_t,(f_0)_s)\). Different normal lifts differ by tangent vector fields, so the construction needs no global splitting of the normal sequence. The target includes the usual \(\mathcal O_D(D)\) twist; the displayed local ideal is obtained after trivializing it.

Since \(I\subset A\), reduction of (9) modulo \(r\) gives

\[
J_Q\supset
\bigl(f_0,(f_0)_t,(f_0)_s,f_1\bigr).
\tag{11}
\]

The quotient by the right-hand ideal has length \(\tau_1\). Equation (10) therefore proves \(m\le\tau_1\). The bounds \(z_-\ge q(a)\), \(z_+\ge q(b)\) are [the absolute central-multiplicity estimate](general-central-residue-compensation.md#a-generic-multiplicity-bound); substitution in (4) proves (7).

In particular, smooth \(D\) has \(\mathcal T_D^1=0\), hence \(m=0\). More generally, surjectivity of \(\nu\) excludes noncentral contact even if \(D\) is singular. In either case the contained-center cost is strictly positive by the central estimate for \(a,b>0\). The converse fails: higher normal terms can remove all noncentral contact while \(\tau_1>0\), as the second family below shows.

## A smooth normal cone with an unbounded decrease in cost

Work locally on the ordinary node

\[
V=\{uz=vw\}\subset\mathbf A^4.
\tag{12}
\]

Use the standard small-resolution charts

\[
(u,v,w,z)=(x,tx,y,ty)\quad\text{and}\quad(x,y,tx,ty).
\tag{13}
\]

For each integer \(n\ge2\), put \(a=b=2n+1\) and consider

\[
f^{(0)}=u^a+v^a+w^a+2z^a,
\qquad
f=f^{(0)}+(uz)^{n+1}.
\tag{14}
\]

The extra term has degree \(a+1\), so these equations have the same normal cone and the same restriction to the exceptional quadric. In Segre coordinates, write

\[
(u,v,w,z)=r(\xi X,\eta X,\xi Y,\eta Y).
\]

Their common exceptional curve is

\[
D=\left\{(\xi^a+\eta^a)X^a+(\xi^a+2\eta^a)Y^a=0\right\}.
\tag{15}
\]

This curve is smooth. The two coefficient forms \(A=\xi^a+\eta^a\) and \(B=\xi^a+2\eta^a\) have no common zero and each has only simple zeros on \(\mathbf P^1\). At a point with \(XY\ne0\), vanishing of the fiber differential on \(D\) would force both \(A=B=0\), which is impossible. At \(X=0\), equation (15) forces \(B=0\), whose base derivative is nonzero; the case \(Y=0\) uses \(A\) in the same way. This checks every point. Therefore both equations in (14) define reduced divisors near the exceptional locus and have \(m=0\).

At the generic point of either center, with \(K=\mathbf C(t)\), the perturbed equation is

\[
g=A(t)x^{2n+1}+B(t)y^{2n+1}+C(t)H,
\qquad H=x^{n+1}y^{n+1},
\tag{16}
\]

where \(A=1+t^{2n+1}\), \(B=1+2t^{2n+1}\), \(C=t^{n+1}\) are all nonzero in \(K\). The equality of the two chart expressions follows from the symmetry interchanging \(v,w\).

First check the absolute derivative. With \(a=2n+1\), Euler's relation is

\[
xg_x+yg_y=ag+CH.
\tag{17}
\]

Thus \(H\) lies in the Tjurina ideal \((g,g_x,g_y)\). The equations for \(xg_x\) and \(yg_y\) then put \(x^a,y^a\) in that ideal as well. Since \(g_t=A'x^a+B'y^a+C'H\), the absolute derivative adds no generator:

\[
(g,g_x,g_y,g_t)=(g,g_x,g_y).
\tag{18}
\]

To compute its colength, let \(M=K[[x,y]]/(g_x,g_y)\). After dividing by nonzero coefficients, its two relations are

\[
x^{2n}+\alpha x^ny^{n+1}=0,
\qquad
y^{2n}+\beta x^{n+1}y^n=0,
\qquad \alpha,\beta\in K^*.
\tag{19}
\]

Their initial forms \(x^{2n},y^{2n}\) are a regular sequence. The associated graded complete intersection is consequently

\[
\operatorname{gr}M=K[x,y]/(x^{2n},y^{2n}),
\qquad\ell M=4n^2.
\tag{20}
\]

For completeness, the initial-ideal assertion uses only the syzygy of these two relatively prime initial forms: any cancellation of the lowest terms in a linear combination of the relations is a multiple of \((y^{2n},-x^{2n})\); subtracting the corresponding Koszul relation raises its order. Iterating in the complete local ring shows that no further initial relation occurs. This proves (20), including the monomial basis with both exponents less than \(2n\).

Inside \(M\), the two substitutions from (19) give

\[
Hx^{n-1}=x^{2n}y^{n+1}
=-\alpha x^ny^{2n+2}
=\alpha\beta x^{2n+1}y^{n+2}
=\alpha\beta xy\,Hx^{n-1}.
\tag{21}
\]

The same calculation with \(x,y\) interchanged gives \((1-\alpha\beta xy)Hy^{n-1}=0\). Since \(1-\alpha\beta xy\) is a unit in \(M\),

\[
Hx^{n-1}=Hy^{n-1}=0.
\tag{22}
\]

Hence the ideal \((H)\subset M\) is spanned by \(Hx^iy^j\), \(0\le i,j\le n-2\). These \((n-1)^2\) elements are linearly independent: their exponents lie between \(n+1\) and \(2n-1\), so their lowest-degree parts are distinct surviving monomials of (20); taking the least degree in any putative relation rules it out. Thus

\[
\ell(H)=(n-1)^2.
\tag{23}
\]

In \(M\), (17) identifies \((g)=(H)\). Combining (18), (20) and (23) therefore gives the exact absolute residue coefficients

\[
z_-=z_+=4n^2-(n-1)^2=3n^2+2n-1.
\tag{24}
\]

For the homogeneous equation \(f^{(0)}\), the transverse gradients generate \((x^{2n},y^{2n})\), and its base derivative is already in that ideal. Its two central coefficients are therefore \(4n^2\). With \(a=b\) and \(m=0\) in both cases, the cost comparison is

\[
\boxed{
\kappa(f^{(0)})=8n^2+2,
\qquad \kappa(f)=6n^2+4n,
\qquad \kappa(f^{(0)})-\kappa(f)=2(n-1)^2.
}
\tag{25}
\]

The decrease is unbounded despite smooth exceptional restriction and zero noncentral contact. In particular a universal inequality \(\kappa_{\mathrm{actual}}\ge\kappa_{\mathrm{cone}}\) is false. Every cost in (25) is positive, so this family does not contradict compensation.

## Fixed exceptional restriction with arbitrarily late contact removal

Continue on (12), now with

\[
f^{(0)}=vw,
\qquad
f_N=vw+u^{N+2}+v^{N+2}+w^{N+2}+z^{N+2},
\qquad N\ge1.
\tag{26}
\]

All these equations have \(a=b=2\) and the same reduced exceptional restriction

\[
D=\{\xi\eta XY=0\},
\tag{27}
\]

the union of four coordinate fibers of the two rulings. There are four ordinary nodes, each of Tjurina length one; hence \(\tau_D=\ell\mathcal T_D^1=4\).

For the homogeneous equation, either small-resolution chart gives \(txy\). Its central residue coefficient is one. On \(W\), the strict equation is independent of the normal coordinate \(r\); near each node of (27), it is a unit times \(ts\). Its saturated Jacobian curve is \((t,s)\), meeting \(Q\) once. The four nodes give

\[
(z_-,z_+,m,\kappa)(f^{(0)})=(1,1,4,0).
\tag{28}
\]

Put \(d=N+2\). In each natural affine cone chart, the strict transform of \(f_N\) has the form

\[
F_N=F_0+r^N H,
\qquad
H=(\xi^d+\eta^d)(X^d+Y^d)
\tag{29}
\]

after the appropriate projective-coordinate trivializations. In particular \(H\) is independent of \(r\) and is nonzero at all four nodes of \(D\).

The noncentral contact vanishes for every \(N\ge1\). Indeed,

\[
(F_N)_r=Nr^{N-1}H
\]

puts \(H\) in the \(r\)-saturated Jacobian ideal. Modulo \(r\), that ideal also contains \(F_0,(F_0)_t,(F_0)_s\). Away from the four nodes one of the latter tangent derivatives is a unit; at a node \(H\) is a unit. The saturated section is therefore empty on all of \(Q\), proving \(m=0\) by (10). Equivalently, an off-quadric singular curve approaching \(Q\) would force both a singular point of \(D\) and \(H=0\) there, which is impossible.

At the generic point of either center, the equation is

\[
txy+(1+t^d)(x^d+y^d),\qquad d\ge3.
\tag{30}
\]

Its transverse quadratic term is the nondegenerate node \(txy\). The transverse gradients have linearly independent linear terms, so their completed local ideal is \((x,y)\). The equation and its base derivative vanish at the origin and add no constant. Thus both absolute central lengths remain one, and

\[
\boxed{(z_-,z_+,m,\kappa)(f_N)=(1,1,0,4)
\qquad\text{for every }N\ge1.}
\tag{31}
\]

For \(N=1\), the normal derivative is nonzero at every node and \(\tau_1=0\). For \(N\ge2\), the first normal derivative vanishes, so \(\tau_1=\tau_D=4\), even though \(m=0\). The isolated singularities of \(\widetilde E\) on \(Q\) in the latter case do not contribute to the noncentral residue cycle; saturation is essential to this distinction.

Given any prescribed finite normal-jet order \(j\), choose \(N>j\). Then \(F_N\equiv F_0\pmod{\mathcal I_Q^{j+1}}\) in every chart, while (28) and (31) have different contact and different cost. Consequently no fixed finite jet order determines \(m\) or \(\kappa\) throughout this class, even with \(D\), \(a=b=2\) and \(\tau_D=4\) fixed. This does not claim that each individual germ lacks some finite determination bound.

The same family excludes the reverse universal comparison \(\kappa_{\mathrm{actual}}\le\kappa_{\mathrm{cone}}\). Together, (25) and (31) show that a general compensation proof cannot obtain its conclusion solely from either sign of comparison with the normal cone. All displayed costs remain nonnegative. These are local reduced-divisor examples on the ordinary flop; no global projective exceptional-divisor realization is asserted or needed for the local obstructions.

## Exact calculation

The standalone [Macaulay2 script](ordinary-residue-contact.m2) computes the absolute generic central lengths and the full saturated contact on all four affine charts of \(Q\). Run it from the repository root with

```sh
M2 --script research/calabi-yau-threefold-deformation-finiteness/work/ordinary-residue-contact.m2
```

It asserts the following values, in the order \((z_-,z_+,m,\kappa)\):

| Equation | Exact tuple |
| --- | --- |
| Smooth cone, \(n=2\) | \((16,16,0,34)\) |
| Perturbed smooth cone, \(n=2\) | \((15,15,0,32)\) |
| Smooth cone, \(n=3\) | \((36,36,0,74)\) |
| Perturbed smooth cone, \(n=3\) | \((32,32,0,66)\) |
| Four-fiber cone | \((1,1,4,0)\) |
| Four-fiber perturbation, \(N=1\) | \((1,1,0,4)\) |
| Four-fiber perturbation, \(N=4\) | \((1,1,0,4)\) |

The script differentiates in the center coordinate before extending scalars to its rational function field. It extracts the generic-origin primary length, rather than including other isolated affine singularities. For contact, it saturates by the exceptional parameter before taking the quadric section; the four-chart partition retains full local lengths at chart boundaries. The all-parameter arguments above are proofs; these exact cases are a reproducible computational supplement.

## Remaining requirement

The first-jet criterion can certify individual contained-center steps, and smooth exceptional restriction is a useful sufficient case. General reduced \(D\) can have a first-jet cokernel too large for (7), while higher terms can change central residue and noncentral contact in opposite directions. The separate [reflexive surface-charge theorem](general-reflexive-flop-discriminant.md) supplies a complete ordinary mechanism without either normal-cone comparison. The [SNC theorem](general-snc-contact-compensation.md) retains its sharper zero-step classification. The examples here show why those proofs must control the actual sheaf or actual contact, and why no fixed normal-jet order determines the cost throughout this class.
