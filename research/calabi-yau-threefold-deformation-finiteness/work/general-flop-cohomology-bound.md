# A cohomology bound from dual cone reduction

Date: 2026-10-22. Status: general deductions, including an exact higher-cohomology calculation and a sufficient condition bounding all smooth models of one seed. The unrestricted proposition is not proved. The new deductions remain subject to independent review.

The class and smooth deformation relation are those of the input problem. This continues [the Chern-budget reduction](general-polarization-reduction.md), whose notation is retained. The aim is to bound the correction after choosing a good birational identification, rather than merely to introduce another equivalent invariant.

## Result

Three concrete advances are obtained.

* For every big movable integral divisor \(D\) on a smooth strict Calabi–Yau threefold, \(H^2(X,mD)=0\) for all \(m>0\). Thus the previous formula for \(h^1-h^2\) is an exact formula for \(h^1\).
* A finite collection of birational selfmaps of a fixed polarized seed can give a uniform bound for the **minimized** Chern height, provided they decrease every boundary functional of the dual movable cone somewhere on the orbit of the polarization. This is a sufficient condition formulated using the seed; it does not assume the full cone conjecture or a finite list of target models.
* If minimized Chern height escapes, there is a limiting reduced dual functional touching a nonbig boundary direction of the movable cone. The difficult case is the absence of a uniform way to decrease such boundary functionals.

An explicit existing Calabi–Yau also shows that first-cohomology corrections can grow without bound on a single fixed variety with a fixed section ring if arbitrary birational markings are permitted. This rules out a bound depending only on the bounded polarized seed for every marking. It does not rule out the minimized bound.

## Exact vanishing on a movable divisor

Let
\[
X\xrightarrow{f}W\xleftarrow{f^+}X^+
\]

be one extremal \(D\)-negative flop, where \(D\) is Cartier, and write \(D^+\) for its strict transform. Fix \(m>0\). Both small contractions identify the line bundles away from the finitely many contracted points. Their pushforwards are therefore the same rank-one reflexive sheaf

\[
\mathcal F=f_*\mathcal O_X(mD)
=(f^+)_*\mathcal O_{X^+}(mD^+)
\tag{1}
\]

on \(W\). To justify reflexivity here, sections of a line bundle on a smooth variety extend across a codimension-two subset; applying this to the exceptional curves identifies either pushforward with extension of its restriction from the common isomorphism locus.

Since \(D^+\) is \(f^+\)-ample and \(K_{X^+}\simeq\mathcal O_{X^+}\), relative Kawamata–Viehweg vanishing gives

\[
R^j(f^+)_*\mathcal O_{X^+}(mD^+)=0\qquad(j>0).
\tag{2}
\]

On the other side, \(R^j f_*\mathcal O_X(mD)=0\) for \(j\ge2\), because the fibers have dimension at most one, while \(R^1f_*\mathcal O_X(mD)\) is supported at finitely many points. The Leray spectral sequence gives the exact segment

\[
\begin{aligned}
0&\longrightarrow H^1(W,\mathcal F)
\longrightarrow H^1(X,mD)
\longrightarrow H^0(W,R^1f_*\mathcal O_X(mD))\\
&\longrightarrow H^2(W,\mathcal F)
\longrightarrow H^2(X,mD)\longrightarrow0.
\end{aligned}
\tag{3}
\]

In particular \(H^2(X,mD)\) is a quotient of \(H^2(X^+,mD^+)\), by (2).

For big movable \(D\), use a finite sequence of directed flops making its transform \(D'\) big and nef. Vanishing on the final model gives \(H^2(X',mD')=0\). Applying (3) backwards proves

\[
\boxed{H^2(X,mD)=0\quad\text{for every }m>0.}
\tag{4}
\]

At every step in that backwards induction, the last nonzero term in (3) is zero, so first cohomology increases by the length of the finitely supported \(R^1\)-sheaf. Consequently

\[
h^1(X,mD)=\sum_i
\operatorname{length}R^1(f_i)_*\mathcal O_{X_i}(mD_i).
\tag{5}
\]

Existence and smoothness of the directed-flop sequence, and the local cubic/Chern formulas, are the same established inputs used in [the preceding note](general-polarization-reduction.md#flop-calculation), recorded in [Wilson, §1](https://arxiv.org/html/1706.01268#S1). No global fundamental-group assumption is used by (1)–(5).

Let \(q_j\) be the positive integral local weights of that sequence, counted with virtual multiplicity, and put

\[
S=\sum_jq_j=\frac{c_2(X)D-c_2(X')D'}2,\qquad
G=\sum_jq_j^3=\operatorname{vol}(D)-D^3.
\]

Riemann–Roch, invariant section spaces, and (4) now give the exact identities

\[
\boxed{h^1(X,mD)=\frac{m^3G-mS}{6}
=\sum_j\frac{m^3q_j^3-mq_j}{6}.}
\tag{6}
\]

Thus the local lengths in (5) are not invisible error terms: at a single flop they are precisely the corresponding summands in (6).

## The unit contribution

At the first and second twists,

\[
h^1(X,D)=\sum_j\frac{q_j^3-q_j}{6},
\qquad
h^1(X,2D)=S+8h^1(X,D).
\tag{7}
\]

In particular \(h^1(X,D)=0\) if and only if every contribution has \(q_j=1\), including the case of an empty sequence. This condition does not imply nefness. By contrast \(h^1(X,2D)=0\) forces an empty sequence, as proved in the preceding note.

The contributions with \(q_j\ge2\) satisfy

\[
\sum_{q_j\ge2}q_j\le2h^1(X,D),
\tag{8}
\]

because \(q^3-q\ge3q\) for integral \(q\ge2\). Therefore, if an attempted argument bounds only \(h^1(X,D)\), the remaining possible unbounded correction is exactly an unbounded number of unit contributions. There is no cancellation from \(H^2\).

For the same divisor, (6) and \(S\le G\le S^3\) give

\[
S\le h^1(X,2D)\le\frac{4S^3-S}{3}.
\tag{9}
\]

Fix a polarized seed \((Z,H)\) and define

\[
\lambda_H(X)=
\min_{\phi:X\dashrightarrow Z}
\bigl(c_2(X)\phi^*H-c_2(Z)H\bigr),
\]

\[
\beta_H(X)=
\min_{\phi:X\dashrightarrow Z}
h^1(X,2\phi^*H).
\]

Both minima exist in the nonnegative integers, and \(\lambda_H\) is even. Choosing a marking minimizing the Chern height in the upper bound of (9), and using its lower bound for every marking, proves directly

\[
\boxed{\frac{\lambda_H(X)}2
\le\beta_H(X)
\le\frac{\lambda_H(X)^3-\lambda_H(X)}6.}
\tag{10}
\]

The upper bound is attained as a bound for the same marking that minimizes the Chern height; it does not require a prior finiteness theorem for models.

## A dual cone bound

Let

\[
V=N^1(Z)_{\mathbb R},\qquad
C=\overline{\operatorname{Mov}}(Z),\qquad
G_Z=\operatorname{Bir}(Z),
\]

and let \(C^*\subset V^*\) be the dual cone of nonnegative functionals on \(C\). The cone \(C\) is closed, pointed and full dimensional, and \(H\in\operatorname{int}C\).

For a marked model \(\phi:X\dashrightarrow Z\), transport the Chern form to \(V\):

\[
\ell_\phi(v)=c_2(X)\phi^*v.
\tag{11}
\]

Two properties give a useful bound independently of detailed wall geometry.

**Positivity.** \(\ell_\phi\in C^*\). Indeed, Chern degree is nonnegative on big movable rational classes by the directed-flop formula and nef Chern nonnegativity, and these classes are dense in \(C\).

**Contact.** There exists \(A\in\operatorname{int}C\), ample on the marked model \(X\), such that

\[
\ell_\phi(A)\le c_0(A),\qquad
c_0(v)=c_2(Z)v.
\tag{12}
\]

In fact this holds for every class ample on \(X\): run the \(A\)-directed sequence from \(Z\) to its ample model \(X\); Chern degree decreases along that sequence. Thus the transported Chern form cannot dominate the seed's Chern form everywhere on \(C\).

Choose a marking attaining the minimum in \(\lambda_H(X)\). Composing it with birational selfmaps of \(Z\) gives the reduction inequalities

\[
\ell_\phi(g^*H)\ge\ell_\phi(H)
\qquad(g\in G_Z).
\tag{13}
\]

The existence of this minimizing marking is arithmetic: its values are nonnegative integers. It does not assume a fundamental domain.

**Theorem.** Suppose there are finitely many \(g_1,\ldots,g_r\in G_Z\) such that every nonzero \(\ell\in\partial C^*\) satisfies

\[
\ell(g_j^*H)<\ell(H)
\quad\text{for at least one }j.
\tag{14}
\]

Then the minimized Chern height, and hence the minimized doubled first cohomology, is uniformly bounded on every smooth projective birational model of \(Z\). In particular this birational orbit contains only finitely many isomorphism classes.

**Proof.** Consider the normalized reduced set

\[
R=\{\ell\in C^*:\ell(H)=1,\quad
\ell(g_j^*H)\ge1\text{ for }1\le j\le r\}.
\tag{15}
\]

Since \(H\in\operatorname{int}C\), the slice \(\{\ell\in C^*:\ell(H)=1\}\) is compact. The set \(R\) is closed in that slice, and (14) ensures \(R\subset\operatorname{int}C^*\). If \(R\) is empty, every minimizing Chern form must be zero, which already gives the desired bound. Otherwise choose any norm on \(V\), and set

\[
K=C\cap\{v:\|v\|=1\},\qquad
\epsilon=\min_{\ell\in R,\ v\in K}\ell(v)>0,
\qquad
M=\max_{v\in K}c_0(v).
\tag{16}
\]

For a minimizing marking with \(\ell_\phi(H)>0\), the normalized form \(\ell_\phi/\ell_\phi(H)\) belongs to \(R\). Normalize the contact class in (12) to lie in \(K\). It follows that

\[
\epsilon\,\ell_\phi(H)
\le\ell_\phi(A)
\le c_0(A)\le M.
\]

Therefore

\[
\boxed{\min_\phi c_2(X)\phi^*H\le M/\epsilon.}
\tag{17}
\]

If \(\ell_\phi(H)=0\), the required bound already holds. Equation (10) bounds \(\beta_H(X)\). The fixed-orbit criterion of [the preceding note](general-polarization-reduction.md#exact-criterion-for-one-birational-orbit) gives finiteness of isomorphism classes. \(\square\)

The assumption is a finite certificate on the seed's selfmaps and its dual movable cone. The proof never requires these maps to move every nef chamber into a chosen rational polyhedral cone. The condition is sufficient, not asserted for arbitrary seeds and not equivalent to the cone conjecture.

For a bounded collection of polarized seeds, the same argument works uniformly if \(H^3\), \(M/\epsilon\), and \(c_0(H)\) are uniformly bounded after the corresponding markings and cone normalizations. Bounded seed volume alone does not supply a positive lower bound on \(\epsilon\).

## A quantitative hyperbolic case

The criterion gives an explicit bound in any Picard-rank-two situation with a selfmap \(f\) preserving the two movable boundary rays and acting on their generators by

\[
f^*u_+=\rho u_+,\qquad
f^*u_-=\rho^{-1}u_-,
\qquad \rho>1.
\tag{18}
\]

Write \(H=\alpha u_++\beta u_-\), with \(\alpha,\beta>0\). The two dual boundary rays are decreased by \(f^{-1}\) and \(f\), respectively, so (14) holds with these two maps.

For a minimizing Chern form put

\[
a=\alpha\ell_\phi(u_+),\qquad b=\beta\ell_\phi(u_-).
\]

Applying (13) to \(f^{\pm1}\) yields

\[
\rho^{-1}\le a/b\le\rho.
\tag{19}
\]

In particular both coordinates are positive unless the entire Chern form vanishes. Put \(p=\alpha c_0(u_+)\) and \(q=\beta c_0(u_-)\), which are nonnegative. The contact inequality, in the two positive coordinates, implies \(a\le p\) or \(b\le q\): otherwise \(\ell_\phi>c_0\) throughout the nonzero cone. Combining this with (19) gives

\[
\boxed{
\min_\phi c_2(X)\phi^*H
=a+b
\le(1+\rho)\max\{p,q\}
\le(1+\rho)c_2(Z)H.
}
\tag{20}
\]

Thus a single hyperbolic birational selfmap gives an explicit Chern-height bound for every smooth model, without an additional assumption about how many chambers occur. This is a quantitative route to the already-known finite-model conclusion in the infinite-birational-group rank-two setting; it is not a new construction classification.

## The necessary boundary escape

Suppose, instead, that there is a sequence of pairwise nonisomorphic smooth models with \(\lambda_H(X_n)\to\infty\). Choose minimizing markings, write \(\ell_n\) for their Chern forms, and normalize

\[
\widehat\ell_n=\ell_n/\ell_n(H).
\]

These lie in the compact slice \(\{\ell\in C^*:\ell(H)=1\}\). Choose an ample-on-\(X_n\) contact class \(A_n\), normalize it to unit norm, and pass to a subsequence so that

\[
\widehat\ell_n\to\ell_\infty,\qquad A_n\to A_\infty\in K.
\]

Equations (12)–(13) imply

\[
\ell_\infty(H)=1,\qquad
\ell_\infty(g^*H)\ge1\quad(g\in G_Z),\qquad
\ell_\infty(A_\infty)=0.
\tag{21}
\]

In particular \(\ell_\infty\in\partial C^*\). Moreover \(A_\infty\) is nonbig: otherwise local finiteness of the marked minimal-model chamber decomposition inside the big cone would put infinitely many distinct chambers through a compact neighborhood of \(A_\infty\). A common ample point identifies its ample model uniquely, so pairwise nonisomorphic models really give distinct marked chambers. The needed local finiteness is the standard threefold big-movable chamber property used in [the prior orbit note](rank-two-orbit.md), not a statement about finiteness at a nonbig boundary.

Thus any actual escape supplies the touching pair

\[
\boxed{
\ell_\infty\in\partial C^*,\quad
0\ne A_\infty\in\partial C,\quad
\operatorname{vol}(A_\infty)=0,\quad
\ell_\infty(A_\infty)=0,
}
\tag{22}
\]

with the global reduction inequalities in (21). This strengthens a bare statement that some numerical height becomes large.

There are substantive limits to (14). If the image of \(G_Z\) is finite and \(\dim V>1\), take any dual boundary functional and minimize it over the finite orbit of \(H\); the resulting marked functional is reduced on the boundary. Thus no certificate (14) can exist. More generally, if \(C^*\) has a nonzero rational boundary functional, integrality makes its positive values on \(G_ZH\) attain a minimum, and again some group translate is a reduced boundary functional. The criterion therefore does not settle the finite-group or rational-boundary case.

The limit \(A_\infty\) in (22) need not be rational or nef on any fixed model. The later [Chern-height descent](general-exceptional-selection.md#rational-boundary-descent) now shows that, if it is rational, membership in the closed movable cone suffices to reach a nef class on a smooth model, without assuming effectivity. The accepted semiampleness input then supplies a moving multiple and a fibration there. Control of all horizontal flops remains separate, and no rationality of \(A_\infty\) is asserted in (22).

## A fixed-seed obstruction for arbitrary marking

The failure of a bound before minimization is geometric, not merely a formal possibility. Use Oguiso's existing smooth strict Calabi–Yau threefold \(Z\), a general \((1,1),(1,1),(2,2)\) complete intersection in \(\mathbb P^3\times\mathbb P^3\). His [Proposition 6.1 and Lemmas 6.2–6.5](https://arxiv.org/html/1206.1649v3#S6) give a birational selfmap \(f\) acting, in the two hyperplane classes, by

\[
f^*=
\begin{pmatrix}35&6\\-6&-1\end{pmatrix},
\qquad \rho=17+12\sqrt2.
\tag{23}
\]

This single already-established example is used only to test the proposed general bound. Put \(H=h_1+h_2\), \(D_n=(f^n)^*H\), and \(t_n=\rho^n+\rho^{-n}\). Every graded section ring \(R(Z,D_n)\) is isomorphic to \(R(Z,H)\), and every underlying variety is the same \(Z\).

The ambient intersection calculation gives

\[
F(a,b)=(ah_1+bh_2)^3
=2a^3+18a^2b+18ab^2+2b^3,
\]

\[
c_2(Z)=h_1^2+6h_1h_2+h_2^2,\qquad
c_2(Z)(ah_1+bh_2)=44(a+b).
\tag{24}
\]

The matrix (23) now gives, by diagonalization or its recurrence of trace \(34\),

\[
H^3=40,\qquad c_2(Z)H=88,
\]

\[
c_2(Z)D_n=44t_n,\qquad
D_n^3=21t_n-(\rho^{3n}+\rho^{-3n})
=24t_n-t_n^3.
\tag{25}
\]

Consequently

\[
S_n=22(t_n-2),\qquad
G_n=t_n^3-24t_n+40,
\]

\[
\boxed{
h^1(Z,2D_n)
=\frac{4t_n^3-118t_n+204}{3}\longrightarrow\infty.
}
\tag{26}
\]

For example \(t_1=34\), \(D_1^3=-38488\), and \(h^1(Z,2D_1)=51136\). These values are obtained from the displayed intersection polynomial, matrix, and (6); they do not require computing the individual flopping curves.

Thus a fixed variety, fixed ample seed, fixed volume \(40\), and even a fixed entire section ring do not bound the higher cohomology of arbitrary strict transforms. In this same example the identity marking has Chern excess and doubled first cohomology zero. The example therefore leaves the minimized quantities untouched, exactly as required.

Relative-cohomology upper semicontinuity can bound a sheaf in a fixed finite-type family. Here it cannot be invoked using only the bounded family of seeds: the birational graphs and transformed line bundles have not been put in such a family, and (26) proves that a purported uniform family covering all these marked transforms with their sheaves cannot have the asserted cohomology bound. The lengths in (5) are the precise contribution that such an argument would have to control.

## Remaining implication

The theorem above is an actual sufficient bound on minimized height, with explicit constants and a quantitative hyperbolic specialization. The outstanding global question is whether reduced dual boundary functionals satisfying (21) can be excluded, or whether their nonbig contact faces can be controlled by another geometric argument. A finite birational group provides no reduction mechanism of type (14).

Even a complete answer for all models of bounded seeds would still require bounded-volume seeds covering every deformation sector. In Picard rank one the entire flop correction is zero, so the primitive ample-volume problem persists independently. The present result improves the correction step without claiming that this first global selection step has been solved.
