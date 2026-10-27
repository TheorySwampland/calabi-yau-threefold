# Isotropic ray of a K3 cap restriction cone

Date: 2026-10-27. Status: a complete statement about the actual nef restriction cone of a cap, together with an explicit limit of a stronger proposed inequality. It does not bound the mutual intersection of arbitrary rays supplied by two different caps.

## Statement

Let \(W\) be a smooth projective threefold with smooth anticanonical K3 boundary \(S\). Assume \(h^1(W,\mathcal O_W)=0\) and

\[
L=-K_W,\qquad L|_S=mF,\qquad m\ge1,
\tag{1}
\]

where \(F\) is a primitive nef isotropic class on \(S\). The [nef isotropic cap argument](nef-isotropic-k3-cap-bound.md) makes \(L\) base point free, with numerical dimension two.

Define the actual nef restriction cone

\[
\mathcal C_W=
\operatorname{im}\bigl(\operatorname{Nef}(W)\longrightarrow N^1(S)_{\mathbb R}\bigr).
\tag{2}
\]

Then \(\mathcal C_W\) is closed and equals the closure of the restrictions of ample real divisors on \(W\). If a nonzero isotropic ray of \(\mathcal C_W\) differs from \(\mathbb R_{\ge0}F\), that ray is rational. Its primitive integral generator \(G\) is the restriction of the general fiber of an actual morphism

\[
g:W\longrightarrow\mathbb P^1
\tag{3}
\]

whose general fiber \(T\) is a smooth weak del Pezzo surface. In particular,

\[
T|_S=G,\qquad
m(F\cdot G)=(-K_T)^2\in\{1,\ldots,9\}.
\tag{4}
\]

Thus competing isotropic rays in the closure of the actual ample restriction cone have bounded intersection with the cap's normal ray. This conclusion uses an ambient nef lift and does not apply to all nef isotropic classes on the K3 surface.

## Closedness of the restriction cone

Fix an ample divisor \(A\) on \(W\). Since \(L\) is nef of numerical dimension two,

\[
L^2\cdot A>0.
\tag{5}
\]

Suppose \(D\) is nef and its restriction to \(S\) is numerically zero. Then

\[
D\cdot L\cdot A=0,\qquad D^2\cdot A\ge0.
\tag{6}
\]

The form \(q_A(B,C)=B\cdot C\cdot A\) has Lorentz signature on \(N^1(W)_{\mathbb R}\). Equation (5) makes \(L\) a positive vector. Its orthogonal complement is negative definite, so (6) forces \(D=0\) numerically.

Consequently, the kernel of restriction contains no nonzero nef class. Choose norms on the two Néron–Severi spaces. On the compact intersection of the nef cone with the unit sphere, the norm of restriction has a positive minimum. Hence a sequence of nef divisors with bounded restrictions is itself bounded. A convergent sequence in \(\mathcal C_W\) therefore has a convergent subsequence of nef lifts, proving that \(\mathcal C_W\) is closed. Since \(D+\varepsilon A\) is ample for every nef \(D\) and every \(\varepsilon>0\), this also proves the stated equality with the closure of ample restrictions.

## A real isotropic lift is semiample

Take \(D\in\operatorname{Nef}(W)\) whose nonzero restriction \(\gamma=D|_S\) is isotropic and is not parallel to \(F\). Both classes on \(S\) are nef, so the surface Hodge index theorem gives \(F\cdot\gamma>0\). Thus

\[
L\cdot D^2=\gamma^2=0,\qquad
L^2\cdot D=m(F\cdot\gamma)>0.
\tag{7}
\]

The Khovanskii–Teissier inequality for nef divisors gives

\[
(D^2\cdot L)^2\ge D^3(D\cdot L^2).
\tag{8}
\]

Since \(D^3\ge0\), equations (7) and (8) force \(D^3=0\). Therefore

\[
(D-K_W)^3=(D+L)^3=3L^2\cdot D>0.
\tag{9}
\]

The divisor \(D-K_W\) is nef and big. The real-divisor base point free theorem applies: [Birkar–Cascini–Hacon–McKernan, *Existence of minimal models for varieties of log general type*, Theorem 3.9.1, page 439](https://www.ams.org/journals/jams/2010-23-02/S0894-0347-09-00649-3/S0894-0347-09-00649-3.pdf#page=35). Its proof expresses \(D\) as a positive real combination of nef semiample rational divisors:

\[
D=\sum_j r_jD_j,\qquad r_j>0.
\tag{10}
\]

This is the real-divisor theorem, not an assumption that a real nef class is rational.

Every \(\gamma_j=D_j|_S\) is nef. None is numerically zero unless \(D_j=0\), by the preceding kernel argument; discard zero terms. Since \(\gamma^2=0\), all the nonnegative terms \(\gamma_j^2\) and \(\gamma_j\cdot\gamma_k\) vanish. Nonzero nef isotropic vectors with zero mutual intersection are proportional. Thus every \(\gamma_j\) lies on the ray of \(\gamma\). In particular, this ray is rational and has a primitive nef integral generator \(G\).

Choose one nonzero rational semiample lift \(D_j\) and clear denominators. This produces a nef semiample integral divisor \(D'\) such that

\[
D'|_S=rG\quad(r\in\mathbb Z_{>0}),\qquad
(D')^3=L(D')^2=0,\qquad L^2D'>0.
\tag{11}
\]

## The induced surface fibration

Let \(g:W\to B\) be the connected-fiber morphism associated to \(D'\). Its image has dimension one or two, since \(D'\) is nonzero, semiample, and has zero cube.

Suppose that \(\dim B=2\). The class \((D')^2\) is a positive multiple of a general fiber curve of \(g\). Equation (11) says that \(L\) has degree zero on that curve. Since \(L\) is semiample, its morphism \(f:W\to Z\) is constant on a general \(g\)-fiber. Consequently the combined morphism \((f,g)\) has two-dimensional image. Both \(L\) and \(D'\) are pulled back from divisor classes on this common surface image. Their mixed triple intersection \(L^2D'\) must vanish, contradicting (11).

Therefore \(B\) is a smooth projective curve. Since \(D'|_S\ne0\), the restriction \(S\to B\) is surjective. A K3 surface cannot dominate a positive-genus curve, by pullback of holomorphic one-forms. Hence \(B\simeq\mathbb P^1\).

Let \(T\) be a general smooth connected fiber. Some positive multiple of \(D'\) is a positive multiple of \(T\), and

\[
K_T=K_W|_T,
\qquad -K_T=L|_T\text{ is nef},
\qquad (-K_T)^2=L^2\cdot T>0.
\tag{12}
\]

Thus \(T\) is a smooth weak del Pezzo surface. Such a surface is rational and has degree at most nine. For example, nefness and positive anticanonical square exclude a positive-genus ruled minimal model, and the rational-surface blowdown formula gives \(K_T^2\le9\).

The restriction of a general fiber divisor to \(S\) has the form \(T|_S=eG\), where \(e\ge1\) is the degree of the finite map in the Stein factorization of \(g|_S\). For a general fiber this is a disjoint union of \(e\) smooth elliptic curves. On the other hand, it is the anticanonical divisor \(S|_T\) of \(T\). The sequence

\[
0\longrightarrow\omega_T
\longrightarrow\mathcal O_T
\longrightarrow\mathcal O_{S\cap T}
\longrightarrow0
\tag{13}
\]

and rationality of \(T\) give \(h^0(S\cap T,\mathcal O)=1\). Hence \(e=1\). Intersecting (1) with \(T|_S=G\) now gives (4).

## A stronger cone inequality fails

One cannot strengthen the statement to a uniform positive lower bound for

\[
\frac{H^2}{(F\cdot H)^2}
\tag{14}
\]

over all actual ample boundary restrictions \(H\), even for a single fixed cap. The following example also realizes a competing isotropic ray in (4).

Let \(R\) be a rational elliptic surface obtained by blowing up the nine base points of a sufficiently general pencil of plane cubics. Write \(h\) for the pullback of a line and \(e_i\) for the exceptional classes. Its elliptic fiber is \(f=3h-\sum_i e_i\). The pencil of lines through the first base point gives a nef conic-pencil class \(q=h-e_1\), with

\[
f^2=q^2=0,\qquad f\cdot q=2.
\tag{15}
\]

Put \(W=R\times\mathbb P^1\), and let \(t\) be the pullback of a point from the second factor. Then \(-K_W=f+2t\) is base point free and has numerical dimension two. Choose a smooth anticanonical divisor \(S\). Equivalently, \(S\) is a degree-two base change of the rational elliptic surface, branched over two smooth fibers. It is a K3 surface, and its primitive elliptic fiber \(F\) satisfies

\[
f|_S=2F,\qquad t|_S=F,\qquad N_{S/W}=4F.
\tag{16}
\]

The ambient nef divisor \(Q=\operatorname{pr}_R^*q\) defines a surface fibration with general fiber \(\mathbb P^1\times\mathbb P^1\). Its restriction \(G=Q|_S\) is the primitive fiber class of the resulting genus-one pencil on \(S\). Direct intersection gives

\[
G^2=0,\qquad F\cdot G=2,\qquad
4(F\cdot G)=8=(-K_{\mathbb P^1\times\mathbb P^1})^2.
\tag{17}
\]

For any ample real divisor \(A\) on \(W\), the classes \(P_\varepsilon=Q+\varepsilon A\) are ample for every \(\varepsilon>0\). Their restrictions \(H_\varepsilon\) tend to \(G\). Consequently \(H_\varepsilon^2\to0\), whereas \(F\cdot H_\varepsilon\to2\), and (14) tends to zero. The failure concerns actual ambient ample divisors, not hypothetical K3 polarizations.

## Matching still needed

The [general K3-link transport](k3-link-polarization-transport.md) implies that a path with endpoint normals \(mF,nG\) satisfies

\[
F\cdot H_{\mathrm{right}}\le F\cdot H_{\mathrm{left}},
\qquad
G\cdot H_{\mathrm{right}}\ge G\cdot H_{\mathrm{left}}
\tag{18}
\]

for its actual ample endpoint restrictions. The present theorem controls an isotropic ray only when it belongs to one cap's own closed restriction cone. Neither (18) nor that theorem shows that the other cap's normal ray belongs to this cone. The intersection bound (4) therefore cannot yet be substituted for a bound on the two endpoint rays in general. The [common-ray defect bound](k3-isotropic-common-ray-bound.md) settles the zero-intersection case separately.
