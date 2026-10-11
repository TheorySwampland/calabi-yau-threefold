# The conormal extension pencil

Date: 2026-10-12. Status: an exact description of the extension-class constraint, two resulting exclusion criteria, and a stronger actual boundary example. No primitive Calabi–Yau degree bound is proved.

## Setting

Use the setting and established results of [rank-one-curve.md](rank-one-curve.md). Thus

\[
C=S\cap T\subset X,\qquad A=H|_C,\qquad
g(C)=d+1,\qquad A^2=K_C,
\]

\[
h^0(A)=n=d/6-1,\qquad
E=\Omega_X^1|_C\otimes A,
\]

and the actual conormal sequence is

\[
0\longrightarrow\mathcal O_C^2
\longrightarrow E\longrightarrow A^3\longrightarrow0.
\tag{1}
\]

Here \(E\) is stable, \(\deg E=3d\), and \(\det E=A^3\). Its established subbundle bounds are

\[
\deg M\le2d/3+12\quad(\operatorname{rk}M=1),
\qquad
\deg F\le5d/3+12\quad(\operatorname{rk}F=2).
\tag{2}
\]

Write \(m=h^0(E)\). The known lower bound is

\[
m\ge d/2+q+v_1-8.
\tag{3}
\]

The arguments below distinguish the abstract bundle extension (1) from its origin as the differential of a projective complete intersection.

## The class and its lifting map

The class of (1) is a pair

\[
(\xi_1,\xi_2)\in H^1(A^{-3})^2
\cong H^0(A^5)^{*\,2}.
\tag{4}
\]

The two classes are linearly independent. Otherwise a change of basis in \(\mathcal O_C^2\) makes one component zero and splits off a trivial direct summand of \(E\). The complementary rank-two direct summand has degree \(3d\), contrary to stability. Consequently

\[
\Xi=\langle\xi_1,\xi_2\rangle\subset H^0(A^5)^*
\]

is a two-dimensional subspace.

The coboundary in (1) is the explicit multiplication pairing

\[
\begin{aligned}
\delta_\Xi:H^0(A^3)&\longrightarrow
\Xi^*\otimes H^0(A^2)^*,\\
\delta_\Xi(s)(\xi,t)&=\xi(st).
\end{aligned}
\tag{5}
\]

In particular,

\[
\boxed{\quad
\dim\ker\delta_\Xi=m-2,\qquad
\operatorname{rank}\delta_\Xi=2d-m+2.
\quad}
\tag{6}
\]

Thus (3) requires

\[
\operatorname{rank}\delta_\Xi
\le3d/2-q-v_1+10.
\tag{7}
\]

These are identities for the given extension, rather than an assumption about a general matrix. No generic-rank statement is available for the special pair \(\Xi\).

The two distinguished sections have no degeneracy locus: the left map in (1) is a subbundle inclusion at every point. In particular every nonzero constant linear combination of them is nowhere zero. A degeneracy argument cannot obtain an additional zero divisor from those two sections alone.

## The condition imposed by the projective origin

Set

\[
R(A,K_C)=\ker\bigl[H^0(A)\otimes H^0(K_C)
\longrightarrow H^0(AK_C)\bigr].
\]

The mixed Gaussian map is

\[
\Phi_{A,K_C}:R(A,K_C)\longrightarrow H^0(AK_C^2)=H^0(A^5),
\qquad
\sum s_i\otimes\omega_i\longmapsto\sum ds_i\,\omega_i.
\tag{8}
\]

The displayed local expression is independent of the chosen trivializations because \(\sum s_i\omega_i=0\).

For the actual Calabi–Yau conormal sequence,

\[
\boxed{\quad
\Xi\subset(\operatorname{coker}\Phi_{A,K_C})^*.
\quad}
\tag{9}
\]

Here is a direct argument that does not require projective normality. Embed \(C\) by the complete very ample system \(|A|\), in \(P=\mathbf P^{n-1}\). The Euler sequence, tensored by \(AK_C\), identifies

\[
H^0(\Omega_P^1|_C\otimes AK_C)=R(A,K_C).
\]

The map induced by \(\Omega_P^1|_C\to K_C\) is (8). By Serre duality, its dual is the tangent map

\[
H^1(T_C\otimes A^{-1})
\longrightarrow H^1(T_P|_C\otimes A^{-1}).
\tag{10}
\]

The two classes in (4) are the normal connecting classes of the codimension-two linear section \(C\subset X\subset\mathbf P^{n+1}\). The ambient tangent-normal sequence along the linear subspace \(P\) splits: the two constant transverse ambient vectors, after twisting by \(-1\), lift the basis of \(\mathcal O_C^2\). Functoriality of the tangent-normal sequences therefore sends both classes to zero in (10). This proves (9).

For the standard extension-theoretic interpretation, see [Wahl, *Hyperplane sections of Calabi–Yau varieties*, §2](https://arxiv.org/pdf/math/0104172). The argument above proves precisely the needed annihilator inclusion without importing the projective-normality hypotheses of his universality theorem. His Lemma 2.2 also records the classical surjectivity of \(H^0(K_C)\otimes H^0(A)\to H^0(K_CA)\) for a complete very ample embedding of a nonrational curve.

Thus an abstract exact sequence of the shape (1) is insufficient: a candidate must supply the special two-plane (9), with the large common kernel (6), and must integrate it to the required smooth projective threefold. The Gaussian annihilator condition alone does not establish such integration.

## A support exclusion

Let \(D\) be an effective divisor on \(C\). Suppose

\[
\Xi\subset
\ker\bigl[H^1(A^{-3})\longrightarrow H^1(A^{-3}(D))\bigr].
\tag{11}
\]

Pulling (1) back along \(A^3(-D)\hookrightarrow A^3\) then gives a split extension. Hence \(A^3(-D)\) injects into \(E\); its saturation is a line subbundle of degree at least \(3d-\deg D\). Applying (2) yields

\[
\boxed{\qquad\deg D\ge7d/3-12.\qquad}
\tag{12}
\]

By Serre duality, (11) means that both functionals annihilate \(H^0(A^5(-D))\). Equivalently, the projective line \(\mathbf P\Xi\) lies in the span of \(D\) under the \(|A^5|\) embedding. Formula (12) excludes a common divisor of small degree supporting the extension pencil. A low rank in (5) has not been shown to produce such a divisor; assuming that implication would introduce a new, unproved apolarity statement.

## A common-factor exclusion

Suppose a basepoint-free pencil \(\langle u_1,u_2\rangle\subset H^0(B)\) and a class

\[
\zeta\in H^1(A^{-3}B^{-1})
\]

satisfy

\[
\xi_1=u_1\zeta,\qquad\xi_2=u_2\zeta.
\tag{13}
\]

Let \(F_\zeta\) be the rank-two extension

\[
0\longrightarrow B^{-1}\longrightarrow F_\zeta
\longrightarrow A^3\longrightarrow0.
\]

Push it out along the pencil inclusion \(B^{-1}\xrightarrow{(u_1,u_2)}\mathcal O_C^2\). The resulting extension is (1), and the pushout diagram gives

\[
0\longrightarrow F_\zeta\longrightarrow E
\longrightarrow B\longrightarrow0.
\tag{14}
\]

The rank-two bound in (2) therefore gives

\[
\boxed{\qquad\deg B\ge4d/3-12.\qquad}
\tag{15}
\]

In particular, when \(d>36\), the actual extension pencil cannot have the factorization (13) with \(B=A\). This excludes the specific mechanism in which one normal class in \(H^1(A^{-4})\) is multiplied by two generating sections of \(A\). Such a mechanism occurs naturally when extending a quadratic curve section of a surface by adding two linear normal coordinates. The exclusion follows from the pushout diagram itself and does not depend on a classification of Gaussian-map kernels.

## A finite graded description

The common kernel can also be recorded without assuming generation of the section ring in degree one. Let

\[
R=\bigoplus_{j\ge0}H^0(A^j),
\qquad
I_j=\{s\in R_j:\xi(st)=0\text{ for all }\xi\in\Xi,
\ t\in R_{5-j}\}\quad(0\le j\le5),
\]

and put \(I_j=R_j\) for \(j>5\). Then \(I\) is a homogeneous ideal. The quotient \(B_\Xi=R/I\) has Hilbert function

\[
\boxed{\quad
(1,\ n,\ d+1,\ 2d-m+2,\ 2n,\ 2).
\quad}
\tag{16}
\]

To prove this, twist (1) by \(A^{j-3}\). The map defining \(I_j\) is its connecting homomorphism

\[
H^0(A^j)\longrightarrow H^1(A^{j-3})^2.
\]

For \(j=1,2\), stability gives \(H^0(E\otimes A^{j-3})=0\), so the map is injective. For \(j=3\), its kernel has dimension \(m-2\). For \(j=4,5\), Serre duality and stability give

\[
H^1(E\otimes A^{j-3})
=H^0(E^*\otimes A^{5-j})^*=0,
\]

so the map is surjective. Its target has dimension \(2n\) and \(2\), respectively. Independence of \(\xi_1,\xi_2\) gives the degree-five dimension directly as well.

The multiplication pairings \((B_\Xi)_j\otimes(B_\Xi)_{5-j}\to(B_\Xi)_5\) are nondegenerate on each individual factor by construction. Thus its socle is concentrated in degree five and has dimension two. The quotient need not be standard graded; no Macaulay growth assertion requiring projective normality is used. Formula (16) isolates the additional algebra that a future obstruction would have to constrain, rather than proving that those Hilbert values are impossible.

## An actual extension with unbounded degree

The K3 construction in [rank-one-curve.md](rank-one-curve.md#an-actual-asymptotic-counterexample-to-the-curve-only-implication) can be strengthened as follows. For every \(d\in4\mathbf Z\), \(d\ge44\), it supplies a smooth curve \(C\), a theta characteristic \(A\), and a stable rank-three bundle \(E\) satisfying

\[
\begin{gathered}
g(C)=d+1,\qquad A^2=K_C,\qquad\det E=A^3,\\
h^0(E)=3d/4-1,\qquad\operatorname{gon}(C)\ge d/2,
\end{gathered}
\tag{17}
\]

the stronger subbundle bounds

\[
\deg M\le3d/8+7,\qquad\deg F\le11d/8+7,
\tag{18}
\]

and an exact sequence

\[
\boxed{\quad0\longrightarrow\mathcal O_C^2
\longrightarrow E\longrightarrow A^3\longrightarrow0.\quad}
\tag{19}
\]

Here the two sections are independent at every point. Thus even adding the exact abstract extension shape to the preceding curve constraints leaves actual examples in unbounded degree.

### Global generation on the K3 surface

The new input is a point version of the stable-extension argument. Let \(T\) be a K3 surface with \(\operatorname{Pic}(T)=\mathbf ZL\), \(L\) ample, and let \(W\) be a stable locally free bundle of rank \(r\), \(c_1(W)=0\), \(c_2(W)=b\). Put \(h=L^2\). Then

\[
h>\frac{2(r+1)(b+1)}r
\quad\Longrightarrow\quad W(L)\text{ is globally generated}.
\tag{20}
\]

Indeed, the stable-extension lemma already proved in [rank-one-positive-module.md](rank-one-positive-module.md) gives

\[
H^1(W(-L))=H^1(W^*(-L))=0
\tag{21}
\]

under the weaker inequality \(rh>2(r+1)b\). K3 Serre duality also gives \(H^1(W(L))=0\).

If evaluation of \(W(L)\) fails at \(p\), then

\[
H^1(W(L)\otimes I_p)\ne0.
\]

Serre duality produces a nonzero extension

\[
0\longrightarrow W^*\longrightarrow G
\longrightarrow I_pL\longrightarrow0.
\tag{22}
\]

The map

\[
\operatorname{Ext}^1(I_pL,W^*)
\longrightarrow\operatorname{Ext}^2(\mathcal O_pL,W^*)
\]

is injective by (21). Hence (22) has nonzero local extension class at \(p\), which makes \(G\) locally free. Explicitly, over the regular local ring at \(p\), a resolution of its maximal ideal identifies \(\operatorname{Ext}^1(I_p,\mathcal O^r)\) with \(\mathbf C^r\); a nonzero component eliminates the single relation in the corresponding presentation of the middle module.

The bundle \(G\) is stable. A proper subsheaf of rank at least two mapping nontrivially to \(I_pL\) has a proper nonzero kernel in \(W^*\). Primitivity and stability force determinant coefficient at most \(-1\) for that kernel and at most \(1\) for the image, hence nonpositive total coefficient. Subsheaves mapping trivially also have nonpositive determinant coefficient. Finally, a positive rank-one subsheaf would extend across codimension two to a map \(L\to G\); its nonzero composite to \(I_pL\) is impossible because \(H^0(I_p)=0\). Every proper subsheaf therefore has slope below \(h/(r+1)\).

But

\[
\operatorname{rk}G=r+1,\qquad c_1(G)=L,
\qquad c_2(G)=b+1,
\]

so Bogomolov gives

\[
0\le2(r+1)(b+1)-rh,
\]

contradicting (20). This proves global generation.

### Application to the existing example

Use the existing K3 surface \((T,L)\) and stable locally free bundle \(V\) with

\[
L^2=h=d/2,\qquad\operatorname{rk}V=3,
\qquad c_1(V)=0,\qquad c_2(V)=7,
\]

whose existence and stable restriction were proved in the preceding note. Take \(C\in|2L|\), \(A=L|_C\), and \(E=V(L)|_C\). For \(d\ge44\), one has \(3h>64\), so (20) proves that \(V(L)\), and hence \(E\), is globally generated.

The vanishing (21) and

\[
0\longrightarrow V(-L)\longrightarrow V(L)\longrightarrow E\longrightarrow0
\]

give

\[
H^0(E)=H^0(V(L)),\qquad
h^0(V(L))=\chi(V(L))=3h/2-1=3d/4-1.
\]

For a globally generated rank-three bundle on a curve, two general sections are independent everywhere: rank at most one is a codimension-two condition in a fiber of the space of ordered section pairs, and the curve has dimension one. Their quotient is the line bundle \(\det E=A^3\), giving (19).

### Remaining boundary

These examples still have

\[
h^0(A)=d/4+2,
\]

rather than the Calabi–Yau value \(d/6-1\). Their curve is twice the primitive K3 polarization, and (19) has not been identified with the differential sequence of a smooth Calabi–Yau complete intersection or with a two-plane satisfying (9). They do not satisfy the full primitive canonical-surface hypothesis of the research problem.

The new conclusion is limited but concrete: the exact abstract extension, its nowhere-degenerate pair of sections, and its large lifting kernel are also insufficient for a degree bound. The surviving problem is to constrain the actual Gaussian-annihilating plane (9), subject to (7), (12), and (15), using the primitive canonical surface with \(K_S^2=6p_g(S)\) and its smooth Calabi–Yau extension. No theorem excluding that remaining configuration in large degree is established here.
