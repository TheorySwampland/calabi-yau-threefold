# Minimal current and essential set obstruction

Status: batch33 exploration. The deductions below are complete arguments pending independent review. They do not prove an endpoint bound on the Lorentz radical.

Two obstructions sharpen the nonharmonic current route:

1. A nonrigid pseudoeffective class contains a continuum of linearly independent positive currents, all with minimal singularities. In the accepted endpoint with \(r\geq4\), this applies to every interior class, and all these currents have zero Lelong numbers.
2. On a simply connected compact Kähler manifold, a rational square-zero class with two smooth semipositive representatives becomes semiample if Koike's essential set is contained in a proper analytic subset. At the noneffective endpoint, that essential set must therefore be Zariski dense.

The first statement shows that minimal singularities do not remove the compatibility obstruction. The second identifies an arithmetic route to a genuine fibration and the precise kind of nonalgebraic set that can prevent it. No harmonic semipositivity is assumed.

Batch-thirty-four update: [the Levi-level period theorem](levi-level-period-and-flat-holonomy.md) shows, under the same extra smooth-representative hypothesis, that both complementary sides cannot have vanishing first real cohomology or finite compatible holonomy at a noneffective endpoint.

## Setting

The endpoint supplies a smooth simply connected projective crepant source \(X\), a canonical model \(g\colon X\to Y\), and the pulled-back rational subspace

\[
W=\mathbb RD\oplus R,\qquad
AB=Q(A,B)D^2,\qquad Q(D,D)=1,
\]

where \(Q\) has signature \((1,r)\). The nef cone in \(W\) is the future Lorentz cone \(C\); its interior classes have numerical dimension two, and its nonzero boundary classes have square zero.

The accepted input used here is:

* For \(r\geq4\), rational null rays are dense in \(\partial C\).
* No nonzero rational class of \(C\) is effective.
* Every positive current in a rational null class has zero Lelong numbers.
* The finite-compatibility obstruction proved in batch30 implies that every interior class is nonrigid when \(r\geq4\).

Here rigidity means uniqueness of the closed positive \((1,1)\)-current in the class. The argument does not revisit these inputs.

For a smooth real closed \((1,1)\)-form \(\theta\), write

\[
\mathcal P(\theta)=
\{\theta+dd^cu:u\in\operatorname{PSH}(X,\theta)\}.
\]

The normalization of \(d^c\) is fixed throughout and positive constants in divisor currents are absorbed into their coefficients. Potentials differing by a constant define the same current.

## Multiplicity within minimal singularities

**Proposition 1.** Let \(X\) be a connected compact Kähler manifold and let \(\alpha\neq0\) be a pseudoeffective class. If \(\mathcal P(\alpha)\) has at least two elements, it contains a family \((T_s)_{s\in\mathbb R}\) whose every finite subfamily is linearly independent. All \(T_s\) can be chosen with minimal singularities.

### Two distinct minimal representatives

Fix a potential \(u\) with minimal singularities and another positive-current potential \(v\). Minimality gives \(v\leq u+C\). Define

\[
v_k=\max(v,u-k).
\]

These are \(\theta\)-plurisubharmonic, and

\[
u-k\leq v_k\leq u+\max(C,0).
\]

Thus every \(v_k\) has minimal singularities. They decrease to \(v\) almost everywhere and in \(L^1\).

If every \(\theta+dd^cv_k\) equalled \(\theta+dd^cu\), their weak limit would also equal that current. Therefore nonrigidity supplies two distinct currents with minimal potentials \(u,v'\). Their difference

\[
f=u-v'
\]

is essentially bounded and is not almost everywhere constant.

### A positive family with fixed singularity type

For \(s\in\mathbb R\), put

\[
w_s=\log(e^{u+s}+e^{v'})
    =v'+\log(1+e^{s+f}),\qquad
T_s=\theta+dd^cw_s.
\]

This formula is interpreted by upper semicontinuous extension at common pole points. The log-sum-exp operation preserves \(\theta\)-plurisubharmonicity: in a chart with \(\theta=dd^ca\), the local potential is

\[
a+w_s=\log(e^{a+u+s}+e^{a+v'}),
\]

which is plurisubharmonic. Moreover,

\[
\max(u+s,v')\leq w_s\leq\max(u+s,v')+\log2.
\]

Consequently \(w_s\) has the same minimal singularity type as \(u\) and \(v'\).

### Linear independence

Quasi-plurisubharmonic functions lie in \(W^{1,1}_{\rm loc}\), so \(f\in W^{1,1}(X)\). One way to see the local regularity is to write a subharmonic potential as a Newton potential of its locally finite Laplacian measure plus a harmonic term; the derivative of the Newton kernel is locally integrable. The smooth correction in a quasi-plurisubharmonic function does not affect this conclusion.

A nonconstant bounded \(W^{1,1}\) function on a connected manifold cannot have finite essential range. Indeed, if its essential values were finitely many, choose a smooth function agreeing with the identity at those values and with derivative zero there. The Sobolev chain rule would give \(df=0\), forcing \(f\) to be constant. Thus the essential range of \(f\) is an infinite bounded set.

Suppose distinct real numbers \(s_1,\ldots,s_N\) satisfy

\[
\sum_{j=1}^N a_jT_{s_j}=0.
\]

Cohomology gives \(\sum_j a_j=0\), because \(\alpha\neq0\). Hence

\[
dd^c\left(
\sum_{j=1}^Na_j\log(1+e^{s_j+f})
\right)=0.
\]

A globally pluriharmonic distribution on compact connected \(X\) is constant. The real analytic function

\[
F(x)=\sum_{j=1}^Na_j\log(1+e^{s_j+x})
\]

therefore takes one constant value on the essential range of \(f\). That range has an accumulation point, so the real analytic identity theorem makes \(F\) constant on all of \(\mathbb R\).

Differentiating and writing \(z=e^x>0\) gives

\[
\sum_{j=1}^N
a_j\frac{e^{s_j}z}{1+e^{s_j}z}=0.
\]

This rational function has distinct possible poles at \(z=-e^{-s_j}\). Each residue must vanish, so every \(a_j=0\). This proves the proposition.

**Consequence.** Uniqueness among currents with minimal singularities is equivalent to full current rigidity. Replacing all currents by minimally singular ones cannot turn a nonrigid class into a rigid class.

## Application to the Lorentz interior

Assume \(r\geq4\), and let \(B\in\operatorname{Int}C\). Density of rational null rays gives a finite expression

\[
B=\sum_{j=1}^N b_jL_j,\qquad b_j>0,
\]

with \(L_j\) nonzero rational null classes. Choose positive currents \(S_j\in L_j\). The accepted boundary theorem gives

\[
\nu(S_j,x)=0
\]

at every point. Thus \(S=\sum_jb_jS_j\in B\) has zero Lelong numbers.

A current with minimal singularities in \(B\) is no more singular than \(S\), so its Lelong numbers also vanish. Bounded changes of potentials preserve Lelong numbers. The accepted nonrigidity of \(B\), followed by Proposition 1, now yields:

**Corollary 2.** If \(r\geq4\), every interior class \(B\) contains a continuum of linearly independent positive currents with minimal singularities and zero Lelong numbers.

This statement holds for real interior classes as well as rational ones. It does not assert that their potentials are bounded or smooth.

In particular, zero Lelong numbers and minimal singularities leave an infinite-dimensional ambiguity even within one fixed class. A compatibility proof would need an additional selection or geometric principle.

## Essential set of smooth variation

The second argument uses smooth semipositive representatives that need not be harmonic. Let

\[
\operatorname{SP}(\alpha)=
\{\theta\in\alpha:\theta\text{ is smooth, closed, and semipositive}\},
\]

and suppose \(\alpha\neq0\), \(\alpha^2=0\), and
\(\#\operatorname{SP}(\alpha)>1\).

We use Koike's [*Holomorphic foliation associated with a semi-positive class of numerical dimension one*](https://arxiv.org/html/2110.04864v2), Theorem 1.3. Its relevant alternatives are a map to a compact curve, a global foliation locally defined by pluriharmonic functions with real affine transition, or a nonempty essential set \(K\). In the last alternative, \(U=X\setminus K\) is connected and carries a nonconstant pluriharmonic function \(h\), continuous with extended-real values on \(\overline U\), whose boundary consists of its two extreme levels. On \(U\), the foliation is defined by \(\partial h\), and every smooth representative of \(\alpha\) annihilates its leaves.

The closure of an interior band of values of \(h\) is compact in \(U\). This follows directly from the stated boundary behavior.

**Proposition 3.** Assume in addition that \(X\) is simply connected and that \(\alpha=c_1(L)\) for a rational line bundle \(L\). If the essential set \(K\) is contained in a proper analytic subset of \(X\), then \(L\) is semiample. Consequently a noneffective rational class in this setting has a Zariski-dense essential set whenever it has two smooth semipositive representatives.

### Removal of the affine alternative

The real constant transition factors for the local differentials \(dh_j\) define a flat real line bundle. Simple connectedness trivializes it, so rescaling these differentials produces a nonzero global closed real one-form \(\xi\), locally the differential of a pluriharmonic function.

Since \(H^1(X,\mathbb R)=0\), write \(\xi=dh_0\). Then \(h_0\) is globally pluriharmonic and hence constant, a contradiction. This use of simple connectedness cannot be replaced merely by \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\).

In the curve-map alternative, \(\alpha\) is a positive multiple of a fiber class. Rationality and \(H^1(X,\mathcal O_X)=0\) make a positive multiple of \(L\) a positive tensor power of that fiber line bundle. It is therefore semiample.

It remains to analyze the essential-set alternative.

### An analytic container produces two disjoint divisor currents

Suppose \(K\subset Z\) for a proper analytic subset \(Z\subset X\). Then \(U\) is dense, so the extended-real continuous function \(h\) is defined on all of \(X\). Write its range on \(U\) as \((a,b)\), allowing infinite endpoints, and set

\[
K_-=\{h=a\},\qquad K_+=\{h=b\}.
\]

These are disjoint compact sets and \(K=K_-\sqcup K_+\).

Near \(K_-\), \(h\) is bounded above; near \(K_+\), \(-h\) is bounded above. The extension theorem for plurisubharmonic functions across analytic sets extends \(h\), respectively \(-h\), as a locally integrable plurisubharmonic function in these neighborhoods. The extensions agree with the original pluriharmonic function wherever it was already defined. Away from \(K\), no extension is needed.

Thus \(h\) defines a globally locally integrable distribution, with \(dd^ch\) a closed current of order zero supported in \(K\), nonnegative near \(K_-\) and nonpositive near \(K_+\). The support theorem for currents on analytic sets gives

\[
dd^ch=[E_-]-[E_+],
\]

where \(E_\pm\) are effective real divisors supported in \(K_\pm\). In particular their supports are disjoint. There is no remaining term supported in complex codimension at least two.

The extension and support facts used here are Theorem I.5.24 and Corollaries III.2.11 and III.2.14 of Demailly's [*Complex Analytic and Differential Geometry*](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf).

Neither divisor is zero. If both vanished, \(h\) would be globally pluriharmonic and constant. If only one vanished, integrating the exact current against a Kähler \((n-1)\)-st power would contradict positivity. We have

\[
[E_-]=[E_+]\neq0
\]

in real cohomology.

### Identification of the divisor ray

Choose a smooth convex function \(F\colon\mathbb R\to\mathbb R\), with derivative zero below one interior level and derivative one above a larger interior level. On \(U\), define

\[
\beta=dd^cF(h)=F''(h)\,dh\wedge d^ch.
\]

It is a smooth closed semipositive form supported in a compact band of \(U\), so extension by zero is smooth on \(X\). Distributionally,

\[
dd^cF(h)=\beta-[E_+]
\]

on all of \(X\): \(F(h)\) is constant near the lower boundary and equals \(h\) plus a constant near the upper boundary. Hence

\[
[\beta]=[E_+]=[E_-].
\]

Fix \(\theta\in\operatorname{SP}(\alpha)\). Where \(dh\neq0\), both \(\theta\) and \(\beta\) annihilate the same codimension-one complex distribution; semipositivity then gives \(\theta\wedge\beta=0\). Where \(dh=0\), \(\beta=0\). Therefore

\[
\alpha[\beta][\omega]^{n-2}=0,\qquad
\alpha^2[\omega]^{n-2}=[\beta]^2[\omega]^{n-2}=0.
\]

Both \(\alpha\) and \([\beta]\) are nonzero and lie in the same closure of the positive cone for the Hodge index form
\(q_\omega(A,B)=AB[\omega]^{n-2}\).
Two such null classes that are orthogonal are proportional. Consequently

\[
[E_-]=[E_+]=t\alpha,\qquad t>0.
\]

Thus \(\alpha\) is represented by effective real divisors with disjoint support.

### Rationality gives a basepoint-free pencil

Write the last equality separately on the two supports:

\[
\alpha=\sum_i a_i[E_i^-]
       =\sum_j b_j[E_j^+],\qquad a_i,b_j>0.
\]

All divisor classes and \(\alpha\) are rational. Each of these linear systems therefore has positive rational solutions: the affine solution space is defined over \(\mathbb Q\), and its rational points are dense in its real points. We obtain effective rational divisors \(A_-,A_+\) with disjoint support and

\[
[A_-]=[A_+]=\alpha.
\]

After clearing denominators and any integral cohomology torsion, the exponential sequence and \(H^1(X,\mathcal O_X)=0\) give

\[
mL\simeq\mathcal O_X(mA_-)
       \simeq\mathcal O_X(mA_+)
\]

for some \(m>0\). The two defining sections have no common zero. They generate \(mL\) everywhere and give a nonconstant morphism \(X\to\mathbb P^1\). Hence \(L\) is semiample. This proves Proposition 3 without an abundance theorem.

## Endpoint consequence and remaining gap

For a nonzero rational null class \(L\in C\), the endpoint excludes sections of every positive multiple. Therefore, if \(\operatorname{SP}(L)\) has two elements, its essential set cannot be contained in any proper analytic subset. In the projective setting it is Zariski dense.

Thus a program that obtains smooth nonharmonic variation and then tries to extend its foliation across an algebraic exceptional set would already force a fibration and contradict the endpoint. Any surviving smooth variation must have a genuinely nonalgebraic extension obstruction.

The result does not provide two smooth representatives of a boundary class. The accepted theorem forcing nonrigidity concerns interior classes, and Proposition 1 keeps currents in their original class without improving their regularity. A bounded difference between two minimally singular potentials does not supply smooth semipositive representatives.

The missing input is now more specific: one must either constrain the infinite family of minimally singular currents enough to obtain finite compatibility, or turn current variation into a foliation whose essential set has an analytic container. The endpoint assumptions have not yet supplied either property, and \(r\leq3\) remains unproved.
