# A Bott residue criterion for a smooth ruled separatrix

## Result

The irrational ruled zero-restriction strong surface is necessarily smooth and geometrically ruled. More generally, the same conclusion holds for an incoming elliptic curve of cofactor multiplicity one whose normal Bott residue is \(s\notin\{1,3\}\), provided the global surface has only its chosen local branch along that curve.

This applies to the strong saddle-node residue \(s=0\), and to every propagated residue

\[
s=\frac{j}{j+1},\qquad j\geq0.
\]

The proof removes both possible defects of the surface: the Bott class excludes every blowup of its normalization, and the reciprocal residues at a generic conductor node exclude its remaining conductor section. It supplies an actual projective contraction to an elliptic curve in the original strong case. Contraction by itself does not establish abundance on the singular target.

These are derived conclusions with the proof below, pending independent review. The local single-branch hypothesis and the distinction between the normal bundle of a branch and that of the whole Cartier divisor are retained explicitly.

## Hypothesis

Let \(X\) be a smooth projective complex threefold with \(K_X\simeq\mathcal O_X\), let \(\mathcal F\) be a nondicritical codimension-one foliation with normal line bundle \(N\), and let \(A\subset X\) be an invariant prime surface. Let

\[
g:T\longrightarrow A
\]

be the minimal resolution of its normalization. Assume \(T\) is irrational ruled and

\[
L=g^*N\equiv0.
\tag{1}
\]

Suppose \(C\subset T\) is a smooth elliptic curve, mapping isomorphically onto a curve along which \(A\) has only its chosen smooth local branch, and satisfying

\[
C^2=K_T\cdot C=0,\qquad
N_{C/T}\text{ is torsion},\qquad
L|_C\simeq\mathcal O_C.
\tag{2}
\]

Require the effective adjunction/cofactor identities

\[
M:=g^*\mathcal O_X(A)\simeq\mathcal O_T(K_T+\Gamma),
\qquad
L\simeq\mathcal O_T(K_T+C+E),
\tag{3}
\]

where \(E,\Gamma\) are effective integral divisors,

\[
C\not\subset\operatorname{Supp}E,\qquad
0\leq\Gamma\leq E.
\tag{4}
\]

Thus the incoming curve has total boundary coefficient one, and no conductor lies along it. Assume the meromorphic flat normal Bott connection on \(M\) is holomorphic off \(C\cup\operatorname{Supp}E\), has a logarithmic pole or a removable singularity along \(C\), and has constant residue \(s\) there. The convention is

\[
\nabla=d+\alpha,\qquad
\deg P=-\sum\operatorname{Res}(\nabla|_P)
\tag{5}
\]

for a meromorphic connection on a line bundle \(P\) over a compact curve. In a branch-normal coordinate \(u\), horizontal normal variations satisfy \(du+u\alpha=0\). All residues below use this convention; they are not identified with a differently signed index convention.

These hypotheses are supplied for the strong saddle-node by [the ruled-section construction](kupka-ruled-section-pencil.md), with \(s=0\). They also hold for a cofactor-one nondegenerate incoming separatrix whenever the indicated single-branch condition has been established.

**Theorem.** If \(s\notin\{1,3\}\), then \(g\) identifies \(T\) with \(A\), and \(A\) is geometrically ruled over an elliptic curve. The curve \(C\) is a section, and

\[
E=H,\qquad \Gamma=0,\qquad
K_A+C+H\sim0,
\tag{6}
\]

where \(H\) is another smooth elliptic section disjoint from \(C\). In particular \(N|_A\simeq\mathcal O_A\).

## Ruling degree

Let \(\pi:T\to B\) be its ruling. An elliptic curve cannot lie in a ruling fiber, all of whose components are rational. Riemann–Hurwitz therefore makes \(B\) elliptic and \(C\to B\) finite étale. For a general ruling fiber \(\ell\), put \(d=C\cdot\ell\).

Intersecting (3) with \(C\) and \(\ell\) gives

\[
E\cdot C=0,\qquad E\cdot\ell=2-d.
\tag{7}
\]

Consequently \(C\) and \(E\) are disjoint and \(d\in\{1,2\}\).

If \(d=2\), the purely surface-theoretic lemma in [the bisection exclusion](kupka-bisection-exclusion.md) applies to \(K_T+C+E\equiv0\): \(T\) is geometrically ruled and \(E=0\). Equation (4) gives \(\Gamma=0\). The normal connection on \(M=K_T\), restricted to a general ruling fiber, has only its two intersections with \(C\) as possible poles, each with residue \(s\). Thus

\[
-2=\deg(M|_\ell)=-2s.
\]

This would require \(s=1\). Hence \(d=1\) under the theorem's hypothesis, so \(C\) is a section and \(E\cdot\ell=1\).

Numerical triviality now strengthens to \(L\simeq\mathcal O_T\). Indeed, \(\operatorname{NS}(T)\) is torsion free and

\[
\operatorname{Pic}^0(T)=\pi^*\operatorname{Pic}^0(B)
\longrightarrow\operatorname{Pic}^0(C)
\]

is an isomorphism. Equation (2) therefore detects \(L\) as trivial. In particular

\[
K_T+C+E\sim0.
\tag{8}
\]

## The boundary supports the incoming class

Write \(E_i\) for the components of \(\operatorname{Supp}E\). The residue identity for a flat rank-one meromorphic connection gives

\[
c_1(M)+s[C]\in
\operatorname{Span}_{\mathbf C}\{[E_i]\}
\quad\text{in }H^2(T,\mathbf C).
\tag{9}
\]

One can obtain this either from the global degree-two residue identity or by first working on \(T\setminus\operatorname{Supp}E\), where the sole pole is the logarithmic pole on \(C\), and then applying divisor-support localization. Irregular poles on \(E\) do not change the support assertion. The sign agrees with (5).

On the other hand, (3), (4), and (8) give

\[
[M]=-[C]-[E]+[\Gamma].
\]

Since \(s\ne1\), equation (9) implies

\[
[C]\in\operatorname{Span}_{\mathbf C}\{[E_i]\}.
\tag{10}
\]

The classes involved are integral. Solving the resulting rational linear system shows that its complex span can also be replaced by its rational span. No rationality assumption on \(s\) is required for this step.

The exact line-bundle residue identity is [Pereira, *Closed meromorphic 1-forms*, Theorem 3.3](https://arxiv.org/html/2206.09745#S3.SS2); its logarithmic version is Proposition 3.4. Both give \(c_1(M)=-c_1(\operatorname{Res}\nabla)\), with the convention in (5).

## No blowup survives

Every ruling \((-1)\)-curve \(R\) is disjoint from \(C\). If \(R\) is a component of \(E\), this follows from (7). Otherwise

\[
-1+C\cdot R+E\cdot R=0
\]

and both last terms are nonnegative integers. If \(C\cdot R=1\), then \(E\cdot R=0\), so every component \(E_i\) has zero intersection with \(R\). Equation (10) would then give \(C\cdot R=0\), a contradiction. Thus \(C\cdot R=0\) in every case.

Contract such curves successively. The effective boundary, the anticanonical relation (8), and the class-span relation (10) all push forward; the section's self-intersection remains zero because the contractions avoid it. This produces a contraction

\[
p:T\longrightarrow T_0
\tag{11}
\]

to a geometrically ruled surface which is an isomorphism near the section \(C\). At each nonminimal stage a reducible ruling fiber contains a \((-1)\)-curve, so the process terminates on such a model.

Write \(C_0=p(C)\) and \(E_0=p_*E\). The divisor \(E_0\) is disjoint from \(C_0\) and has ruling degree one. It contains no ruling fiber, because such a fiber meets \(C_0\). Therefore

\[
E_0=H_0
\]

is a single section of coefficient one. It is smooth, disjoint from \(C_0\), and has square zero.

Now reconstruct \(T\) from \(T_0\) by the point blowups inverse to (11). At every stage the pushforward of \(E\) is effective, and the relation \(K+C+E\sim0\) persists. At a blowup \(q:T_i\to T_{i-1}\) with exceptional curve \(R\), the center is disjoint from \(C\), and the boundary transforms as

\[
E_i=E_{i-1}^{\mathrm{str}}
+\bigl(\operatorname{mult}_{q(R)}E_{i-1}-1\bigr)R.
\tag{12}
\]

Starting from the smooth coefficient-one section \(H_0\), effectivity forces the first center to lie on \(H_0\); the new exceptional coefficient is then zero. Inductively every center lies on the current strict transform of that smooth section, and every new exceptional coefficient is again zero. Hence

\[
E=H,\qquad H^2=-n,
\tag{13}
\]

where \(n\) is the number of blowups and \(H\) is the strict transform of \(H_0\).

Equation (10) now says that the nonzero class \([C]\) is a scalar multiple of \([H]\). Since \(C^2=0\), equation (13) forces \(n=0\). Thus \(T\) itself is geometrically ruled, \(E=H\), and \(C,H\) are disjoint smooth square-zero sections.

There are no resolution-exceptional curves left. Indeed, on this ruled surface any irreducible curve other than \(C\) has nonnegative intersection with both \(C\) and a ruling fiber; in the basis of these two classes its square is nonnegative. An exceptional curve of a birational surface morphism would belong to a negative-definite configuration. Therefore \(g\) is the finite normalization map.

## No conductor survives

Equations (4) and (13) leave only

\[
\Gamma=0\quad\text{or}\quad\Gamma=H.
\tag{14}
\]

Suppose \(\Gamma=H\). This is now the actual conductor divisor of the normalization. Its coefficient one implies that a generic point of its image is an ordinary transverse double point of \(A\). Here is the local numerical reason: for a reduced transverse plane-curve germ, the conductor exponent on branch \(i\) is

\[
2\delta_i+\sum_{j\ne i}I(C_i,C_j).
\]

Exponent one forces a smooth branch meeting exactly one other smooth branch transversely. The formula is recorded in [Almirón–Hernandes, equation (2.4) and Example 2.8](https://link.springer.com/article/10.1007/s00209-026-03950-8). Applied to the unique conductor component here, it gives two paired local lifts, both belonging to the same connected elliptic curve \(H\).

Let \(r_H\) be the residue of the meromorphic flat connection on \(M\) along \(H\). Flatness makes this residue locally constant on its smooth generic locus, hence constant on the irreducible curve \(H\). A general ruling fiber meets \(C\) and \(H\) once each and has

\[
\deg(M|_\ell)=(K_T+H)\cdot\ell=-1.
\]

The degree-residue identity gives

\[
r_H=1-s.
\tag{15}
\]

At a generic conductor double point, choose coordinates with \(A=(uv=0)\), and a coordinate \(z\) along its double curve. Invariance of both branches writes a local defining form as

\[
\omega=a\,v\,du+b\,u\,dv+uv\,c\,dz.
\tag{16}
\]

The functions \(a,b\) are units at a general point: the conductor already accounts for the full coefficient one of \(H\) in (3), so the residual cofactor has no zero there. Put \(q=b/a\) on the double curve.

On the branch \(u=0\), the normal equation in the branch coordinate is

\[
du+q\,u\,\frac{dv}{v}+\frac ca\,u\,dz=0.
\]

However, the line bundle \(M\) is the normal line of the whole Cartier divisor with equation \(f=uv\). Writing the variation in the \(f\)-frame changes its connection form by \(-d\log v\). Its residue is therefore \(q-1\). On the other branch the same calculation gives \(q^{-1}-1\).

Both lifts belong to the same \(H\), so (15) requires

\[
q-1=q^{-1}-1=1-s.
\tag{17}
\]

Thus \(q=q^{-1}=2-s\), and \(s\in\{1,3\}\). This contradicts the theorem's assumption. Hence \(\Gamma=0\).

The vanishing conductor divisor makes \(A\) normal in codimension one. As a Cartier hypersurface in a smooth threefold, \(A\) is Cohen–Macaulay and satisfies \(S_2\); Serre's criterion therefore makes it normal everywhere. Its finite normalization map is consequently an isomorphism. Thus \(A=T\) is smooth and geometrically ruled, and (6) follows. On this smooth surface the outgoing residue along \(H\) is

\[
s_H=2-s,
\tag{18}
\]

by restricting \(M=K_A\) to a ruling fiber of degree \(-2\).

## Incoming branch in a propagation

The theorem requires the global prime to be locally its chosen branch along \(C\). For the original strong saddle-node, [the ruled-section note](kupka-ruled-section-pencil.md) already excludes return along the weak branch by its higher boundary coefficient.

For a propagated nondegenerate curve, there is a different direct reason when the predecessor surface is globally smooth. Let \(A_{\mathrm{old}}\) be that surface, and let \(A_{\mathrm{new}}\) be the algebraic closure of the other local separatrix. The two closures are distinct: a smooth \(A_{\mathrm{old}}\) cannot contain the other surface germ. If \(A_{\mathrm{new}}\) had an additional branch along \(C\), the two-separatrix local model makes it the branch of \(A_{\mathrm{old}}\). Its Zariski closure would force \(A_{\mathrm{new}}=A_{\mathrm{old}}\), a contradiction.

Thus this propagation supplies the single-branch premise. The theorem does not by itself exclude a return for an arbitrary incoming prime without such a predecessor.

## Actual contraction and its limit

For the original strong surface, smoothness and geometric ruledness now make the previously conditional contraction available:

\[
\varphi:X\longrightarrow Y,\qquad
\varphi(A)=B,
\qquad
\varphi|_A=\pi:A\longrightarrow B.
\tag{19}
\]

It is a projective extremal divisorial contraction and the center \(B\) is the same smooth elliptic ruling base. This is [Filipazzi–Hacon–Svaldi, *Boundedness of elliptic Calabi–Yau threefolds*, Lemma 5.1](https://ems.press/content/serial-article-files/47769#page=40). Thus the nonnormal conic-bundle alternative and a rational contraction center do not occur for this strong surface.

If the ambient \(N\) is nef, some positive multiple descends to a line bundle on \(Y\). Apply relative basepoint freeness to \((X,\varepsilon A)\), with \(0<\varepsilon\ll1\): \(N\) is numerically trivial on every contracted curve, and

\[
qN-(K_X+\varepsilon A)
=qN-\varepsilon A
\]

is relatively ample for \(q>0\). Relative generation and connected fibers give \(N^{\otimes q}\simeq\varphi^*N_Y\) after choosing a divisible \(q\). Since \(N|_A\simeq\mathcal O_A\) and the ruling has a section, \(N_Y|_B\simeq\mathcal O_B\).

This is crepant, so \(Y\) is canonical rather than terminal along its curve of singularities. Pullback preserves the numerical, Iitaka, and nef dimensions of the descended class. The topological Euler characteristic is unchanged:

\[
e(X)-e(Y)=e(A)-e(B)=2e(B)-e(B)=0.
\tag{20}
\]

Thus descent retains the residual \(\nu=1,\ n=3,\ \kappa=-\infty\) problem if it was present on \(X\). Neither the numerical condition \(c_2(X)\cdot N=0\) nor contraction alone supplies effectivity on \(Y\) in this note. The substantive new conclusion is the smooth ruled geometry and its conductor exclusion; further consequences can use (18) on the smooth original threefold.
