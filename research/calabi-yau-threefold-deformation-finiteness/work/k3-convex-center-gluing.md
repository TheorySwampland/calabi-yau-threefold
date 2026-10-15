# Finiteness in the convex two-plus-one chamber

Date: 2026-10-14. Status: proved deformation finiteness in the specified coefficient chamber, by combining the new local-data bound with the graph argument below. The general two-plus-one format outside the completed chambers remains open. This result has not received an independent review.

Continuation, 2026-10-16: [the residual opposite-Fano theorem](k3-residual-opposite-fano.md) closes every \(\beta\ge\alpha\) chamber, including \(a\le b_1\). The [late-center pencil limit](k3-late-center-pencil-limit.md) and [line-section exclusion](k3-line-section-endpoint.md) bound the entire first-block weighted Gram matrix also in the remaining chamber. Opposite-center and graph escape with fixed first-block data there are still open.

## Result and input

Use the smooth initial K3, sequential-center, projective semistable, smooth-total-space Picard-one Calabi–Yau smoothing format. The first block has two intersecting smooth centers \(C_1,C_2\), blown up in that order, and the other has one smooth center \(C_3\). Their genera and intersection numbers are unrestricted.

Assume the unresolved restriction-rank pair is \((3,2)\), and that an actual common ample restriction can be written

\[
\ell=aJ-b_1C_1-b_2C_2=\alpha H-\beta C_3
\]

with

\[
\alpha\ge\beta>0,\qquad a>b_1>b_2>0.
\tag{1}
\]

Then all local and mixed marked numerical data are bounded, and only finitely many deformation classes of the prescribed smoothings occur.

The [coefficient-chamber theorem](k3-two-plus-one-coefficient-chamber.md) already proves that both local Gram matrices

\[
\operatorname{Gram}(J,C_1,C_2),\qquad
\operatorname{Gram}(H,C_3)
\]

range over finite sets under (1). Its proof uses the sequential cubic and does not assume a bound on \(JH\). We use that new result as input and prove the missing graph bound.

Fix these local numerical data along a proposed escaping sequence. Put

\[
n=J-C_1-C_2=C_3-H,\qquad n^2=k,\qquad
U_1=\langle J,C_1,C_2\rangle,\quad U_2=\langle H,C_3\rangle.
\]

The center rank theorem gives \(U_2=U_1\cap U_2=W\), a hyperbolic plane spanned by \(n\) and the common ample class. The notation emphasizes that the opposite local space is itself the entire common plane.

Normalize the first Fano coefficient to one:

\[
\ell_1=J-u_1C_1-u_2C_2
=A(H-\lambda C_3),
\]

\[
0<u_2<u_1<1,\qquad A>0,\qquad 0<\lambda\le1.
\tag{2}
\]

The first coefficients belong to a compact closed triangle, and all local pairings of \(\ell_1\) are bounded.

If \(k>0\), the usual negative-definite estimate in \(n^\perp\) immediately bounds \(JH\), since \(nJ,nH,J^2,H^2\) are fixed. Only \(k\le0\) needs work.

## Negative normal

Write \(k=-K<0\). Let \(w_i\) be the projections of \(\ell_1\) and \(\ell_2=H-\lambda C_3\) to \(n^\perp\), and put \(\delta_i=w_i^2\). They satisfy

\[
w_1=Aw_2,\qquad \delta_1=A^2\delta_2.
\tag{3}
\]

The quantity \(\delta_2\) has a uniform positive lower bound. Otherwise a nonzero causal limit of \(H-\lambda C_3\) would be both null and perpendicular to \(n\) inside the hyperbolic plane \(U_2\), impossible because \(n^2<0\). The limit cannot be zero, since \(H,C_3\) are independent.

The bounded first coefficients give an upper bound for \(\delta_1\). Consequently \(A\) is bounded. The coefficient identity

\[
J=p_1C_1+p_2C_2+p_3C_3,\qquad
H=\sum_j(1-p_j)C_j
\]

has

\[
p_1=\frac{A+u_1}{1+A},\quad
p_2=\frac{A+u_2}{1+A},\quad
p_3=\frac{A(1-\lambda)}{1+A},
\qquad 0\le p_3<p_2<p_1<1.
\]

Writing \(g=H^2\), positivity of all \(HC_j\) gives

\[
g\ge(1-p_1)H(C_1+C_2+C_3)
=(1-p_1)(g+JH).
\tag{4}
\]

Thus \(JH\to\infty\) would imply \(p_1\to1\), and boundedness of \(A\) then implies \(u_1\to1\).

The negative-normal graph estimate forces \(\delta_1\to0\), because \(\delta_2\) stays bounded below. After taking a subsequence, the first limit is

\[
f=J-C_1-uC_2=n+vC_2,\qquad v=1-u\in[0,1],
\]

with \(f^2=nf=0\). These equations give

\[
vnC_2=K,\qquad 0=K+v^2C_2^2.
\]

The center square is an even integer at least \(-2\), and \(K\) is a positive even integer. Hence the only possibility is

\[
K=2,\qquad C_2^2=-2,\qquad v=1,\qquad
F=f=J-C_1=n+C_2.
\tag{5}
\]

In particular \(F\) is integral, future null, and \(nF=FC_2=0\).

The endpoint has the required quantitative approach rate. Put

\[
x=1-u_1>0,\qquad y=u_2>0,\qquad
\ell_1=F+xC_1-yC_2,
\]

\[
s=FC_1=FJ>0,\qquad
\gamma=nC_1=s-C_1C_2,\qquad
\tau=F\ell_1=sx,\qquad
P=n\ell_1=\gamma x-2y.
\]

Using (5), direct expansion gives the exact identity

\[
\delta_1=\ell_1^2+\frac{P^2}{2}
=x\left[2s(1-y)+
\left(C_1^2+\frac{\gamma^2}{2}\right)x\right].
\tag{6}
\]

As \(x,y\to0\), we have \(\delta_1/\tau\to2\). Thus \(0<F\ell_1\le C\delta_1\). The [integral-projection argument](k3-one-sided-pencil-collision.md#integral-projection-lemma) forces \(F\) into \(U_2=W\), which cannot contain a nonzero null class perpendicular to its negative-square vector \(n\). This excludes every negative-normal graph escape.

## Null normal

Suppose \(k=0\). The nonzero class \(n\) spans the unique null normal ray. Write \(P=n\ell_1\), which is nonzero for every ample \(\ell_1\).

If \(|P|\) stayed bounded below, then the coefficients in

\[
H=r\ell_1+sn
\]

would stay bounded: \(r=Hn/P\), and

\[
s=\frac{H^2-r^2\ell_1^2}{2Hn}.
\]

Here \(Hn\ne0\) and all other local quantities are bounded. This would bound \(JH\). Therefore an escaping subsequence must have \(P\to0\).

Compactness of the first coefficients now gives a nonzero future causal limit perpendicular to \(n\), so it is proportional to \(n\). Comparing the coefficient of \(J\) forces that limit to equal \(n\). In particular \(n\) is future, \(u_1,u_2\to1\), and

\[
\ell_1=n+y_1C_1+y_2C_2,\qquad
0<y_1<y_2\to0.
\tag{7}
\]

The opposite normal \(H-C_3=-n\) is past null. Put \(e=HC_3\). Then \(e>g=H^2\), and positivity of \(H(H-\lambda C_3)\) gives \(\lambda<g/e<1\). Consequently

\[
P=A(e-g)(1-\lambda),\qquad A=O(P).
\]

The opposite expression in (2) therefore yields

\[
\ell_1^2=O(P^2).
\tag{8}
\]

Let \(a_j=nC_j\). Limits of the actual positive intersections \(\ell_1C_j\) give \(a_j\ge0\), and

\[
a_1+a_2=nJ>0,\qquad P=a_1y_1+a_2y_2.
\]

If \(a_2>0\), the order in (7) gives \(y_1,y_2=O(P)\), so

\[
\ell_1^2=2P+O(P^2),
\]

contradicting (8).

If \(a_2=0\), then \(a_1>0\) and \(y_1=O(P)\). Orthogonality to the future null class \(n\) gives \(C_2^2\le0\). The zero-square case would make \(C_2\) proportional to \(n\), contrary to independence of \(J,C_1,C_2\); therefore \(C_2^2=-2\). Expanding (8) gives

\[
2y_2^2=2P+O(P^2)+O(Py_2),
\]

so \(y_2=O(\sqrt P)\).

On the threefold write \(L_1=S+y_1E_1+y_2E_2\), where \(S=-K_{Y_1}\). Set \(Z=y_1E_1+y_2E_2\). The local tensor is fixed, so \(Z^3=O(P^{3/2})\). Since \(S^3=n^2=0\), \(S^2Z=P\), and \(SZ^2=\ell_1^2-2P\), its actual ample cube satisfies

\[
L_1^3
=3\ell_1^2-3P+Z^3
=-3P+O(P^{3/2})<0
\]

for late terms. This contradicts ampleness and excludes null-normal graph escape.

## Consequence and remaining scope

Every possible normal sign now gives a bound for \(JH\). Together with the local-data theorem, this bounds the marked building blocks and their K3 gluing graphs. The [finite-type gluing and polarization argument](k3-fano-gluing.md#bound-on-the-gluing-graph) gives deformation finiteness in chamber (1).

No nonpositive total-center-square assumption is used here. The result allows arbitrary center genera and intersection multiplicities. Its restriction is instead the existence of a common ample class with \(\alpha\ge\beta\) and \(a>b_1>b_2>0\).

The complementary case \(\beta\ge\alpha\) with the same first-side inequality \(a>b_1\) is now proved in [the first-center note](k3-two-plus-one-first-center.md). Together the two arguments give deformation finiteness whenever an actual common ample class satisfies

\[
\boxed{a>b_1>b_2>0,}
\]

with no restriction on the relative size of \(\alpha,\beta\), the center genera, or the total-center squares. The remaining coefficient range is \(a\le b_1\).

In that remaining range, the subsequent [opposite-center bound](k3-fixed-first-opposite-degree.md) completes boundedness of both local Gram matrices. The [isotropic argument](k3-isotropic-sequential-gluing.md) and [negative-normal reduction](k3-negative-normal-gluing-reduction.md) bound the mixed graph except for a precise negative-normal branch with \(Hn<0\), irrational perpendicular null rays and a special binary-cubic factorization. Its first intermediate blowup must be Fano. These later results extend the covered subclass without asserting the unrestricted two-plus-one theorem.
