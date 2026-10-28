# A universal primitive Serre curve

Date: 2026-10-28. Status: explicit construction and deductions with complete arguments, awaiting independent review. The rank-one deformation-finiteness problem remains unresolved.

## Result

Let \(X\) be a member of the [problem class](../input/56-calabi-yau-threefold-deformation-finiteness.md) with Picard number one, and let \(H\) be an ample line bundle generating the numerical divisor lattice. Write \(d=H^3=\eta(X)\). Torsion in the Picard group is allowed.

**Theorem.** There is a slope-stable locally free sheaf \(E\) of rank two with

\[
\det E\simeq\mathcal O_X(H),\qquad
c_2(E)=200H^2,\qquad h^0(X,E)=1.
\tag{1}
\]

Its nonzero section has a nonempty locally complete intersection zero curve \(C\) satisfying

\[
\omega_C\simeq\mathcal O_C(H),\qquad
HC=200d,\qquad p_a(C)=100d+1.
\tag{2}
\]

The constructed curve is a double ribbon on a smooth complete intersection. Reducedness, smoothability, and the existence of a smooth curve with the same property are not asserted.

Thus the primitive subcanonical lci curves required by [the Serre selector](stability-selector.md#an-unconditional-geometric-selector) exist on every rank-one member. Their existence is no longer a missing premise; a uniform genus bound is still missing.

For a fixed lift \(H\), define

\[
\gamma_H(X)=\min\{p_a(C):C\subset X\text{ nonempty lci of pure dimension one},\ \omega_C\simeq\mathcal O_C(H)\}.
\tag{3}
\]

The set is nonempty by the construction. The earlier stable Serre-bundle argument and (2) give

\[
\boxed{1+\frac{\eta(X)}8\le\gamma_H(X)\le1+100\eta(X).}
\tag{4}
\]

In particular, uniform boundedness of this minimum arithmetic genus is equivalent to the primitive-volume bound in rank one. This is a quantitative reformulation through actual curves, not an independent proof of that bound.

## Uniform section input

We use only one external positivity input for the construction: [Gallego–Purnaprajna, *Very Ampleness and Higher Syzygies for Algebraic Surfaces and Calabi–Yau Threefolds*, arXiv:alg-geom/9703036v3, Corollary A.1](https://arxiv.org/pdf/alg-geom/9703036v3), printed p. 43, makes every \(nH\), \(n\ge10\), very ample. The statement covers the present smooth case. Hence both \(10H\) and \(29H\) are available. The stronger smooth-case constants in their Corollary 1.10 are unnecessary here.

The monad and all its local-freeness, stability, and zero-locus assertions are proved below. They require no application of the supplied generalized abundance or minimal-model theorem. The construction is of the classical Ferrand-double type, but no historical existence assertion substitutes for its explicit maps.

## Monad construction

More generally, fix \(m\ge2\) such that \(mH\) is very ample and \((3m-1)H\) is globally generated. Choose sections

\[
s_0,s_1\in H^0(X,mH)
\]

whose common zero scheme \(Z\) is a smooth complete intersection curve. Choose

\[
q_1,q_2\in H^0(X,(3m-1)H)
\]

with no common zero on \(Z\). Such a choice exists: a general \(q_1\) has finitely many zeros on \(Z\), and global generation lets a general \(q_2\) avoid those points.

Set

\[
A=\mathcal O_X((1-2m)H),\qquad
B=\mathcal O_X((1-m)H)^{\oplus2}\oplus\mathcal O_X(mH)^{\oplus2},\qquad
D=\mathcal O_X(2mH).
\]

Consider the complex

\[
A\xrightarrow{\alpha}B\xrightarrow{\beta}D,
\qquad
\alpha=\begin{pmatrix}-s_1\\s_0\\-q_2\\q_1\end{pmatrix},
\qquad
\beta=\begin{pmatrix}q_1&q_2&s_0&s_1\end{pmatrix}.
\tag{5}
\]

The indicated degrees agree, and \(\beta\alpha=0\). The four sections have no common zero: outside \(Z\), one of \(s_0,s_1\) is nonzero, and on \(Z\), one of \(q_1,q_2\) is nonzero. Consequently \(\beta\) is surjective and \(\alpha\) embeds \(A\) as a line subbundle of \(K=\ker\beta\). Its cohomology

\[
E_m=K/\alpha(A)
\tag{6}
\]

is locally free of rank two. In K-theory, \([E_m]=[B]-[A]-[D]\). Expanding the Chern character gives

\[
\operatorname{ch}(E_m)
=2+H+\left(\frac12-2m^2\right)H^2
+\left(\frac16-m^2\right)H^3,
\]

and hence

\[
\det E_m\simeq\mathcal O_X(H),\qquad
c_2(E_m)=2m^2H^2,\qquad c_3(E_m)=0.
\tag{7}
\]

The determinant equality follows already from the actual line bundles in (5), not merely from numerical equivalence.

## Stability and the unique section

For every torsion line bundle \(T\) and every integer \(k\ge1\),

\[
H^0(X,E_m(-kH)\otimes T)=0.
\tag{8}
\]

Indeed, both \(H^0(A(-kH)\otimes T)\) and \(H^1(A(-kH)\otimes T)\) vanish. Negativity proves the former, while Serre duality and Kodaira vanishing prove the latter. The first two summands of \(B(-kH)\otimes T\) also have no sections. The two short exact sequences defining (6) therefore identify the left side of (8) with the kernel of

\[
H^0\bigl(X,\mathcal O_X((m-k)H)\otimes T\bigr)^{\oplus2}
\xrightarrow{(u,v)\mapsto s_0u+s_1v}
H^0\bigl(X,\mathcal O_X((2m-k)H)\otimes T\bigr).
\]

The Koszul resolution of the regular sequence \((s_0,s_1)\) identifies this kernel with \(H^0(X,\mathcal O_X(-kH)\otimes T)=0\).

A saturated rank-one subsheaf that destabilized \(E_m\) would have determinant \(\mathcal O_X(kH)\otimes T\) with \(k\ge1\), since \(\mu_H(E_m)=d/2\). Its map to the locally free \(E_m\) extends across codimension two to this determinant line bundle, contradicting (8). Thus \(E_m\) is slope-stable.

At \(k=0\) with \(T=\mathcal O_X\), the same argument uses \(m\ge2\) and gives

\[
H^0(X,E_m)\simeq\mathbf C.
\tag{9}
\]

Its generator is represented by

\[
v=(0,0,-s_1,s_0)\in H^0(X,B),
\tag{10}
\]

which lies in \(K\). It is nonzero in \(E_m\), since \(H^0(X,A)=0\).

## The actual zero scheme

Near \(Z\), work on a chart where \(q_1\) is a unit. Eliminating one coordinate using \(\beta\), and then quotienting by \(\alpha\), identifies the zero ideal of (10) with

\[
I_C=(s_0^2,\ q_1s_1-q_2s_0).
\tag{11}
\]

There is an analogous formula where \(q_2\) is a unit. Since \(s_0,s_1\) are local equations for a smooth codimension-two subvariety, (11) is generated by a regular sequence. Away from \(Z\), the section has no zero. Thus \(C\) is a nonempty lci curve supported on \(Z\), of multiplicity two. In particular its pure one-dimensional structure is verified locally, rather than inferred from its numerical class.

The nilpotent ideal is square zero, and there is an exact ribbon sequence

\[
0\longrightarrow\mathcal O_Z((2m-1)H)
\longrightarrow\mathcal O_C
\longrightarrow\mathcal O_Z
\longrightarrow0.
\tag{12}
\]

The conormal quotient \(I_Z/I_Z^2\to I_Z/I_C\) is given by \((q_1,q_2)\), whose degrees identify \(I_Z/I_C\) with the first term of (12).

Since \(C\) is the regular zero scheme of a section of the rank-two bundle \(E_m\), adjunction gives the global isomorphism

\[
\omega_C\simeq(K_X\otimes\det E_m)|_C\simeq\mathcal O_C(H).
\tag{13}
\]

Moreover \([C]=c_2(E_m)=2m^2H^2\), so

\[
HC=2m^2d,\qquad p_a(C)=m^2d+1.
\tag{14}
\]

One can also check the genus directly from (12). Adjunction gives \(p_a(Z)=m^3d+1\), while Riemann–Roch on \(Z\) gives

\[
\chi\bigl(\mathcal O_Z((2m-1)H)\bigr)=(m-1)m^2d.
\]

Their sum is \(\chi(\mathcal O_C)=-m^2d\), agreeing with (14).

Taking \(m=10\) proves (1)–(2). The lower inequality in (4) is the ordinary Bogomolov–Gieseker bound for the stable Serre bundle of any allowed \(C\), established in [the selector note](stability-selector.md#an-unconditional-geometric-selector). In particular \(\gamma_H(X)\) is the minimum of a nonempty set of integers bounded below, and is well-defined.

The unique section in (9) means that varying a section of this fixed bundle cannot replace the ribbon by a smooth curve. Deforming the bundle or moving to a different component of the Serre moduli problem is an additional operation. No such smoothing is proved here.

## A smooth-curve constraint

The geometry is more restrictive if a smooth connected primitive-subcanonical curve of genus \(g\) exists. In that case one also has

\[
\boxed{h^0(X,H)\le2g+1,\qquad 2d+c_2(X)H\le24g+12.}
\tag{15}
\]

To prove this, let \(E\) be its stable Serre bundle and set \(r=h^0(E)\), \(n=h^0(H)\). The Serre sequence gives \(r\ge n-g+1\), since \(H|_C=K_C\) has \(g\) sections.

No two linearly independent sections of \(E\) can be generically dependent. Their saturated rank-one image would extend to a line bundle with at least two sections. Stability and primitivity force its numerical coefficient to be at most zero; a negative line bundle has no sections, and a numerically trivial line bundle has at most one. Consequently the kernel of

\[
\bigwedge^2H^0(E)\longrightarrow H^0(\det E)=H^0(H)
\]

contains no decomposable two-vector. The projective dimension theorem applied to \(\operatorname{Gr}(2,r)\) then gives \(n\ge2r-3\). This is also immediate when the wedge map is injective or \(r\le1\). Combining the two inequalities gives \(n\le2g+1\); Riemann–Roch gives the second part of (15).

Equation (15) is not applied to the constructed ribbon. Its nilpotent ideal has many global sections, and the smooth-curve equality \(h^0(K_C)=g\) would be incorrect for it.

## Why simpler bundle constructions do not supply the selector

Two elementary comparisons isolate what the monad has to accomplish.

First, every split rank-two bundle with primitive odd determinant is infinitesimally rigid. Write it as

\[
\mathcal O_X(aH)\otimes T_1\ \oplus\ \mathcal O_X(bH)\otimes T_2,
\qquad a+b=1,
\]

with torsion \(T_i\). Since \(a\ne b\), the off-diagonal \(\operatorname{Ext}^1\) groups are first cohomology of line bundles of nonzero numerical degree; they vanish by Kodaira vanishing and Serre duality. The diagonal groups are \(H^1(\mathcal O_X)=0\). Thus deforming a split odd-determinant locally free seed cannot produce the stable bundle. This argument makes no general assertion about \(H^1\) of an arbitrary nontrivial torsion line bundle.

Second, reducing an evaluation construction to rank two leaves a top Chern defect. For odd \(m\) with \(mH\) very ample, choose three general sections and form

\[
0\longrightarrow\mathcal O_X(-mH)
\longrightarrow\mathcal O_X^{\oplus3}
\longrightarrow F_m\longrightarrow0.
\tag{16}
\]

Their common zero scheme has length \(m^3d\). The cokernel is torsion-free and reflexive: it is locally free away from that codimension-three scheme and has depth two there. It has

\[
c_1(F_m)=mH,\qquad c_2(F_m)=m^2H^2,\qquad c_3(F_m)=m^3d>0.
\]

Twisting by \(-(m-1)H/2\) gives primitive determinant and, by the same line-bundle vanishing argument, slope stability. However \(c_3\) is unchanged by twisting a rank-two sheaf. It therefore cannot become a locally free rank-two bundle in a flat deformation: that would require \(c_3=0\), while flat deformation preserves the Chern character. A stable reflexive object with the right determinant is insufficient.

This issue also appears in the scope of [Wu–Yau, *A Construction of Stable Bundles and Reflexive Sheaves on Calabi–Yau Threefolds*, arXiv:1405.5676v1, Theorem 2](https://arxiv.org/pdf/1405.5676v1). Their general theorem produces stable reflexive sheaves with \(c_1=0\) and positive \(c_3\) in rank two. Twisting preserves that \(c_3\) and changes the determinant by an even class. It does not provide the primitive locally free bundle used here. The explicit monad (5) instead has zero top Chern class and verifies local freeness directly.

## A low-degree rational curve does not automatically help

The ribbon mechanism needs a quotient of the actual conormal bundle. For a smooth curve \(R\subset X\), any lci double ribbon \(C\) on \(R\) with \(\omega_C=H|_C\) has conormal line

\[
L=I_R/I_C\simeq\omega_R\otimes\mathcal O_R(-H).
\tag{17}
\]

Indeed, the standard local ribbon duality gives \(\omega_C|_R\simeq\omega_R\otimes L^{-1}\). The embedding therefore requires a surjection \(N^*_{R/X}\to L\).

If \(R\simeq\mathbf P^1\), put \(\delta_0=HR>0\) and write

\[
N_{R/X}\simeq\mathcal O_{\mathbf P^1}(a)\oplus\mathcal O_{\mathbf P^1}(-2-a),\qquad a\ge-1.
\]

The second summand of \(N^*_{R/X}=\mathcal O(-a)\oplus\mathcal O(a+2)\) has no map to \(L=\mathcal O(-\delta_0-2)\). Thus a surjection must come from the first summand alone. A surjection between line bundles on \(\mathbf P^1\) is an isomorphism, so necessarily

\[
a=\delta_0+2.
\tag{18}
\]

For example, none of the usual normal types \((-1,-1)\), \((0,-2)\), or \((1,-3)\) meets this condition. Merely locating an ordinary flopping rational curve therefore does not produce a primitive subcanonical double of small genus. No assertion is made that (18) is sufficient for the global required ribbon.

## Remaining genus problem

The universal construction settles actual lci existence and provides stable vector bundles with a genuine section. Its curve degree and genus still scale with \(H^3\). Substitution in the selector inequality gives \(d\le800d\), which has no bounding force.

The next missing step can now be stated without an auxiliary existence qualification: bound \(\gamma_H(X)\) uniformly, or find a geometric process that decreases the genus of these primitive ribbons to a universal range while preserving the global dualizing-bundle identity and local complete intersection structure. A flat deformation of a fixed curve preserves its arithmetic genus, so smoothing alone cannot achieve that decrease. The split-bundle, evaluation-cokernel, and rational-curve calculations identify specific operations that do not supply it.

No universal genus bound, reduced primitive-subcanonical curve theorem, or new deformation-finiteness proof is claimed.
