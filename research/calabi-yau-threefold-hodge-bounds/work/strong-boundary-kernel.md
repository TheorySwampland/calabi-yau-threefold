# The intersection kernel of a resolved strong boundary

## Result

For a generically saddle-node Kupka component, the full compact boundary of a resolved strong semi-global separatrix cannot have negative definite intersection matrix. This follows from the pullback cofactor and the normal Bott connection, with the saturation divisor retained throughout resolution.

More precisely, either the strong separatrix has algebraic surface closure, or its compact boundary has a primitive positive integral kernel divisor \(Z\) satisfying

\[
Z^2=K_V\cdot Z=0,
\qquad p_a(Z)=1.
\tag{1}
\]

In the latter case the normal Bott connection is logarithmic with rational residues. If \(m_s\) is the coefficient of the distinguished strong component in \(Z\), then

\[
L^{\otimes m_s}\otimes\mathcal O_V(-Z)
\quad\text{is holomorphically flat},
\qquad L=(\pi g)^*N.
\tag{2}
\]

The normal bundle \(\mathcal O_Z(Z)\) on the full weighted divisor is not proved torsion. Thus (1) is a forced numerical genus-one configuration, not an established genus-one fibration. This advances the conditional criterion in [Rational SNC separatrix algebraization](rational-snc-separatrix-algebraization.md): the negative definite case is now excluded, but the actual semidefinite remainder is not a rational chain.

The proof below is complete under its stated full-boundary and immersion hypotheses, which are supplied by the simple-model semi-global separatrix construction. It is pending independent review. No Euler-sign conclusion or nonzero restriction of \(N\) to an algebraized prime follows from this note alone.

## Geometric setting

Let \(X\) be a smooth projective threefold with \(K_X\simeq\mathcal O_X\). Let \(\mathcal F\) be a nondicritical codimension-one foliation, with normal line bundle \(N\), and assume

\[
N\cdot C_i=0
\quad\text{for every curve component }C_i
\text{ of }\operatorname{Sing}(\mathcal F).
\tag{3}
\]

In the residual problem, (3) follows from nefness and the effective-cycle identity \(N\cdot[\operatorname{Sing}_1(\mathcal F)]=0\). Neither nefness by itself nor vanishing only on the selected component is substituted for (3).

Choose a smooth projective resolution \(\pi:Y\to X\) with simple transformed foliation \(\mathcal F_Y\), obtained by blowups over \(\operatorname{Sing}(\mathcal F)\). All exceptional divisors are invariant by nondicriticalness. The version with centers in the singular locus is recalled in [Cascini–Spicer, Section 2, immediately after Definition 2.8](https://link.springer.com/article/10.1007/s00222-021-01037-1), citing Cano's theorem.

Let \(S\subset Y\) be the semi-global separatrix containing the transform of the chosen convergent strong saddle-node branch. Write \(g:V\to S\subset Y\) for its normalization. We use the following precise properties:

* \(V\) is smooth, and \(g\) is a holomorphic immersion along each local branch.
* The entire inverse image \(g^{-1}(\operatorname{Sing}(\mathcal F_Y))\) is compact and is an SNC divisor.
* \(S\) is not contained in an exceptional divisor.

The first two properties follow from [Pereira, Proposition 7.1 and its following paragraph](https://arxiv.org/html/2206.09745) for a simple foliation. The chosen branch is nonexceptional by construction. Restrict to a neighborhood of the connected boundary component containing its lift, and denote that component by

\[
B=\bigcup_{i=1}^r B_i.
\]

All subsequent divisor supports are contained in this full compact \(B\). This is essential: an arbitrary tube around one singular curve can contain outgoing noncompact cofactor branches, and then the matrix identity below has additional terms. The proof is not applicable to such a partial tube.

Each \(B_i\) maps to a curve in the original singular set or to a point. Hence

\[
\deg(L|_{B_i})=0,
\qquad L=(\pi g)^*N.
\tag{4}
\]

## Saturation and the normal connection

Let \(P\ge0\) be the divisorial common factor of the pulled-back defining form. Thus, in local frames,

\[
\pi^*\omega=s_P\omega_Y,
\qquad
N_{\mathcal F_Y}=\pi^*N\otimes\mathcal O_Y(-P).
\tag{5}
\]

The divisor \(P\) is exceptional. Put \(T=g^*P\). Since \(S\) is nonexceptional, \(T\) is a well-defined effective divisor. Its support lies in \(B\): two distinct invariant hypersurfaces can intersect only in the foliation singular set.

Let

\[
M=N_{V/Y}
\]

be the actual normal line of the immersed branch. The conormal factorization of \(\omega_Y\) defines an effective cofactor divisor \(G\), with

\[
g^*N_{\mathcal F_Y}=M\otimes\mathcal O_V(G).
\]

Combining this with (5) gives the exact line-bundle identity

\[
\boxed{L=M\otimes\mathcal O_V(G+T).}
\tag{6}
\]

Locally, if \(u=0\) is the selected smooth branch, write

\[
\omega_Y=h\,du+u\eta.
\]

Then \(G=\operatorname{div}(h|_V)\), and the normal variational equation is

\[
du+u\alpha=0,
\qquad \alpha=(\eta/h)|_V.
\tag{7}
\]

Integrability makes \(\alpha\) closed. These forms define a flat meromorphic connection on \(M\), with polar support contained in \(B\). Define its residue divisor by

\[
R=\sum_i r_iB_i.
\]

Our sign convention is fixed by (7): the residue formula is

\[
c_1(M)+[R]=0.
\tag{8}
\]

We use the general flat-connection residue formula, [Pereira, Theorem 3.3](https://arxiv.org/html/2206.09745), rather than a convention-dependent name for the normal index. The cofactor identity is the local conormal factorization underlying Proposition 3.8 of the same paper.

Working with the immersed normal line avoids confusing the normal of a single branch with the pullback of the Cartier normal of a self-intersecting hypersurface. No global embeddedness of \(S\) is assumed in (6)–(8).

## A nonzero kernel vector

Write

\[
G=\sum_i g_iB_i,
\qquad T=\sum_i t_iB_i,
\qquad a_i=g_i+t_i-r_i.
\]

Let \(Q=(B_i\cdot B_j)\). Equations (4), (6), and (8) imply

\[
\boxed{Q\,a=0.}
\tag{9}
\]

The vector is nonzero. At the original generic strong saddle-node branch, take coordinates \((x,y)\) on a transverse slice with the strong separatrix \(y=0\). The cofactor has order one in \(x\), and the normal Bott residue is zero. Thus \(a_s=1\) when the resolution is an isomorphism at the generic point of that component.

The same value survives generic blowups along its lift. Following the strong branch through \(m\) transverse point blowups gives

\[
y=x^m v.
\]

The unsaturated pulled-back conormal coefficient along \(v=0\) has order \(m+1\), so \(g_s+t_s=m+1\). Meanwhile (7) transforms into

\[
dv+v\left(m\frac{dx}{x}+\alpha\right)=0,
\]

and the original residue is zero. Therefore \(r_s=m\), and again

\[
\boxed{a_s=1.}
\tag{10}
\]

Blowups away from this generic strong lift do not change the calculation. No assumption that the resolution preserves the entire Kupka open set is needed.

In particular, \(Q\) cannot be negative definite. If it has a positive eigenvalue, [Pereira, Corollary 7.6](https://arxiv.org/html/2206.09745) algebraizes \(S\). Its closure then has a nonexceptional invariant prime image in \(X\).

## The semidefinite alternative

Suppose \(Q\) has no positive eigenvalue. It is negative semidefinite and has nonzero kernel. Its off-diagonal entries are nonnegative and its incidence graph is connected. The elementary irreducible-matrix argument gives

\[
\ker Q=\mathbb C\,m,
\qquad m=(m_1,\ldots,m_r),
\qquad m_i\in\mathbb Z_{>0},
\qquad\gcd_i m_i=1.
\]

For clarity, add a sufficiently large scalar multiple of the identity to \(Q\). The resulting nonnegative irreducible symmetric matrix has a simple largest eigenvalue and a strictly positive eigenvector. Since the largest eigenvalue of \(Q\) is zero, this eigenvector spans its kernel. Rationality of \(Q\) permits the primitive integral normalization.

Set

\[
Z=\sum_i m_iB_i.
\]

Equations (9)–(10) give the more precise identity

\[
G+T-R=\frac{1}{m_s}Z,
\qquad
r_i=g_i+t_i-\frac{m_i}{m_s}\in\mathbb Q.
\tag{11}
\]

Thus the full boundary, rather than just an exceptional subtree, has a positive kernel divisor.

## Arithmetic genus of the kernel divisor

Let \(E=g^*K_Y\), choosing \(K_Y\) as the divisor of the pulled-back Calabi–Yau volume form. It is effective and exceptional. As for \(T\), its restriction is supported on \(B\), because every exceptional divisor is invariant and \(S\) is nonexceptional.

Immersed adjunction and (6) yield

\[
K_V=M\otimes\mathcal O_V(E)
=L\otimes\mathcal O_V(E-G-T).
\tag{12}
\]

Every divisor supported on \(B\) has intersection zero with \(Z\), and (4) gives \(L\cdot Z=0\). Hence

\[
Z^2=0,
\qquad K_V\cdot Z=0.
\]

The arithmetic adjunction formula for the compact Cartier divisor \(Z\) now gives

\[
p_a(Z)=1+\frac{Z^2+K_V\cdot Z}{2}=1.
\tag{13}
\]

This calculation also explains why the rational-chain criterion from the preceding batch is not the expected endpoint here. A negative semidefinite rational chain contracts to a square-zero rational curve and its primitive kernel has arithmetic genus zero; it cannot be the full boundary satisfying (4)–(12).

Canonical foliation discrepancies do not need a sign in this argument. Indeed, if \(\Delta_{\mathcal F}=K_{\mathcal F_Y}-\pi^*K_{\mathcal F}\), then \(\Delta_{\mathcal F}=K_Y-P\), and (12) is equally \(K_V=L+g^*\Delta_{\mathcal F}-G\). Pairing with the kernel annihilates the entire boundary-supported discrepancy. This avoids the invalid inference that restriction of an effective exceptional divisor has nonnegative degree on every boundary component.

## Logarithmicity and the flat line

Let \(I\) be the irregular divisor of the flat meromorphic connection (7), with coefficient equal to pole order minus one where that is positive. Its support is compact and contained in \(B\). [Pereira, Proposition 4.10](https://arxiv.org/html/2206.09745) applies to an arbitrary flat meromorphic line connection with compact irregular support and gives \(I^2\ge0\); it does not require a compact ambient surface.

Negative semidefiniteness forces \(I^2=0\), so \(I\) belongs to the one-dimensional kernel of \(Q\). A nonzero effective kernel vector has positive coefficient on every \(B_i\). But the normal connection at the distinguished strong lift is logarithmic, as the explicit formula preceding (10) shows. Thus \(I\) has coefficient zero there. Consequently \(I=0\): the normal connection is logarithmic on the whole boundary.

Transfer that connection from \(M\) to \(L=M(G+T)\), using the meromorphic connection on \(\mathcal O_V(G+T)\) for which its canonical divisor section is horizontal. Its residues are

\[
r_i-g_i-t_i=-\frac{m_i}{m_s}.
\]

After taking the \(m_s\)-th tensor power and tensoring by \(\mathcal O_V(-Z)\), the residues cancel. A logarithmic connection with all residues zero is holomorphic; extension at the isolated crossing points follows in the smooth surface. This proves that

\[
U:=L^{\otimes m_s}\otimes\mathcal O_V(-Z)
\]

has a holomorphic flat connection, establishing (2).

If \(B\) is a rational tree, a sufficiently small neighborhood retracts onto a simply connected space. Then \(U\) is holomorphically trivial, and

\[
\mathcal O_V(Z)\simeq L^{\otimes m_s}.
\tag{14}
\]

For a boundary with nontrivial fundamental group, the flat factor \(U\) need not be trivial or have finite monodromy.

## The remaining line-bundle question

The conclusions above concern the complete compact boundary of the continued strong surface. The rational normalization and at most two original marked preimages from [Normalized Kupka vector field](normalized-kupka-vector-field.md) remain useful, but no bound on resolution branching is needed for (9)–(14).

Restriction of (2) gives

\[
\mathcal O_Z(Z)
\simeq L^{\otimes m_s}|_Z\otimes U^{-1}|_Z.
\tag{15}
\]

The componentwise degree-zero condition (4) does not prove torsion of either side on the full weighted divisor. Even when \(B\) is a rational tree, so that \(L|_B\simeq\mathcal O_B\) and \(U\simeq\mathcal O_V\), the restriction of \(L\) to the nonreduced \(Z\) can contain information not visible on \(B=Z_{\mathrm{red}}\). Formula (14) leaves precisely that information unresolved.

Proposition 4.10 cannot supply triviality of \(\mathcal O_Z(Z)\) here: its stronger scheme-level conclusion concerns an actual irregular divisor, whereas the preceding argument proves that the normal Bott irregular divisor is zero. Nor can the compact-surface version of Ueda theory be applied before obtaining an algebraic surface closure.

Thus the new forced alternative is an algebraic invariant prime or a compact numerical genus-one boundary with the explicit flat-line relation (15). Establishing torsion on the full weighted divisor, or another global way to algebraize that genus-one neighborhood, remains necessary. Canonicity is part of the residual setting but is not used to replace this missing assertion.
