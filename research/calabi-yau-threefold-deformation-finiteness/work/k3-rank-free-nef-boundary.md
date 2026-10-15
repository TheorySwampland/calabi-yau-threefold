# Rank-free nef boundary

Date: 2026-10-16. Status: a complete linear-algebra lemma and an actual projective-bundle example. The lemma gives a numerical proportionality in arbitrary Picard rank. The example shows that the proportionality coefficient can vanish even when the boundary is a smooth anticanonical K3 surface, its normal square is negative, and restriction of divisor classes is injective. The example is not asserted to belong to the sequential blowup format starting from a Picard-one Fano threefold.

## Setup

Let \(X\) be a smooth projective threefold over \(\mathbf C\), and let \(S\subset X\) be a smooth projective surface. Write

\[
V=N^1(X)_{\mathbf R},\qquad \rho=\dim V,
\qquad G(A,B)=SAB.
\tag{1}
\]

Assume that restriction \(V\to N^1(S)_{\mathbf R}\) is injective and that \(G\) is nondegenerate with signature \((1,\rho-1)\). These are separate hypotheses in the statement; the example below proves nondegeneracy directly and then deduces injectivity.

Let \(D\ne0\) be nef, for example a limit of ample real divisor classes. Fix an ample class \(J\), and suppose

\[
SD^2=0,\qquad S^2D=0,\qquad D^3=0,
\qquad SDJ>0.
\tag{2}
\]

In restriction notation, \(f=D|_S\) and \(n=S|_S\) satisfy \(f^2=nf=0\), while \(f(J|_S)>0\). Put

\[
Q(A,B)=DAB,\qquad K=\ker Q.
\tag{3}
\]

The form \(Q\) has at most one positive eigenvalue. Indeed, the Hodge index theorem on a smooth projective threefold gives signature \((1,\rho-1)\) for \(Q_{D+\varepsilon J}\), where \(\varepsilon>0\), and passing to the limit cannot increase the positive index.

## Proportionality

**Lemma.** Under (1)–(2), there is a unique real number \(\lambda\ge0\) such that

\[
D^2=\lambda DS\quad\text{in }N_1(X)_{\mathbf R}.
\tag{4}
\]

Equivalently, (4) holds after pairing with every divisor class in \(V\), and

\[
D-\lambda S\in K,
\qquad
\lambda=\frac{D^2J}{DSJ}.
\tag{5}
\]

No assumption about a binary quadratic factor of a restricted cubic is required.

**Proof.** The vectors \(S,D\) satisfy

\[
Q(S,S)=Q(S,D)=Q(D,D)=0,
\qquad Q(S,J)>0.
\tag{6}
\]

Thus \(S\notin K\). The restriction of \(Q\) to \(\langle S,J\rangle\) has negative determinant, so \(Q\) has exactly one positive eigenvalue and at least one negative eigenvalue. Its induced nondegenerate form on \(V/K\) is Lorentzian.

In a Lorentz space, the orthogonal complement of a nonzero null vector is negative semidefinite, and its only null direction is that vector. The images of \(D,S\) in \(V/K\) are orthogonal and null. Therefore the image of \(D\) is a scalar multiple of the image of \(S\), including the possibility that the former is zero. This proves \(D-\lambda S\in K\) and hence (4). Pairing with \(J\) gives (5), proves uniqueness, and gives \(\lambda\ge0\), since \(D^2J\ge0\) by nefness and \(DSJ>0\). \(\square\)

The proportionality argument itself uses only the positive-index condition on \(Q\), the three vanishings in (6), and \(Q(S,J)>0\). Nondegeneracy of \(G\) is needed for the kernel description below, rather than for the proportionality alone.

## Kernel and numerical dimension

Let \(r=\operatorname{rank}Q\). Then

\[
2\le r\le\rho,
\qquad
\operatorname{sign}Q=(1,r-1,\rho-r).
\tag{7}
\]

Here the three entries count positive, negative, and zero eigenvalues. Moreover,

\[
K\subset D^{\perp_G},
\tag{8}
\]

because \(G(D,Z)=Q(S,Z)=0\) for every \(Z\in K\). Since \(D\ne0\) and \(G(D,D)=0\), the restriction of \(G\) to \(D^{\perp_G}\) is negative semidefinite, with radical exactly \(\mathbf RD\). Consequently:

* If \(\lambda=0\), then \(D\in K\), and \(G|_K\) is negative semidefinite with radical exactly \(\mathbf RD\).
* If \(\lambda>0\), then \(D\notin K\), and \(G|_K\) is negative definite, including the vacuous case \(K=0\).

There is also a description using \(Q\) alone:

\[
Q|_{S^{\perp_Q}}\le0,
\qquad
\operatorname{rad}\bigl(Q|_{S^{\perp_Q}}\bigr)
=\mathbf RS+K,
\qquad S^{\perp_Q}=D^{\perp_G}.
\tag{9}
\]

The Lorentz form \(G\), together with \(G(S,D)=0\), gives \(S^3=G(S,S)\le0\). If \(S^3<0\), then \(S,D\) are independent. The nonzero vector \(D-\lambda S\) lies in \(K\), so

\[
2\le r\le\rho-1\qquad\text{when }S^3<0.
\tag{10}
\]

If \(S^3=0\), then \(S=aD\) for some nonzero real \(a\). The identities in (5) force \(a>0\), \(\lambda=1/a\), and \(Q=\lambda G\); in this case \(K=0\) and \(r=\rho\). For \(\lambda>0\) in the negative-normal case, the distinguished kernel vector has

\[
G(D-\lambda S,D-\lambda S)=\lambda^2S^3<0.
\tag{11}
\]

For a nef real class, use the numerical dimension

\[
\nu(D)=\max\{k:D^kJ^{3-k}>0\}.
\tag{12}
\]

Since \(D\ne0\) is nef, \(DJ^2>0\); since \(D^3=0\), only numerical dimension one or two can occur. Equation (5) gives the exact alternatives

\[
\begin{aligned}
\lambda=0
&\iff D^2=0\text{ in }N_1(X)_{\mathbf R}
\iff\nu(D)=1,\\
\lambda>0
&\iff D^2J>0
\iff\nu(D)=2.
\end{aligned}
\tag{13}
\]

For a rational semiample \(D\), these alternatives are the dimensions one and two of the image of the associated morphism. Semiampleness does not choose between them.

## Projective-bundle example

### Rational elliptic surface

Choose a line and a smooth conic in \(\mathbf P^2\) meeting transversely, and a sufficiently general smooth cubic meeting their union transversely in nine distinct points. Blowing up those nine base points resolves the cubic pencil to a rational elliptic surface

\[
p:B\longrightarrow\mathbf P^1.
\tag{14}
\]

Write \(f\) for the fiber class, so \(f=-K_B\), \(f^2=0\), and \(f\) is nonzero, nef, and basepoint free. The fiber \(F_0\) coming from the line and conic has two smooth rational components. Let \(C\) be the proper transform of the line. Then

\[
F_0\sim f,
\qquad C^2=1-3=-2,
\qquad fC=0.
\tag{15}
\]

The surface \(B\) is a blowup of \(\mathbf P^2\) at nine points, so \(\rho(B)=10\), its intersection form has signature \((1,9)\), and \(h^1(B,\mathcal O_B)=0\).

### Threefold and anticanonical surface

Use the quotient convention for the projective bundle and put

\[
\pi:X=\mathbf P_B\bigl(\mathcal O_B\oplus\mathcal O_B(C)\bigr)
\longrightarrow B,
\qquad \xi=c_1(\mathcal O_X(1)).
\tag{16}
\]

This is a smooth projective threefold. Pullbacks from \(B\) are suppressed in products when no ambiguity is possible. The projective-bundle relation and canonical bundle formula give

\[
\xi^2=\xi C,
\qquad
-K_X=2\xi+f-C.
\tag{17}
\]

Let \(s_0\in H^0(B,\mathcal O_B(f))\) define \(F_0\). Choose sections

\[
a\in H^0(B,\mathcal O_B(f-C)),
\qquad
c\in H^0(B,\mathcal O_B(f+C))
\tag{18}
\]

with divisors \(F_0-C\) and \(F_0+C\), respectively. They can be scaled so that \(ac=s_0^2\). Choose \(b\in H^0(B,\mathcal O_B(f))\) such that its zero fiber differs from \(F_0\), and such that both \(b-2s_0\) and \(b+2s_0\) define smooth fibers. Such a choice exists because an elliptic pencil has only finitely many singular fibers.

In homogeneous fiber coordinates \(u,v\), whose divisor classes are \(\xi\) and \(\xi-C\), the equation

\[
au^2+buv+cv^2=0
\tag{19}
\]

defines \(S\in|-K_X|\). The three coefficients have no common zero: outside \(F_0\), both \(a,c\) are nonzero, and on \(F_0\), \(b\) is nonzero. Thus the restriction \(q=\pi|_S:S\to B\) is a finite flat double cover. Its discriminant is

\[
\Delta=b^2-4ac=(b-2s_0)(b+2s_0).
\tag{20}
\]

The branch divisor is a disjoint union of two smooth elliptic fibers. Locally, the cover is given by \(w^2=\Delta\), so it is smooth along the branch divisor and étale elsewhere. In particular, \(S\) is smooth.

The trace decomposition for this double cover is

\[
q_*\mathcal O_S
=\mathcal O_B\oplus\mathcal O_B(-f)
=\mathcal O_B\oplus\mathcal O_B(K_B).
\tag{21}
\]

One can also obtain (21) by pushing forward \(0\to\mathcal O_X(-S)\to\mathcal O_X\to\mathcal O_S\to0\), using \(\mathcal O_X(-S)=\omega_{X/B}\otimes\pi^*\mathcal O_B(-f)\), and splitting by the trace. Since \(H^0(B,\mathcal O_B(-f))=0\), equation (21) gives \(h^0(S,\mathcal O_S)=1\), so \(S\) is connected. Rationality of \(B\) and Serre duality give

\[
h^1(S,\mathcal O_S)
=h^1(B,\mathcal O_B)+h^1(B,\mathcal O_B(K_B))=0.
\tag{22}
\]

Finally, adjunction and \(S\in|-K_X|\) give \(K_S\simeq\mathcal O_S\). Thus \(S\) is a smooth connected K3 surface.

### Restriction form and normal square

Set

\[
\zeta=\xi-\tfrac12\pi^*C,
\qquad S=2\zeta+\pi^*f.
\tag{23}
\]

The relation (17) implies \(\zeta^2=\tfrac14\pi^*(C^2)\). Accordingly,

\[
\zeta^3=\tfrac14C^2=-\tfrac12,
\qquad \zeta^2\pi^*L=0,
\qquad \zeta\pi^*L\pi^*L'=LL'
\tag{24}
\]

for classes \(L,L'\in N^1(B)_{\mathbf R}\). It follows that

\[
G(\zeta,\zeta)=-1,
\qquad G(\zeta,\pi^*L)=fL,
\qquad G(\pi^*L,\pi^*L')=2LL'.
\tag{25}
\]

The class \(\zeta-\tfrac12\pi^*f\) is \(G\)-orthogonal to \(\pi^*N^1(B)_{\mathbf R}\) and has \(G\)-square \(-1\). Therefore \(G\) is the orthogonal sum of a negative line and twice the intersection form of \(B\). In particular,

\[
\rho(X)=11,
\qquad \operatorname{sign}G=(1,10).
\tag{26}
\]

If a divisor class on \(X\) restricts numerically to zero on \(S\), it pairs to zero with every class under \(G\). Nondegeneracy in (26) therefore proves that restriction \(N^1(X)_{\mathbf R}\to N^1(S)_{\mathbf R}\) is injective.

Equations (23)–(24), together with \(f^2=0\), give the negative normal square

\[
n^2=S^3=(2\zeta+\pi^*f)^3=8\zeta^3=-4.
\tag{27}
\]

### Nef class of numerical dimension one

Take

\[
D=\pi^*f=(p\circ\pi)^*\mathcal O_{\mathbf P^1}(1).
\tag{28}
\]

The class \(D\) is nonzero, nef, and semiample. Its square vanishes numerically, and the intersection calculations above give

\[
D^2=0,
\qquad D^3=SD^2=S^2D=0.
\tag{29}
\]

The restriction \(D|_S=q^*f\) is nonzero and nef: for an ample class \(H\) on \(B\), one has \((q^*f)(q^*H)=2fH>0\). Hence \(DSJ>0\) for every ample class \(J\) on \(X\). Also, \(D+\varepsilon J\) is ample for every \(\varepsilon>0\), so this is an actual nef limit of ample classes.

For completeness, \(Q_D\) has rank exactly two. Its only nonzero block in the decomposition \(V=\mathbf R\zeta\oplus\pi^*N^1(B)_{\mathbf R}\) is

\[
Q_D(\zeta,\pi^*L)=fL;
\qquad Q_D(\zeta,\zeta)=Q_D(\pi^*L,\pi^*L')=0.
\tag{30}
\]

Thus its signature is \((1,1,9)\), its kernel is \(\pi^*(f^\perp)\), and the radical of \(G\) restricted to that kernel is \(\mathbf RD\), exactly as the lemma predicts. Here \(\nu(D)=1\) and \(\lambda=0\).

## Scope

The proportionality (4) is valid in arbitrary Picard rank. Strict positivity of its coefficient is an additional numerical-dimension statement. The projective-bundle construction shows that smooth anticanonical K3 geometry, negative normal square, injective restriction, and semiampleness do not by themselves imply \(\nu(D)=2\). Any use of an MMP argument to force \(\lambda>0\) in a more restricted format must supply a reason that excludes numerical dimension one there.

The example above is a projective bundle over a rational elliptic surface. It is not claimed to arise from the ordered curve blowups of a Picard-one Fano used elsewhere in the research unit, and it is not a counterexample to a global deformation-finiteness statement.

Even after \(\lambda>0\) has been established, volume growth in higher rank needs another argument. The separate [higher-rank bounded-volume model](k3-higher-rank-bounded-volume-model.md) gives a formal cubic tensor with a common convex cone satisfying the relevant numerical Hodge conditions. That model is distinct from the actual geometric example proved here.
