# A global nilpotent lift forces a rigid elliptic surface

Date: 2026-11-01. Seventh-batch continuation. A nonzero pure quadratic normal form need not lift to a globally nilpotent endomorphism. Such a lift would force an actual decomposition $H=2A+B$, and, when its restriction to the witness is nonzero, a rigid effective surface smooth along the witness with elliptic self-intersection zero. In the Picard-one minimum-selector sector, every globally nilpotent degree-one endomorphism instead comes from the original nilpotent. These are conditional geometric restrictions, not a proof that the quadratic normal map is surjective. New deductions await separate mathematical review.

## Retained data

Use the smooth strict projective CY source, actual nef-big selector $H$, section atomicity, and smooth elliptic witness $C$ of [elliptic-serre-operation.md](elliptic-serre-operation.md):

$$
HC=1,\qquad L=H|_C=\mathcal O_C(p),\qquad
N=N_{C/X}\text{ semistable of degree zero},\qquad \det N=\mathcal O_C.
$$

Let

$$
0\longrightarrow\mathcal O_X\xrightarrow{s}\mathcal E
\longrightarrow I_C\longrightarrow0,\qquad \det\mathcal E=\mathcal O_X.
$$

Fix the determinant trivialization and its alternating pairing $\langle-,-\rangle$. The original nilpotent is $J(v)=\langle s,v\rangle s$, up to a fixed nonzero scalar. Consider an actual trace-free section

$$
K\in H^0(X,\mathcal End_0(\mathcal E)(H))
$$

which is globally nilpotent: $K^2=0$ as a morphism $\mathcal E\to\mathcal E(2H)$. This is stronger than nilpotence of $K|_C$.

## The eigenline factorization

**Proposition.** Either $K=hJ$ for some $h\in H^0(X,H)$, or there are effective divisors $A>0$ and $B\ge0$ with

$$
H\sim2A+B,
\tag{1}
$$

an actual section $v\in H^0(X,\mathcal E(A))$, and $w\in H^0(X,H-2A)$ such that

$$
K(z)=w\langle v,z\rangle v,\qquad
\operatorname{tr}(JK)=\pm w\langle s,v\rangle^2\ne0.
\tag{2}
$$

The sign depends only on the alternating-pairing convention. In the second case, $a=\langle s,v\rangle$ is a nonzero section of $\mathcal O_X(A)$ vanishing on $C$, and its divisor $A_s$ satisfies

$$
\operatorname{div}(\operatorname{tr}(JK))=2A_s+\operatorname{div}(w).
\tag{3}
$$

**Proof.** The generic kernel of nonzero nilpotent $K$ has rank one. Its saturation in $\mathcal E$ is reflexive, hence a line bundle $\mathcal O_X(D)$ because $X$ is smooth. If this kernel is the original saturated copy of $\mathcal O_X$, the symmetric rank-one expression for a trace-free nilpotent gives $K=hJ$.

Otherwise its composition with $\mathcal E\twoheadrightarrow I_C$ is nonzero. It supplies a nonzero section of $I_C(-D)$. Thus $A=-D$ is effective and nonzero; nonzeroness follows from $H^0(I_C)=0$. The eigenline inclusion is represented by $v\in H^0(\mathcal E(A))$.

Under $\mathcal End_0(\mathcal E)\simeq\operatorname{Sym}^2\mathcal E$, the generic nilpotent is a scalar multiple of $v^2$. Its coefficient is a priori a rational section of $H-2A$. The saturated eigenline is a subbundle at every codimension-one point, so this coefficient has no divisorial pole. Smoothness and Hartogs extension make it a global section $w\in H^0(H-2A)$. This gives (1)–(2). Since the two generic eigenlines differ, $\langle s,v\rangle\ne0$, and the trace formula is the rank-one matrix identity. It also gives (3). $\square$

Atomicity now forces

$$
h^0(X,A)=h^0(X,H-A)=1.
\tag{4}
$$

Indeed, both $A$ and $H-A=A+B$ are nonzero effective divisors. Applying atomicity to either complementary divisor bounds the other's section space by one. Thus $A_s$ is an actual rigid divisor, not a moving class inferred from numerical data.

## Intersection with the elliptic witness

**Lemma.** Every effective divisor $D$ on $X$ satisfies $DC\ge0$.

**Proof.** If $C$ is not contained in $D$, this is ordinary intersection positivity. Otherwise let $m$ be the first nonzero normal order of its defining section along $C$. Its leading term is a nonzero section of

$$
\mathcal O_C(D)\otimes\operatorname{Sym}^mN^*.
$$

The symmetric power is semistable of degree zero, so a negative-degree twist has no section. Therefore $\deg\mathcal O_C(D)=DC\ge0$. $\square$

Applying the lemma to (1), and using integrality and $HC=1$, gives

$$
\boxed{AC=0,\qquad BC=1.}
\tag{5}
$$

Suppose now that $K|_C\ne0$. Formula (2) then makes $v|_C$ a nonzero section of $N\otimes\mathcal O_C(A)$. By (5), this is a degree-zero semistable bundle, and such a section is nowhere zero. The regular Serre section identifies its differential along $C$ with the identity of $N$. Hence the first normal derivative of $a=\langle s,v\rangle$ is the nowhere-zero functional obtained by pairing with $v|_C$.

It follows that $A_s$ is smooth at every point of $C$, even though no smoothness away from $C$ has been proved. Its normal sequence is

$$
0\longrightarrow N_{C/A_s}\longrightarrow N
\longrightarrow\mathcal O_C(A_s)\longrightarrow0,
$$

and both line bundles have degree zero. In particular,

$$
\boxed{C^2_{A_s}=0,\qquad K_{A_s}\cdot C=0.}
\tag{6}
$$

For split normal data $N=P\oplus P^{-1}$ with $P^2\ne\mathcal O_C$, the nonzero section of $N\otimes\mathcal O_C(A)$ forces

$$
\mathcal O_C(A)\simeq P\quad\text{or}\quad P^{-1}.
\tag{7}
$$

Thus in the surviving three-torsion case, both normal lines in the flag $C\subset A_s\subset X$ have order three. This creates a different actual surface from a general member of $|H|$: the latter has elliptic self-intersection $-1$, whereas (6) has self-intersection zero.

Neither torsion of this surface normal bundle nor rigidity of $A_s$ proves that a multiple of $C$ moves on $A_s$. No surface fibration or global contraction is asserted.

## Picard-one consequence

Assume $\rho(X)=1$ and $H$ is the actual positive integral minimum. Its numerical class is the primitive positive generator: otherwise the smaller positive generator is represented by an ample integral line bundle of strictly smaller cube.

In (1), the effective nonzero $A$ has positive integral numerical coefficient, while effective $B$ has nonnegative coefficient. Thus $H=2A+B$ would express the primitive coefficient one as at least two, which is impossible. Consequently

$$
\boxed{\rho(X)=1\quad\Longrightarrow\quad
K^2=0\ \Longleftrightarrow\ K\in H^0(H)\,J.}
\tag{8}
$$

In particular, an actual degree-one lift of a nonzero pure normal quadratic cannot be globally nilpotent in this sector. Its determinant is a nonzero section of $2H$ whose restriction to $C$ is zero. Passing from normal nilpotence to global nilpotence would therefore impose a genuine geometric contradiction; the normal form alone does not justify that passage.

The distinction is relevant to the commutator analysis in [elliptic-positive-lifting.md](elliptic-positive-lifting.md). A pure normal generator surviving that calculation may have a nonzero global determinant, so its spectral double cover and the original source section system must retain that determinant. The eigenline factorization above does not remove the positive lifting obstruction or produce a smaller complete CY source divisor.
