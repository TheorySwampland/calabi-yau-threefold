# Quadratic conductor duality and Hilbert parity

Date: 2026-10-25. Status: new deductions for the actual finite birational quadratic projection, pending independent mathematical review. The conductor quotient is a finite flat double cover. This gives exact depth and canonical-module statements, and makes a principal conductor equivalent to a Gorenstein image ring. A principal conductor of odd degree imposes an additional numerical equality when the degree-one linear system is free. No argument here forces the conductor to be principal.

## Setup

Use the birational case of [the split quadratic projection](split-quadratic-projection-and-reflection-quotient.md). Thus \(R\) is the actual normal Cohen–Macaulay Gorenstein Calabi–Yau section ring, of dimension four and with \(\omega_R\simeq R\). There are a degree-one element \(s\), a domain \(S\subset R\), and \(u\in S_2\) such that

$$
R=S[s],\qquad s^2=u,\qquad
\operatorname{Frac}S=\operatorname{Frac}R,\qquad B=R/(s).
\tag{1}
$$

The extension is finite, and \(R\) is the normalization of \(S\). The chosen split-first-jet derivation \(\delta:R\to B\) has degree minus one, kills \(S\) and satisfies \(\delta(s)=1\). Let

$$
\mathfrak c=(S:R)=\{a\in S:aR\subseteq S\},\qquad Q=S/\mathfrak c.
\tag{2}
$$

The conductor is a nonzero proper homogeneous ideal of both rings. Its support has a codimension-one component along \(D=(s=0)\subset\operatorname{Proj}R\). There is a nonzero homogeneous conductor element of degree at most seven. These facts are established in the preceding projection note; its exact generator formula is in [the global conductor calculation](quadratic-cusp-conductor-linear-residual.md#exact-generation-of-the-conductor).

## The conductor quotient is an actual double cover

There are natural exact descriptions

$$
\boxed{
R/S\simeq Q(-1),\qquad
R/\mathfrak c\simeq Q[z]/(z^2-\bar u)
\simeq Q\oplus Q(-1),\quad z\longmapsto\bar s.
}
\tag{3}
$$

The map \(S(-1)\to R/S\), \(a\mapsto as\), has kernel \(\mathfrak c(-1)\), since \(R=S+sS\). For the second assertion, suppose \(a+bs\in\mathfrak c\) with \(a,b\in S\). Then \(bs\in S\), hence \(b\in\mathfrak c\). Since the conductor is an \(R\)-ideal, \(bs\in\mathfrak c\), and then \(a\in\mathfrak c\). This proves independence of \(1,s\) modulo the conductor.

Thus the conductor schemes form a globally finite flat double cover, not merely one at the generic point of the distinguished cusp. Both schemes can be nonreduced. The split derivation also gives

$$
\boxed{\mathfrak c\subseteq s^2R.}
\tag{4}
$$

Indeed \(a,as\in S\) for \(a\in\mathfrak c\). Applying \(\delta\) to \(as\) gives \(a\bmod s=0\), so \(a=sb\). Applying it to \(a\) then gives \(b\bmod s=0\). No divisorial hull of the conductor has been substituted here.

## The precise depth condition

All depth statements are at the homogeneous maximal ideals. Because \(R/(S_{>0}R)\) is a quotient of \(\mathbf C[s]/(s^2)\), the extended homogeneous maximal ideal has radical \(R_{>0}\). Depths through either ring agree for finite \(R\)-modules. The quotient \(Q\) has dimension three.

By (3), \(R/\mathfrak c\) is free of rank two over \(Q\), so its depth equals \(\operatorname{depth}Q\). Apply the depth lemma to
\(0\to S\to R\to Q(-1)\to0\) and
\(0\to\mathfrak c\to R\to R/\mathfrak c\to0\).
Since \(\operatorname{depth}R=4\), this gives

$$
\boxed{
S\text{ is Cohen–Macaulay}
\ \Longleftrightarrow\
Q\text{ is Cohen–Macaulay of dimension three}
\ \Longleftrightarrow\
\mathfrak c\text{ is a maximal Cohen–Macaulay }R\text{-module}.
}
\tag{5}
$$

Thus the Cohen–Macaulay property of the normalization does not alone supply the required property of the image.

## Canonical-module duality

Without assuming that \(S\) is Cohen–Macaulay, there is an exact sequence of graded canonical modules

$$
\boxed{
0\longrightarrow R\longrightarrow\omega_S
\longrightarrow\omega_Q(1)\longrightarrow0.
}
\tag{6}
$$

Here a canonical module is defined by the relevant Ext degree even for a non-Cohen–Macaulay ring. To check (6), take a weighted polynomial ring \(P\) surjecting onto \(S\), let \(N=\dim P\), and put \(c=N-4\). The finite \(P\)-module \(R\) is Cohen–Macaulay of dimension four, so
\(\operatorname{Ext}_P^c(R,\omega_P)=R\) and
\(\operatorname{Ext}_P^{c+1}(R,\omega_P)=0\).
The dimension-three module \(Q\) has
\(\operatorname{Ext}_P^c(Q,\omega_P)=0\) and
\(\operatorname{Ext}_P^{c+1}(Q,\omega_P)=\omega_Q\).
The Ext sequence of \(0\to S\to R\to Q(-1)\to0\) is exactly (6).

This records the contribution of the actual conductor image. It does not assert that \(\omega_S\) is a line module or that the quotient is supported only on the distinguished cusp divisor.

## A principal conductor is equivalent to a Gorenstein image

In this quadratic birational situation,

$$
\boxed{
S\text{ is graded Gorenstein}
\ \Longleftrightarrow\
\mathfrak c=bR\text{ for a homogeneous }b\in R.
}
\tag{7}
$$

When these conditions hold, with \(a=\deg b\),

$$
\boxed{\omega_S\simeq S(a),\qquad 2\le a\le7.}
\tag{8}
$$

Suppose first that \(S\) is Gorenstein, with \(\omega_S=S(a)\). Finite duality gives
\(\omega_R=\operatorname{Hom}_S(R,\omega_S)\).
Every \(S\)-linear map \(R\to S\) is multiplication by an element of the conductor in the common fraction field. Thus
\(R\simeq\mathfrak c(a)\) as graded \(R\)-modules. The image of \(1\) generates the conductor.

Conversely, let \(\mathfrak c=bR\). Equation (5) makes \(S\) Cohen–Macaulay. Set

$$
T=S[z]/(z^2-u),\qquad g=bz-bs,\qquad h=bz+bs.
\tag{9}
$$

Both \(b\) and \(bs\) lie in \(S\). The evaluations \(z\mapsto s\) and \(z\mapsto-s\) embed \(T\) in \(R\oplus R\), where \(g=(0,-2bs)\) and \(h=(2bs,0)\). The conductor identity gives

$$
\ker(T\xrightarrow{z\mapsto s}R)=(g),\qquad
\ker(T\xrightarrow{z\mapsto-s}R)=(h),\qquad
\operatorname{Ann}_T(g)=(h),\quad
\operatorname{Ann}_T(h)=(g).
\tag{10}
$$

For example, \(a+dz\) in the first kernel has \(d\in\mathfrak c=bR\), and its second coordinate is \(-2sd\in-2bsR\). The second evaluation is surjective, so these are exactly the multiples of \(g\). The annihilator equalities follow from the embedding in a product of domains.

Hence \(g,h\) form an exact pair of zero divisors and give a periodic free \(T\)-resolution of \(R=T/(g)\). The ring \(T\) is Cohen–Macaulay, being free of rank two over \(S\). Choose a homogeneous system of parameters of \(S\). It is regular on \(S,T,R\). Tensoring the periodic resolution by its quotient remains exact, because the parameter sequence is regular on \(R\). The Artinian reductions \(\bar T,\bar R\) therefore retain (10), and \(\bar R\) is Gorenstein.

Every socle element of \(\bar T\) annihilates \(\bar g\), so belongs to \((\bar h)\). But
\((\bar h)\simeq\bar T/(\bar g)=\bar R\), whose socle is one-dimensional. Thus \(\bar T\), and hence \(T\), is Gorenstein. Finite flat quadratic duality gives
\(\omega_T\simeq\omega_S\otimes_S T(1)\).
The minimal number of generators on the right is the minimal number of generators of \(\omega_S\). It is one because \(T\) is Gorenstein, and the Cohen–Macaulay domain \(S\) is therefore Gorenstein. The already proved forward implication identifies \(a(S)=\deg b\).

Finally (4) gives \(a\ge2\). A nonzero conductor element of degree at most seven belongs to \(bR\), giving \(a\le7\). This proves (8). None of this forces an arbitrary conductor to be principal.

## The Hilbert identity

A principal conductor of degree \(a\) gives

$$
\boxed{
\operatorname{Hilb}_S(t)
=\frac{1+t^{a+1}}{1+t}\operatorname{Hilb}_R(t),\qquad
\operatorname{Hilb}_Q(t)
=\frac{1-t^a}{1+t}\operatorname{Hilb}_R(t).
}
\tag{11}
$$

Indeed \(\operatorname{Hilb}_{\mathfrak c}=t^a\operatorname{Hilb}_R\), while (3) gives
\(\operatorname{Hilb}_{R/\mathfrak c}=(1+t)\operatorname{Hilb}_Q\).
Adding the conductor to \(Q\) gives the formula for \(S\).

Write \(V=H^3\) and \(c=c_2(X)H\). Calabi–Yau Riemann–Roch and positive-power vanishing give

$$
\operatorname{Hilb}_R(t)
=1+\frac V6\frac{t(1+4t+t^2)}{(1-t)^4}
+\frac c{12}\frac{t}{(1-t)^2},
\qquad
\operatorname{Hilb}_R(-1)=1+\frac{V-c}{48}.
\tag{12}
$$

The value at \(-1\) is evaluation of the rational function. If the Hilbert function of \(S\) is eventually one polynomial, its Hilbert series has no pole at \(-1\). For odd \(a\), the numerator \(1+t^{a+1}\) in (11) is nonzero there. Consequently

$$
\boxed{
a\text{ odd and the Hilbert function of }S\text{ eventually polynomial}
\quad\Longrightarrow\quad c=V+48.
}
\tag{13}
$$

An actual sufficient hypothesis is that \(|H|\) is base-point-free. The quadratic \(u\) is a polynomial in the adapted degree-one generators: a minimal degree-two relation has no linear primitive quadratic generator. If all those adapted linear sections vanished at a point of \(Y\), the equation \(s^2=u\) would make \(s\) vanish too, contradicting freeness of \(|A|\). Therefore the degree-one sections of \(S\) cover \(\operatorname{Proj}S\). Its graded shifts agree with powers of the resulting ample line bundle, and Serre comparison makes its Hilbert function eventually polynomial. Thus

$$
\boxed{
|H|\text{ free},\quad \mathfrak c=bR,\quad \deg b\text{ odd}
\quad\Longrightarrow\quad c=V+48,\quad V\equiv0\pmod4.
}
\tag{14}
$$

The congruence follows from \(h^0(H)=(2V+c)/12=V/4+4\). In particular, the principal \(A_6\) residual case
\(\mathfrak c=s^6wR\) in [the global conductor note](quadratic-cusp-conductor-linear-residual.md#the-septic-degree-bound-leaves-only-linear-residuals) has degree seven and obeys (14) whenever \(|H|\) is free.

Freeness only of \(|2H|\) is insufficient here: a period-two Hilbert contribution may retain the pole at \(-1\). Equation (13) must not be applied without a reason for eventual polynomiality. For even \(a\), the factor \(1+t^{a+1}\) already vanishes at \(-1\), giving no analogous equality.

## Remaining geometric issue

These results concern the actual normalization and conductor. They identify exactly when duality becomes a line-module statement: the image is Gorenstein precisely when the conductor is principal. They do not establish that property from minimum volume. In the \(A_6\) case with at least two residual linear generators, the minimum-selector exclusion removes a common divisorial factor but does not remove a possible higher-codimension base scheme or automatically make the conductor reflexive.

Even in the principal odd-degree case, the equality \(c=V+48\) under \(|H|\) freeness is a restriction, not a volume bound. No reflection, smaller movable divisor or uniform Hodge bound follows from these statements alone.
