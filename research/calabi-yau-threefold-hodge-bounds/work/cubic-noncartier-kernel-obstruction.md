# A non-Cartier kernel on a normal cubic target

Date: 2026-10-25. Status: new target-side obstruction, pending separate mathematical review. An explicit normal rational $(2,3)$ threefold in a smooth quadric has exactly two planes, rigid effective plane combinations, and a negative-semidefinite plane-section matrix with a positive kernel. The kernel is generically not $\mathbf Q$-Cartier, and none of its positive reflexive powers supplies a pencil. Thus global planes, bounded degree, finite plane locus, and plane-cone rigidity do not by themselves fill the Cartier gap in the preceding boundary theorem. No Calabi–Yau source realizing this target is constructed.

## Target

In $\mathbf P^5$ with coordinates $x_0,x_1,x_2,y_0,y_1,y_2$, set

$$
Q=x_0y_0+x_1y_1+x_2y_2,
\qquad
F=x_0y_1^2+x_2^2y_0+y_0^2y_2+y_1y_2^2,
\qquad T=V(Q,F).
\tag{1}
$$

The quadric is smooth. The threefold contains

$$
\Pi_+=V(y_0,y_1,y_2),\qquad
\Pi_-=V(x_2,y_0,y_1),
\tag{2}
$$

whose common line is

$$
\Gamma=V(x_2,y_0,y_1,y_2).
$$

The exact Jacobian calculation recorded below gives

$$
\sqrt{(Q,F)+I_2\!\left(\operatorname{Jac}(Q,F)\right)}
=(x_2,y_0,y_1,y_2).
\tag{3}
$$

Thus $T$ is smooth away from $\Gamma$. It is a complete intersection, hence Cohen–Macaulay, and is regular in codimension one. It is consequently normal. The complete-intersection Koszul sequence gives $H^0(T,\mathcal O_T)=\mathbf C$, so it is connected and therefore integral. Its degree is six and $K_T\sim-h$.

It is rational. On $y_1=1$, the free coordinates $x_2,y_0,y_2$ determine

$$
x_0=-x_2^2y_0-y_0^2y_2-y_2^2,
\qquad x_1=-x_0y_0-x_2y_2.
$$

The plane calculation below shows that the two planes in (2) are all its geometric planes. In particular this is a normal uniruled target with a finite plane locus.

## Generic transverse resolution

Work on $x_0=1$, and write

$$
t=x_1,\quad z=x_2,\quad u=y_1,\quad v=y_2,
\qquad y_0=-tu-zv.
$$

The hypersurface equation on the quadric becomes

$$
f=u^2-tz^2u-z^3v+t^2u^2v+2tzuv^2+z^2v^3+uv^2.
\tag{4}
$$

At a general point of $\Gamma$, give $(u,z,v)$ weights $(2,1,1)$. The weight-four leading equation is

$$
u^2+u(-tz^2+v^2)-z^3v=0.
\tag{5}
$$

Its weighted projective curve

$$
E_t\subset\mathbf P(2,1,1)
$$

is smooth for general $t$. It avoids the singular point of the weighted projective plane. The weighted blow-up is therefore smooth along its exceptional curve and resolves the transverse surface germ there. The exceptional curve is elliptic, with

$$
E_t^2=-2,\qquad
\mathcal O_{E_t}(-E_t)=L_t:=\mathcal O_{E_t}(1),\qquad\deg L_t=2.
\tag{6}
$$

This is the simple elliptic $\widetilde E_7$ resolution, with discrepancy $-1$. These facts also follow directly from adjunction on the weighted blow-up: the exceptional normal bundle is $\mathcal O_{E_t}(-1)$ and the weighted hypersurface discrepancy is $2+1+1-1-4=-1$.

A general projective hyperplane section $S$ of $T$ meets $\Gamma$ once, at a general parameter $t$. It is smooth elsewhere by Bertini. Its local transverse weighted leading equation is still (5): replacing $t$ by its hyperplane expression only adds higher-weight terms. Write

$$
\beta:\widetilde S\to S
$$

for this resolution and $E$ for its sole exceptional curve. The strict transforms $A_+,A_-$ of the lines $C_\pm=S\cap\Pi_\pm$ meet $E$ transversely at the distinct points

$$
p_+=(u:z:v)=(0:1:0),\qquad
p_-=(0:0:1).
\tag{7}
$$

They do not meet each other. Since $K_{\widetilde S}=-E$, adjunction gives $A_\pm^2=-1$. Hence

$$
\beta^*_{\rm num}C_\pm=A_\pm+\tfrac12E,
\qquad
M=\begin{pmatrix}-1/2&1/2\\1/2&-1/2\end{pmatrix}.
\tag{8}
$$

The positive primitive kernel is $(1,1)$. Its numerical pullback is the integral divisor

$$
D:=\beta^*_{\rm num}(C_++C_-)=A_++A_-+E,
\qquad D^2=0.
\tag{9}
$$

It is nef: its intersection with each of its three components is zero, and its intersection with any other integral curve is nonnegative.

## The local obstruction is nontorsion

The restriction of (9) to $E_t$ is

$$
\mathcal O_{E_t}(D)
=\mathcal O_{E_t}(p_++p_-)\otimes L_t^{-1}.
\tag{10}
$$

The two points have different images under the degree-two map $(z:v):E_t\to\mathbf P^1$ defined by $L_t$. Thus their sum is not a member of $|L_t|$, and (10) is nontrivial. The following explicit calculation strengthens this to generic nontorsion.

On (5), set

$$
X=\frac{zv}{u},\qquad Y=\frac{v^2}{u}.
$$

The resulting Weierstrass model is

$$
Y^2+Y=X^3+tX^2.
\tag{11}
$$

Take $p_-$ as origin. The second point $p_+'=(u:z:v)=(t:1:0)$ over $(z:v)=(1:0)$ becomes $P=(0,0)$. Since $L_t\sim p_++p_+'$, the class in (10) is

$$
[p_- -p_+']=-P.
\tag{12}
$$

At $t=1$, the discriminant of (11) is $-43$. Direct counts give six points over $\mathbf F_3$ and ten over $\mathbf F_5$. Good reduction at these two primes forces rational torsion order to divide two: use injectivity of prime-to-characteristic torsion at each prime. But $P=(0,0)$ differs from $-P=(0,-1)$, so it is not a two-torsion point. Therefore $P$ has infinite order at $t=1$, hence over $\mathbf C(t)$ and for very general complex $t$. For the last statement, each equation $nP=0$ has a proper algebraic zero locus on the parameter line, and there are only countably many $n$.

If a positive multiple of $C_++C_-$ were Cartier near the singular point, its ordinary pullback would equal the numerical pullback $mD$ and would restrict trivially to the contracted elliptic curve. Equations (10)–(12) forbid this at very general $t$. Thus

$$
\boxed{C_++C_-\text{ is not }\mathbf Q\text{-Cartier for very general }S.}
\tag{13}
$$

In particular no uniform Cartier-index argument can be deduced from this fixed numerical matrix.

## Every kernel power remains rigid

The resolution has $q(\widetilde S)=0$. Indeed, $S$ is a normal $(2,3)$ complete intersection, so $\chi(\mathcal O_S)=2$. A simple elliptic singularity has geometric genus one, giving $\chi(\mathcal O_{\widetilde S})=1$. Here that local genus also follows by formal functions from $E$ elliptic and $\deg\mathcal O_E(-E)=2$: the positive conormal powers have zero $H^1$, leaving only $H^1(\mathcal O_E)$ of dimension one. Since $K_{\widetilde S}=-E$, its geometric genus is zero. Therefore its irregularity is zero.

Suppose $h^0(\widetilde S,\mathcal O(mD))\ge2$ for some positive $m$. Remove the fixed part and write $mD=M_0+Z$, where $M_0$ is a nonzero moving divisor. Nefness and $(mD)^2=0$ give $DM_0=0$. Hodge index and movability give $M_0^2=0$, and the numerical class of $M_0$ is a positive rational multiple of $D$. The moving system has no base point, since two general members have intersection zero. Thus $M_0$ is semiample.

On a smooth projective surface with $q=0$, a numerically trivial line bundle is torsion. After clearing rational proportionality and this torsion, a positive multiple of $D$ is linearly equivalent to a positive multiple of $M_0$. Hence $D$ would be semiample. Since $DE=0$, this would make $\mathcal O_E(D)$ torsion, contradicting (12). Consequently

$$
h^0(\widetilde S,\mathcal O(mD))=1\qquad(m\ge1).
\tag{14}
$$

For a rational function $g$, effectivity and principal-divisor compatibility of Mumford pullback give

$$
\operatorname{div}_S(g)+m(C_++C_-)\ge0
\quad\Longleftrightarrow\quad
\operatorname{div}_{\widetilde S}(g)+mD\ge0.
$$

The forward implication uses effectivity of numerical pullback, and the converse follows by pushforward. Here $D$ is integral, so this identifies the rational-section spaces of the reflexive sheaf $\mathcal O_S(m(C_++C_-))$ and the line bundle $\mathcal O_{\widetilde S}(mD)$; it does not assume Cartier descent. Therefore

$$
\boxed{h^0(S,\mathcal O_S(m(C_++C_-)))=1\qquad(m\ge1).}
\tag{15}
$$

There is also plane-cone rigidity on the threefold itself:

$$
\boxed{h^0(T,\mathcal O_T(a\Pi_++b\Pi_-))=1
\quad\text{for all integers }a,b\ge0.}
\tag{16}
$$

Otherwise a nonconstant rational function with those pole bounds would restrict nonconstantly to a very general hyperplane section. Its poles there are bounded by $m(C_++C_-)$ with $m=\max(a,b)$, contradicting (15). A nonconstant rational function on an integral threefold is nonconstant on a general hyperplane section, since that section dominates the function's one-dimensional image.

Thus even the full plane-cone rigidity required of minimum-selector targets is present in this target-side model.

## Exact symbolic certificate

The following Macaulay2 calculation was run over $\mathbf Q$. The first radical equality is geometric after extension to $\mathbf C$, because its right side is a coordinate linear ideal. Together with the complete-intersection argument above it proves normality and integrality.

```m2
R = QQ[x0,x1,x2,y0,y1,y2];
q = x0*y0+x1*y1+x2*y2;
f = x0*y1^2+x2^2*y0+y0^2*y2+y1*y2^2;
I = ideal(q,f);
radical(I + minors(2,jacobian I))
-- ideal(y2,y1,y0,x2)
```

For the plane count, identify $Q^4$ with the Plücker quadric. Planes of the first family have coordinates $p\wedge z$, with $p=(a,b,c,d)$. Complementary Plücker coordinates interchange $x_i$ and $y_i$ and give the second family. The vanishing of every coefficient in $z$ is exactly the condition that the plane lie in $T$.

```m2
S = QQ[a,b,c,d]; R = S[z0,z1,z2,z3];
x0 = a*z1-b*z0; x1 = a*z2-c*z0; x2 = a*z3-d*z0;
y0 = c*z3-d*z2; y1 = d*z1-b*z3; y2 = b*z2-c*z1;
f = x0*y1^2+x2^2*y0+y0^2*y2+y1*y2^2;
fdual = y0*x1^2+y2^2*x0+x0^2*x2+x1*x2^2;
IA = saturate(sub(ideal flatten entries(last coefficients f),S),
               ideal(a,b,c,d));
IB = saturate(sub(ideal flatten entries(last coefficients fdual),S),
               ideal(a,b,c,d));
radical IA -- ideal(b,c,d)
radical IB -- ideal(c,b,a)
```

The two schemes have lengths two and three respectively, but each has one reduced geometric point. These are precisely the two planes in (2). The nonreduced plane-scheme lengths are not used in the argument.

## Consequence for the research route

The [Cartier-kernel pencil theorem](plane-kernel-rational-pencil-bound.md) remains valid in its stated scope. The present construction shows that neither replacing Cartier by numerical Cartier nor applying reflexive Riemann–Roch without its local defect can close every normal cubic target: the same fixed bounded target has the non-torsion obstruction (12), and (15) rules out a pencil at every kernel multiple.

A source-specific argument is still available in principle. This note supplies no smooth Calabi–Yau cover, no actual rank-six relation from a minimum selector, and no signed norm boundary with unbounded negative coefficients. Its conclusion is narrower and precise: target degree, rationality, normality, two global planes, and full plane-cone rigidity do not alone force the required Cartier kernel or kernel pencil.

The subsequent [elliptic-height norm theorem](elliptic-plane-height-norm-bound.md) supplies one such source argument for this fixed target. Its exceptional elliptic surface is rational, so the nontorsion class (12) has positive Mordell–Weil height. The actual signed norm relation, with bounded negative remainder away from the two planes, would produce effective divisors of degree growing only linearly in their common plane coefficient. Restriction to the exceptional elliptic surface would have bounded fibre degree but quadratically growing height, which bounds that coefficient. Thus this target's actual negative-plane norm sector is bounded under the stated source hypotheses. The kernel remains non-$\mathbf Q$-Cartier and has no reflexive pencil; the height argument does not change (13)–(16) or construct a Calabi–Yau source.

The [source-cost theorem](nonisotrivial-elliptic-source-cost.md) gives a necessary condition for an actual realization of this varying elliptic family: it must use either a positive base curve with transverse parameter-ideal length at least four, or a nonrational graph curve over a closed source point. At most two source curve centres of the first kind fit the residual budget. A general local point-ideal construction shows that the second alternative cannot be excluded from source smoothness or the number of generators alone.
