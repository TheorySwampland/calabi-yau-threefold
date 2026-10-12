# Primitive polarization and second-jet cohomology

Date: 2026-10-12. Status: new tensor and jet-bundle vanishings using primitivity and the fixed second Chern degree. These give a conditional restriction on the dual second-jet kernel. They do not bound the primitive degree or establish generation by the Gaussian kernel.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, with

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H],
\qquad H\text{ very ample},
\qquad c_2(X)H=12,
\qquad d=H^3.
\]

Then

\[
\boxed{
d>140\quad\Longrightarrow\quad
H^1(X,\operatorname{Sym}^2T_X(-kH))=0
\quad\text{for every }k\ge1,
}
\tag{1}
\]

and

\[
\boxed{
d>162\quad\Longrightarrow\quad
H^1(X,\operatorname{End}_0T_X(-kH))=0
\quad\text{for every }k\ge1.
}
\tag{2}
\]

The same statements hold with \(T_X\) replaced by \(\Omega_X^1\). In particular, both conclusions apply to every remaining candidate with \(d\ge210\).

Write \(J^j(H)\) for the bundle of principal parts of order \(j\). Without any assumption on second-jet evaluation, (1) implies

\[
\boxed{
H^i\bigl(X,(J^2(H))^*\otimes H^{1-k}\bigr)=0
\quad(i=0,1;\ k\ge1),
\qquad d>140.
}
\tag{3}
\]

If the complete system of \(H\) spans second jets at every point, let

\[
0\longrightarrow M_2\longrightarrow V\otimes\mathcal O_X
\longrightarrow J^2(H)\longrightarrow0,
\qquad V=H^0(X,H).
\tag{4}
\]

Then

\[
\boxed{
V^*\xrightarrow{\sim}H^0(X,M_2^*),
\qquad H^0(X,M_2^*(-aH))=0\quad(a\ge1).
}
\tag{5}
\]

Thus every global linear functional on the second-jet kernel comes from the original section space, and none exists after a negative twist. Second-jet spanning is an explicit additional hypothesis only in (4)–(5); it has not been proved for the unresolved primitive candidates.

## Tensor stability

The finite fundamental group and restricted \(SU(3)\) holonomy used in [rank-one-extension.md](rank-one-extension.md) apply here. The representations

\[
\operatorname{Sym}^2\mathbf C^3,
\qquad \mathfrak{sl}_3(\mathbf C)
\]

are irreducible representations of \(SU(3)\). The induced Hermitian–Einstein connections therefore make \(\operatorname{Sym}^2T_X\) and \(\operatorname{End}_0T_X\) slope-stable of first Chern class zero. Their duals are stable as well. This follows directly from irreducible holonomy; the tensor interpretation and Calabi–Yau holonomy statement are also given in [Balaji–Kollár, *Holonomy Groups of Stable Vector Bundles*, Proposition 10, Proposition 41, and §5](https://ems.press/content/serial-article-files/41033?nt=1).

For a rank-three bundle \(T\) with \(c_1(T)=0\), the splitting principle gives

\[
\begin{array}{c|c|c}
E&\operatorname{rank}(E)&c_2(E)\\ \hline
\operatorname{Sym}^2T&6&5c_2(T)\\
\operatorname{End}_0T&8&6c_2(T).
\end{array}
\tag{6}
\]

For example, if the roots of \(T\) are \(x_1,x_2,x_3\) with sum zero, the six roots of its symmetric square are \(2x_i\) and \(x_i+x_j=-x_k\). Summing their squares gives the factor five. For the endomorphism bundle, use \(\operatorname{ch}(T)\operatorname{ch}(T^*)\); removing the trivial summand does not alter its positive Chern character.

The [primitive stable-extension lemma](rank-one-positive-module.md) says that, for a stable rank-\(r\) bundle \(E\) with numerical first Chern class zero,

\[
d>\frac{2(r+1)}r c_2(E)H
\quad\Longrightarrow\quad
H^1(X,E(-H))=0.
\tag{7}
\]

Its proof constructs a rank-\(r+1\) bundle from a nonzero extension of \(H\) by \(E\). Primitivity makes that extension stable, while its Bogomolov discriminant equals \(2(r+1)c_2(E)H-rd\). This is the precise use of the integral Picard generator; replacing \(H\) by an arbitrary multiple would invalidate the stability argument.

Substitution of (6) into (7) gives

\[
\frac{2\cdot7}{6}\cdot60=140,
\qquad
\frac{2\cdot9}{8}\cdot72=162.
\tag{8}
\]

This proves (1)–(2) initially for \(k=1\). The same calculation applies to the dual bundles.

To propagate, choose any smooth \(S\in|H|\). The earlier restriction theorem gives stability of \(T_X|_S\) once \(d>36\). Its symmetric square and traceless endomorphism bundle are polystable of slope zero: apply the induced Hermitian–Einstein connection on the surface. In particular, for either bundle \(E\) in (6),

\[
H^0(S,E|_S(-kH))=0\qquad(k\ge1).
\]

The restriction sequence gives injections

\[
H^1(X,E(-(k+1)H))
\hookrightarrow H^1(X,E(-kH)).
\tag{9}
\]

Together with (8), this proves all the asserted negative-twist vanishings. Stability of these tensor bundles on \(S\) is not required; their polystability is sufficient.

## Principal-part filtration

Put

\[
U_j=(J^j(H))^*\otimes H.
\]

Dualizing the standard locally free principal-part sequences and twisting gives

\[
0\longrightarrow\mathcal O_X\longrightarrow U_1
\longrightarrow T_X\longrightarrow0,
\tag{10}
\]

\[
0\longrightarrow U_1\longrightarrow U_2
\longrightarrow\operatorname{Sym}^2T_X\longrightarrow0.
\tag{11}
\]

All successive quotients have slope zero and are semistable. Hence \(U_1,U_2\) are semistable of slope zero, giving \(H^0(U_j(-kH))=0\) for \(k>0\).

Kodaira vanishing and Serre duality give \(H^1(\mathcal O_X(-kH))=0\). The earlier negative tangent vanishing and (1), inserted into (10)–(11), now imply

\[
H^1(X,U_2(-kH))=0\qquad(k\ge1).
\]

Since \(U_2(-kH)=(J^2(H))^*\otimes H^{1-k}\), this is (3). No splitting of (10) or (11) is claimed. Their extension classes belong to untwisted tensor groups; negative-twist vanishing does not kill these classes.

Under the additional spanning hypothesis, (4) is an exact sequence of vector bundles. Its dual is

\[
0\longrightarrow(J^2(H))^*
\longrightarrow V^*\otimes\mathcal O_X
\longrightarrow M_2^*\longrightarrow0.
\tag{12}
\]

Use (3) at \(k=1\) to obtain the first isomorphism in (5). Twisting (12) by \(-aH\), use (3) at \(k=a+1\) and \(H^0(\mathcal O_X(-aH))=0\) to obtain the second assertion. If jet evaluation is not surjective, the dual of its kernel sequence acquires extra terms; (12) must not be used in that case.

## Positive tensor and remaining gap

Serre duality turns (1)–(2) into

\[
H^2(X,\operatorname{Sym}^2\Omega_X^1(kH))=0,
\qquad
H^2(X,\operatorname{End}_0T_X(kH))=0
\qquad(k\ge1)
\tag{13}
\]

in their respective degree ranges. The corresponding \(H^3\) groups vanish by negative-slope stability. These statements do not imply vanishing of positive \(H^1\).

For an explicit numerical consequence, let \(q=h^{2,1}(X)\), so \(c_3(X)=2-2q\). The same roots used in (6) give

\[
\operatorname{ch}_3(\operatorname{Sym}^2\Omega_X^1)
=-\frac72c_3(X).
\]

Riemann–Roch therefore yields

\[
\begin{aligned}
h^0(\operatorname{Sym}^2\Omega_X^1(kH))
-h^1(\operatorname{Sym}^2\Omega_X^1(kH))
&=k^3d-54k+7q-7,\\
h^0(\operatorname{End}_0T_X(kH))
-h^1(\operatorname{End}_0T_X(kH))
&=\frac43k^3d-64k.
\end{aligned}
\tag{14}
\]

In particular, every remaining candidate forces

\[
h^0(\operatorname{Sym}^2\Omega_X^1(H))\ge d+7q-61.
\tag{15}
\]

This is a necessary supply of positive symmetric tensors, not an upper bound on it.

The whole Gaussian kernel has the actual differential factorization

\[
K\otimes\mathcal O_X\longrightarrow M_2\otimes H
\]

proved in [gaussian-second-jet.md](gaussian-second-jet.md). The present note adds cohomological constraints depending on both primitivity and \(c_2H=12\). However, (3) does not make the evaluation of second jets surjective, and even conditional (5) says nothing forcing or excluding generation of \(M_2\otimes H\) by this skew-symmetric space. Nor has the Legendrian projection produced a nonzero extension class in either of the groups killed by (1)–(2).

Thus the proposed next contradiction has a precise missing construction: an actual feature of the whole Gaussian kernel would have to produce a prohibited negative-twist tensor extension, or contradict (5) when its extra spanning hypothesis holds. The current factorization supplies neither. The primitive-degree problem remains open after these new vanishings.
