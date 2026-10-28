# Hodge semidefiniteness on the rational core envelope

Date: 2026-10-28. Status: an actual-action cubic-vanishing criterion and a Clifford-module obstruction, proved below and awaiting independent review. The two surviving core dimensions are necessary possibilities, not asserted compact CY examples.

## Result

Let \(Y\) be a smooth projective strict Calabi–Yau threefold with infinite automorphism group and

\[
 C_0=\operatorname{Nef}(Y)\cap c_2(Y)^\perp,
 \qquad C_0\cap N^1(Y)_{\mathbb Q}=\{0\}.
\]

Assume its actual hyperbolic action is non-elementary. Use the frozen notation

\[
 V=N^1(Y)_{\mathbb Q},\qquad
 F(x)=x^3,\qquad T(x,y,z)=xyz,
\]

\[
 L\subset S=\operatorname{span}_{\mathbb R}C_0,
 \qquad d=\dim_{\mathbb R}L\ge3,
 \qquad E=\text{the minimal rational envelope of }L.
 \tag{1}
\]

The [Lorentz representation theorem](quotient-lorentz-representation.md) gives an absolutely irreducible actual core \(L\), spanned by nef Perron endpoint rays, and

\[
 E\subset K=\operatorname{Ann}(W_\gamma+\mathbb Qc_2(Y)).
 \tag{2}
\]

The [common-product theorem](quotient-null-face-geometry.md#one-common-product-ray) gives

\[
 xy=q(x,y)\gamma\quad(x,y\in L),
 \tag{3}
\]

where \(q\) has signature \((1,d-1)\). The envelope is spanned over \(\mathbb C\) by the conjugate irreducible modules \(M=\sigma L_{\mathbb C}\), with \(\sigma\in\operatorname{Aut}(\mathbb C/\mathbb Q)\); see [the frozen envelope argument](quotient-hyperbolic-core.md#the-rational-envelope-is-a-sum-of-conjugate-simple-modules). No assumption on algebraicity of the original coordinates is made.

**Theorem.** The following statements hold for any number of conjugate summands.

1. If \(E_{\mathbb C}\) is spanned by conjugates \(M\) that are defined over \(\mathbb R\), then \(F|_E=0\).
2. If \(F|_E\ne0\), then
    \[
     \boxed{d\in\{4,8\}.}
     \tag{4}
    \]
    There is a nonreal conjugate constituent \(M\), of complex dimension \(d\), with a nonzero real-linear Hermitian pencil
    \[
     B_x(v,w)=-T(x,v,\overline w),
     \qquad x\in L,\quad v,w\in M,
     \tag{5}
    \]
    that is positive definite on the entire future timelike cone of \(q\). After normalizing at a unit timelike vector \(h\), this pencil satisfies
    \[
     B_h=I,\qquad
     B_xB_y+B_yB_x=2\langle x,y\rangle I
     \quad(x,y\in h^{\perp_q}),
     \tag{6}
    \]
    where \(\langle x,y\rangle=-q(x,y)\) on the spatial space.

In particular the cubic vanishes on the entire rational envelope whenever \(d\notin\{4,8\}\), including every odd core dimension. This is not a claim that the core cubic always vanishes. The nonreal Hermitian alternative in (5)–(6) is the exact remaining obstruction produced by the proof.

Only the connected-Lorentz-group step uses an additional literature input: [Di Scala–Leistner–Neukirchner, *Irreducibly acting subgroups of Gl(n,R)*, arXiv:math/0507047v1, Theorem 2, printed p. 3](https://arxiv.org/pdf/math/0507047), states that the connected irreducible Lorentz subgroup is the full identity component of the special orthogonal group. Its hypotheses are established below. No representation classification, arithmeticity, or finite-generation statement is assumed.

## The negative Hodge restriction

Let \(\mathcal U\) be the interior in \(L\) of \(C_0\cap L\), restricted to \(q(x,x)>0\). It is nonempty: finitely many nef Perron rays span \(L\), and positive combinations provide an open cone containing classes of numerical dimension two. For \(D\in\mathcal U\), one has

\[
 D^3=0,\qquad D^2H>0,\qquad D^2=q(D,D)\gamma
 \tag{7}
\]

for the fixed ample normalization \(H\gamma=1\).

**Lemma 1.** The real symmetric form

\[
 Q_D(u,v)=T(D,u,v)
\]

is negative semidefinite on \(E_{\mathbb R}\).

**Proof.** The forms \(Q_{D+\epsilon H}\) have Hodge-index signature \((1,\rho(Y)-1)\). Their limit \(Q_D\) has at most one positive eigenvalue, and has exactly one because \(Q_D(H,H)>0\). The vector \(D\) is isotropic but not radical, since \(Q_D(D,H)=D^2H>0\). In the Lorentz quotient by the radical, the orthogonal complement of this nonzero null vector is negative semidefinite. Equations (2) and (7) give \(D^2E=0\), so \(E_{\mathbb R}\) lies in that orthogonal complement. \(\square\)

For \(x\in L\) and \(u\in E\), equation (3) gives \(x^2u=0\). Thus \(L_{\mathbb C}\) lies in the singular locus of the rational cubic \(F|_E\). Applying field automorphisms and polarizing gives

\[
 T(M,M,E_{\mathbb C})=0
 \quad\text{for every }M=\sigma L_{\mathbb C}.
 \tag{8}
\]

If \(M=\overline M\), it is the complexification of a real subspace. Equations (8) and Lemma 1 make that real subspace radical for \(Q_D|_E\): an isotropic vector of a semidefinite real form is radical. If such real conjugates span \(E_{\mathbb C}\), then \(Q_D|_E=0\) for every \(D\in\mathcal U\). Linearity gives \(T(L,E,E)=0\), and rationality gives \(T(\sigma L_{\mathbb C},E_{\mathbb C},E_{\mathbb C})=0\) for every \(\sigma\). The conjugates span \(E_{\mathbb C}\), proving \(F|_E=0\). This proves the first part of the theorem.

For a nonreal conjugate, equation (8) alone does not imply radicality. A real negative semidefinite form can vanish on \(M\times M\) while pairing \(M\) nontrivially with \(\overline M\). The Hermitian form in (5) isolates precisely this possibility; Lemma 1 makes it positive semidefinite for \(D\in\mathcal U\).

## The character kernel and the connected Lorentz group

Let \(\Gamma\) be the actual rational numerical action, and write its curve-ray character as

\[
 g\gamma=\chi(g)\gamma,\qquad \chi(g)>0.
\]

Put \(\Gamma_0=\ker\chi\). On \(L\), the original \(\Gamma_0\)-action preserves \(q\), without scalar normalization.

We record why its Lorentz core is still \(L\) and its real Zariski closure contains \(\operatorname{SO}_0(q)\). First take the real Zariski closure \(Z\) of the normalized full action on \(L\). The preimage of the identity component of \(Z(\mathbb R)\) has finite index. Taking powers puts every loxodromic into that subgroup without changing its endpoint rays. Its core is therefore still \(L\), and the frozen irreducibility proof applies. The identity component of \(Z(\mathbb R)\) acts irreducibly. The cited Di Scala–Leistner–Neukirchner Theorem 2 gives

\[
 Z(\mathbb R)^0=\operatorname{SO}_0(q).
 \tag{9}
\]

The Zariski closure of the commutator subgroup contains the connected derived group: quotienting by that closure leaves a dense abelian image, hence an abelian algebraic quotient. Since \(\operatorname{SO}_0(q)\) is semisimple for \(d\ge3\), that closure contains \(\operatorname{SO}_0(q)\). Every actual commutator has \(\chi=1\). Consequently the unnormalized action of \(\Gamma_0\) on \(L\) has Zariski closure containing \(\operatorname{SO}_0(q)\).

In particular \(\Gamma_0\) is non-elementary and its Perron rays span \(L\). The frozen real-irreducibility and proximal complexification arguments apply to it. Thus \(L_{\mathbb C}\), and hence every \(M=\sigma L_{\mathbb C}\), is irreducible for \(\Gamma_0\). This step does not assume the ambient action on \(V\) to be semisimple.

Because \(\Gamma_0\) fixes \(\gamma\), its action on \(L\) preserves the nondegenerate symmetric form \(q\). Applying \(\sigma\) gives a nondegenerate invariant complex symmetric form \(q_M\) on each \(M\). Therefore

\[
 \det(g|_M)\in\{1,-1\}\quad(g\in\Gamma_0).
 \tag{10}
\]

The actual matrices on the rational ambient space commute with complex conjugation, so the pencil in (5) obeys

\[
 B_{gD}(gv,gw)=B_D(v,w).
 \tag{11}
\]

## A nonzero pencil is definite in the interior

Fix a conjugate constituent \(M\). For \(D\in\mathcal U\), the common kernel of the pencil is exactly \(\ker B_D\).

Indeed, if \(v\in\ker B_D\) and \(x\in L\), then \(D\pm\epsilon x\in\mathcal U\) for sufficiently small \(\epsilon>0\). Positivity of \(B_D\pm\epsilon B_x\) first gives \(B_x(v,v)=0\). A zero-norm vector for a positive semidefinite Hermitian form is radical, so both \((B_D\pm\epsilon B_x)v=0\), and subtraction gives \(B_xv=0\). This works for every \(x\in L\).

By (11) the common kernel is \(\Gamma_0\)-invariant. Irreducibility of \(M\) makes it either zero or all of \(M\). Hence a nonzero pencil is positive definite for every \(D\in\mathcal U\).

If every constituent pencil were zero, positivity would put every \(M\) in the radical of \((Q_D|_E)_{\mathbb C}\). To see this, write \(v=a+ib\); then

\[
 -Q_D(v,\overline v)=-Q_D(a,a)-Q_D(b,b)=0
\]

forces both real vectors to be radical. Since the constituents span \(E_{\mathbb C}\), this would give \(Q_D|_E=0\), followed by \(F|_E=0\) by the same Galois argument used above.

Therefore \(F|_E\ne0\) supplies at least one nonzero pencil. For that constituent \(M\), equation (8) shows that \(M\ne\overline M\). We now fix it.

## The determinant removes the interior-of-axis issue

Let

\[
 p(D)=\det B_D\quad(D\in L).
\]

This is a nonzero real homogeneous polynomial of degree \(d\), positive on \(\mathcal U\). Equations (10)–(11) show that it is invariant under \(\Gamma_0\). By (9) it is invariant under \(\operatorname{SO}_0(q)\). This group acts transitively on the future unit hyperboloid, so homogeneity gives

\[
 p(D)=Cq(D,D)^{d/2}
 \quad\text{on the future timelike cone},\qquad C>0.
 \tag{12}
\]

The quadratic polynomial \(q\) is irreducible over \(\mathbb R\) because its rank is at least three. If \(d\) were odd, squaring (12) would give the polynomial identity \(p^2=C^2q^d\), impossible by the parity of the irreducible factor \(q\). Thus \(d\) is even, and

\[
 \det B_D=Cq(D,D)^{d/2}
 \tag{13}
\]

is a polynomial identity on all of \(L\).

It follows that \(B_D\) is nonsingular on the entire connected future timelike cone. It is positive definite at a point of \(\mathcal U\), so its Hermitian inertia remains positive definite throughout that cone. This conclusion is stronger than positivity on the actual nef core cone; it has been deduced from (13), not assumed. In particular it applies to every sum of two distinct future null rays, whether or not that sum is interior to the actual nef cone.

At a nonzero future null vector \(D\), the matrix \(B_D\) is positive semidefinite by continuity. For a future timelike \(h\), the determinant of \(B_D+\epsilon B_h\) vanishes to order equal to the nullity of \(B_D\). Equation (13) makes that order \(d/2\), because \(q(D+\epsilon h,D+\epsilon h)\) vanishes to first order. Thus

\[
 \operatorname{rank}B_D=d/2
 \quad(D\ne0\text{ future null}).
 \tag{14}
\]

## Clifford divisibility

Choose a future vector \(h\) with \(q(h,h)=1\). A fixed Hermitian congruence makes \(B_h=I\); evaluating (13) at \(h\) then makes \(C=1\). For \(x\in h^{\perp_q}\), write \(\|x\|^2=-q(x,x)\). Linearity and (13) give

\[
 \det(tI+B_x)=(t^2-\|x\|^2)^{d/2}.
 \tag{15}
\]

Since \(B_x\) is Hermitian, it is diagonalizable with eigenvalues \(\|x\|\) and \(-\|x\|\), each with multiplicity \(d/2\). Therefore \(B_x^2=\|x\|^2I\). Polarizing this identity proves (6).

For an orthonormal spatial basis, the \(d-1\) matrices are pairwise anticommuting Hermitian involutions on \(\mathbb C^d\). Their elementary dimension divisibility is

\[
 2^{\lfloor(d-1)/2\rfloor}\mid d.
 \tag{16}
\]

Here is a direct proof, requiring no classification of representations. For two such generators \(A_1,A_2\), the second exchanges the \(+1\) and \(-1\) eigenspaces of the first, so both have the same dimension. A unitary basis puts the pair in the forms

\[
 A_1=\begin{pmatrix}I&0\\0&-I\end{pmatrix},
 \qquad
 A_2=\begin{pmatrix}0&I\\I&0\end{pmatrix}.
\]

Every further anticommuting Hermitian generator then has form

\[
 A_j=\begin{pmatrix}0&iC_j\\-iC_j&0\end{pmatrix},
\]

where the \(C_j\) are anticommuting Hermitian involutions on a space of half the dimension. Iterating removes two generators while halving the dimension, proving (16).

For even \(d\ge3\), condition (16) holds only for \(d=4\) or \(d=8\). The case \(d=6\) fails because \(4\nmid6\). For \(d=2m\ge10\), the required divisor \(2^{m-1}\) already exceeds \(2m\). This proves (4) and the theorem.

## A spectral form of the surviving obstruction

There is an additional restriction on the same nonreal constituent. Let \(g\in\Gamma_0\) be loxodromic, with nef endpoint classes \(D_+,D_-\) and eigenvalues \(\lambda,\lambda^{-1}\), where \(\lambda>1\). Put \(A=g|_M\) and \(B_\pm=B_{D_\pm}\). Equations (11) and (14) give

\[
 A^*B_+A=\lambda^{-1}B_+,
 \qquad A^*B_-A=\lambda B_-,
 \qquad B_++B_->0.
 \tag{17}
\]

If \(Av=\zeta v\), at least one of \(B_+(v,v),B_-(v,v)\) is positive. Equation (17) then gives

\[
 |\zeta|\in\{\lambda^{1/2},\lambda^{-1/2}\}.
 \tag{18}
\]

Since \(|\det A|=1\), each modulus occurs with algebraic multiplicity \(d/2\). This deduction does not assume that \(A\) is semisimple. It distinguishes the surviving constituent from the core itself, whose extremal eigenvalues have moduli \(\lambda\) and \(\lambda^{-1}\).

## Geometric consequence and exact limit

When the common product ray is rational, the [retained rational-square-ray selector](quotient-hyperbolic-core.md#a-rational-square-ray-with-zero-envelope-cubic) turns \(F|_E=0\) into a nonzero rational nef Chern-null class: take a positive sum of nef Perron generators in \(L\), whose square lies on that rational ray and whose minimal rational envelope is contained in \(E\). That implication inherits the selector's explicitly recorded predecessor-geometry evidence status. The Hodge and representation theorem above does not use that selector.

Thus a non-elementary rational-square-ray case can survive this argument only in core dimension four or eight and must have a nonreal conjugate constituent with the pencil (5)–(6) and the spectral restriction (18). If the ray is irrational, zero envelope cubic alone is not promoted to rational nef existence.

No claim is made that the remaining four- or eight-dimensional pencil can occur on a compact strict CY threefold, or that either dimension is excluded. In particular the proof does not identify all remaining representations with a single spin or triality construction: additional factors and their permutations have not been classified. It proves a general necessary structure for the mixed cubic, rather than a catalogue of unrealized tensors or another isolated Picard-rank calculation.
