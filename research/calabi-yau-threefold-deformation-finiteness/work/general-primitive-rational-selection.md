# Primitive rational selection and Galois closure

Date: 2026-10-23. Status: derived boundedness theorem for an étale Galois-closure branch, a general-type obstruction for the complementary branched closure, and a quantitative bound on the exceptional correction of a degree-six primitive map. The branched alternative occurs for an actual primitive complete system. The unrestricted deformation-finiteness question remains unresolved.

All original sources \(X\) lie in the smooth strict projective Calabi–Yau threefold class of the [input](../input/56-calabi-yau-threefold-deformation-finiteness.md). Assume \(\rho(X)=1\), and let \(H\) be numerically primitive and ample. Write

\[
d=H^3,
\qquad c=c_2(X)H,
\qquad s=h^0(X,H).
\tag{1}
\]

The [primitive base-locus theorem](general-primitive-base-locus.md) proves that an unbounded sequence of primitive cubes eventually has a generically finite complete map of degree \(\delta\le6\). The [rational-cover note](general-rational-cover.md) gives its signed boundary and shows that the finite Stein source need not have trivial canonical class. This note uses completeness and primitivity where they supply additional control; it does not use the arbitrary-subsystem Cremona family as an obstruction to a primitive-volume bound.

## Étale closure gives a finite quotient of the original source

First allow any dominant generically finite rational map

\[
f:X\dashrightarrow Y,
\qquad [k(X):k(Y)]=\delta\le D,
\tag{2}
\]

where \(Y\) is normal and projective. Let \(L\) be the normal closure of this function-field extension, and put

\[
G=\operatorname{Gal}(L/k(Y)),
\qquad K=\operatorname{Gal}(L/k(X)).
\tag{3}
\]

Thus \(|G|\le D!\) and \([G:K]=\delta\). Let \(q:V\to X\) be the normalization in \(L\). This morphism is finite Galois with group \(K\), while \(G\) acts birationally on \(V\).

**Theorem.** Suppose that \(q\) is étale and that the total intrinsic divisorial inertia of \(G\) on \(V\) is nonzero. Then the original varieties \(X\) form an algebraically bounded collection, with a bound depending only on \(D\). In particular, their primitive ample cubes are bounded.

Here the inertia divisor is

\[
R_{V,G}=\sum_{|I_E|>1}(|I_E|-1)E,
\tag{4}
\]

where \(E\) runs over prime divisors on the smooth \(V\), and \(I_E\) is the inertia subgroup of its valuation in \(L/L^G\). No strict cohomology vanishing on the finite étale cover \(V\) is assumed.

The key compatibility fact is stronger than a descent of bounded volume.

**Regularity lemma.** In this situation, the finite group \(G\) already acts regularly on \(V\).

**Proof.** Since \(q\) is étale, \(V\) is smooth projective and \(K_V\sim0\). Apply the [small regularization construction](general-birational-ramification.md#small-regularization) to its finite birational \(G\)-action. It produces a projective normal \(G\)-variety \(T\), with regular action and a \(G\)-equivariant small birational map

\[
V\dashrightarrow T.
\tag{5}
\]

This part of the construction uses smooth threefold minimal models, averaging of an ample divisor, and termination of directed flops. It does not use \(H^1(\mathcal O_V)=H^2(\mathcal O_V)=0\); those vanishings enter the earlier note only in other conclusions, such as the unprescribed group-order bound.

Taking finite quotients by \(K\) gives a small birational map

\[
X=V/K\dashrightarrow T/K.
\tag{6}
\]

Indeed, choose a \(K\)-invariant common open subset in (5); finite quotient maps preserve the codimension of its complement. Let \(A\) be an ample Cartier divisor on the normal projective quotient \(T/K\). Its strict transform \(A_X\) is an integral big movable divisor on the smooth \(X\). The common codimension-one open subset identifies their section rings. Since \(\rho(X)=1\), the class of \(A_X\) is a positive multiple of the ample generator, so \(A_X\) is ample. Taking Proj of the common section ring proves

\[
T/K\simeq X.
\tag{7}
\]

The normal finite variety \(T\) over this \(X\) has function field \(L\). Uniqueness of normalization therefore identifies \(T\) with \(V\). Transporting its regular action proves the lemma. \(\square\)

Now form the ordinary quotient \(Y_0=V/G\). The inclusion \(L^G\subset L^K\) gives an actual finite morphism

\[
r:X=V/K\longrightarrow Y_0=V/G,
\qquad \deg r=\delta.
\tag{8}
\]

It induces the same function-field extension as (2); the given \(Y\) is birational to \(Y_0\). Since \(q\) is étale, ramification in this tower satisfies

\[
R_{V,G}=q^*R_r.
\tag{9}
\]

Thus \(R_r\) is a nonzero effective integral divisor on the original smooth rank-one \(X\), hence ample. The [finite-cover theorem](general-primitive-map.md#finite-cover-theorem), applied directly to (8), bounds an ample Cartier cube on \(X\). This proves the theorem.

Equivalently, one can descend (4) itself: it is \(K\)-invariant, and étaleness makes it the pullback of an integral Cartier divisor on \(X\). The argument above additionally proves that this descended divisor is the ramification of an actual finite morphism from \(X\). It avoids any need to infer strictness of \(V\), or to control all smooth models of its birational class.

If \(R_{V,G}=0\), (8) is quasi-étale and this ramification argument supplies no ample divisor. That case is not included in the boundedness conclusion.

## A branched closure is of general type

The other possibility is geometrically different, even when the degree of (2) is very small.

**Proposition.** Let \(q:V\to X\) be any finite connected Galois cover of a smooth projective variety with \(K_X\sim0\). If its reduced branch divisor \(B\) is big, every smooth projective resolution of \(V\) is of general type. In particular, for a rank-one \(X\), the normal closure in (3) satisfies exactly one of the following:

* \(q\) is étale, \(V\) is smooth, and \(K_V\sim0\).
* \(q\) has a nonzero branch divisor, and every smooth resolution of \(V\) has Kodaira dimension three.

**Proof.** Choose a rational number \(0<t\le1\) such that \((X,tB)\) is klt. Let \(g:W\to X\) be the composition of a smooth resolution of \(V\) with \(q\). Pulling back a nowhere-vanishing top form on \(X\) gives an effective canonical divisor on \(W\).

For a prime \(F\subset W\), let \(v\) be the normalized divisorial valuation of \(k(X)\) underneath it and let \(e\) be its ramification index. The coefficient of this canonical divisor is

\[
\operatorname{coeff}_F K_W=eA_X(v)-1,
\qquad
\operatorname{coeff}_F g^*B=e\,v(B).
\tag{10}
\]

If \(v\) is a component of \(B\) on \(X\), Galoisness ensures that every valuation over it has \(e\ge2\), so

\[
e-1\ge e/2\ge (t/2)e\,v(B).
\]

If \(v\) is exceptional over the smooth \(X\), then \(A_X(v)\ge2\). Log canonicity gives \(t\,v(B)\le A_X(v)\), and hence

\[
eA_X(v)-1\ge\frac e2A_X(v)
\ge\frac t2e\,v(B).
\]

For a prime on \(X\) outside \(B\), the right side is zero. These cases prove

\[
K_W\ge\frac t2g^*B.
\tag{11}
\]

The pullback of a big divisor under a generically finite morphism is big, so \(K_W\) is big. This proof does not assume canonical singularities of \(V\), and does not infer bigness of \(K_W\) merely from bigness of \(K_V\).

For rank-one \(X\), any nonzero effective branch divisor is ample. If there is no branch divisor, purity of the branch locus over smooth \(X\) makes \(q\) étale, so \(V\) is smooth and has trivial canonical bundle. This proves the dichotomy. \(\square\)

The constant \(t\) in (11) need not be uniform. The conclusion is qualitative Kodaira dimension, which already excludes every smooth \(K\)-trivial birational model of a branched closure. Thus bounded normal-closure degree alone cannot turn this branch into the finite-group Calabi–Yau setting.

## A primitive degree-four closure realizes the obstruction

Take the [primitive Heisenberg quotient example](general-rational-cover.md#primitive-complete-system-example): a general invariant smooth quintic \(Q\subset\mathbb P^4\), its free group \(G_{25}\simeq(\mathbb Z/5)^2\), and

\[
X=Q/G_{25},
\qquad
H^3=25,
\qquad
h^0(X,H)=5,
\qquad
\varphi_H:X\dashrightarrow Q^3,
\quad\deg\varphi_H=4.
\tag{12}
\]

Here \(H\) is numerically primitive, \(Q^3\subset\mathbb P^4\) is a smooth quadric, and \(\varphi_H\) is the complete nonfree system. The previous note supplies its construction and the degree calculation.

For a general member of this family,

\[
\operatorname{Bir}(X)=\operatorname{Aut}(X)\simeq C_2.
\tag{13}
\]

Here is a derivation of the generic automorphism assertion. The smooth quintic \(Q\) is simply connected and \(\operatorname{Pic}(Q)=\mathbb Z[\mathcal O_Q(1)]\). Every automorphism of \(X\) therefore lifts to an automorphism of this universal cover; its lift is projectively linear and normalizes \(G_{25}\). [Candelas–Mishra, *Highly Symmetric Quintic Quotients*, §2.1–2.2, equations (2.3)–(2.7)](https://arxiv.org/html/1709.01081#S2.SS1) identify the normalizer quotient with \(\mathrm{SL}_2(\mathbb F_5)\). Its central involution fixes each of the six invariant quintic forms, and equation (2.7) gives a nonscalar action on their span.

Consequently the projective action on the parameter space factors through \(A_5\) and is faithful: its kernel is normal, \(A_5\) is simple, and the action is nontrivial. The fixed locus of each nonidentity projective transformation is proper. Removing their finite union leaves a nonempty open parameter set whose stabilizer in the normalizer quotient is exactly its central involution. Rank one makes all birational selfmaps of the smooth minimal \(X\) regular, proving (13).

This involution fixes the sections defining \(\varphi_H\), so the quartic function-field extension has exactly two automorphisms. Its fixed field gives a tower of two quadratic extensions. The normal-closure group embeds into \(C_2\wr C_2\), which is the dihedral group of order eight. Transitivity forces its order to be four or eight; order four would make the original quartic extension Galois, contradicting its automorphism group of order two. Hence

\[
\operatorname{Gal}(L/k(Q^3))\simeq D_8,
\qquad [L:k(X)]=2,
\tag{14}
\]

where \(D_8\) denotes the group of order eight.

But \(\pi_1(X)=G_{25}\) has no index-two subgroup. The normalization \(V\to X\) in \(L\) therefore cannot be étale. Purity forces a nonzero branch divisor, which is ample. Proposition (11) proves

\[
\kappa(\widetilde V)=3
\tag{15}
\]

for every smooth projective resolution. Thus a complete primitive map of degree four already realizes the general-type closure alternative. This is an obstruction to this selection method, not an unbounded family of Calabi–Yau deformation classes.

## A Rees valuation controls the exceptional correction

Return to the complete primitive map, and assume it is generically finite. Resolve its base ideal \(\mathfrak b\):

\[
p:W\longrightarrow X,
\qquad
g:W\longrightarrow Y,
\qquad
P=p^*H=M+F,
\qquad M=g^*A,
\tag{16}
\]

where \(Y\) is the normalization of the image, \(A\) is its ample hyperplane pullback, \(M\) is free, and \(F\ge0\) is \(p\)-exceptional. Set

\[
a=A^3,
\qquad
\ell=d-\delta a=P^3-M^3.
\tag{17}
\]

The relevant discrepancy has a bound in terms of the base multiplicity.

**Rees lemma.** Let \(E\) be a Rees valuation of an ideal \(I\) on a smooth \(n\)-fold. If \(b=v_E(I)>0\) and its center has codimension \(r\), then

\[
A_X(E)\le rb,
\qquad
a_X(E)\le rb-1.
\tag{18}
\]

**Proof.** Work near the generic point of the center \(Z\). The divisor \(E\) on the normalized blowup has generic fiber dimension \(r-1\) over \(Z\). Since normalization is finite over the ordinary blowup, residues of ratios of generators of \(I\) generate its residue field up to a finite extension over \(k(Z)\).

Choose \(f_0,\ldots,f_{r-1}\in I\), each of value \(b\), so that the residues of \(f_i/f_0\) for \(1\le i<r\) are algebraically independent over \(k(Z)\). General linear combinations of generators suffice. Choose \(n-r\) regular functions \(z_j\) near the generic point of \(Z\) whose restrictions form a transcendence basis of \(k(Z)\). Write \(f_0=t^bu\) at the generic point of \(E\), with \(t\) a uniformizer and \(u\) a unit. Then

\[
\Theta=df_0\wedge\cdots\wedge df_{r-1}
\wedge dz_1\wedge\cdots\wedge dz_{n-r}
\]

\[
=f_0^{r-1}df_0\wedge d(f_1/f_0)\wedge\cdots
\wedge d(f_{r-1}/f_0)\wedge dz_1\wedge\cdots\wedge dz_{n-r}.
\tag{19}
\]

Its leading term has order exactly \(rb-1\). The coefficient is nonzero because the residue differentials are independent in characteristic zero and \(b\ne0\). On the original smooth variety, \(\Theta=J\omega\) for a regular function \(J\) and local canonical generator \(\omega\). Therefore

\[
rb-1=v_E(J)+a_X(E)\ge a_X(E),
\]

which proves (18). \(\square\)

Every \(p\)-exceptional divisor in (16) mapping onto a divisor of \(Y\) is such a Rees valuation. Indeed, \(W\) factors through the normalized graph, which is the normalized blowup of \(\mathfrak b\). A divisor exceptional over that graph has center of dimension at most one, so its image in \(Y\) also has dimension at most one. Equivalently, every exceptional divisor with \(M^2E>0\) is Rees.

For a general member \(D\in|H|\), [Kawamata, *On effective non-vanishing and base-point-freeness*, Proposition 4.2](https://arxiv.org/pdf/math/0003169v2#page=9) gives log canonicity of \((X,D)\). Thus for the relevant valuations one additionally has

\[
b_E\le A_X(E)\le3b_E.
\tag{20}
\]

The lower bound retains the theorem's actual lc/slc conclusion; it does not require normality or canonical singularities of \(D\).

## Volume defect bounds the negative trace

Write \(E_p=K_W-p^*K_X\), and put

\[
b=FM^2,
\qquad
\tau=\sum_{E:\,M^2E>0}M^2E,
\qquad
\kappa=E_pM^2,
\tag{21}
\]

where the sum runs over \(p\)-exceptional primes. All these quantities are nonnegative integers. Formula (18) gives

\[
\kappa\le3b-\tau.
\tag{22}
\]

Since \(p_*F=0\), one has \(P^2F=0\), and therefore

\[
\ell=F(P^2+PM+M^2)=FPM+FM^2\ge b.
\tag{23}
\]

The inequality uses nefness of \(P,M\) and effectivity of \(F\).

If \(|H|\) is nonfree, then \(\tau\ge1\). Otherwise every component of \(F\) is contracted by the birational morphism \(h:W\to T\) in the Stein factorization. But \(F=P-h^*A_T\) is \(h\)-nef. The negativity lemma would force \(F=0\), contradicting the base locus. In particular, \(\ell\ge1\), and (22)–(23) give

\[
\kappa\le3\ell-1.
\tag{24}
\]

Let

\[
\Delta=\frac1\delta g_*(R_g-E_p)
\tag{25}
\]

be the signed trace from the [rational-cover note](general-rational-cover.md#signed-trace-formula), with effective ramification \(R_g\). Then \(\delta\Delta^-\le g_*E_p\), so

\[
\boxed{\delta A^2\Delta^-\le3\ell-1}
\qquad\text{when }|H|\text{ is nonfree}.
\tag{26}
\]

The intersection of a Weil divisor with two Cartier divisors is defined here; this does not assert that \(\Delta^-\) is \(\mathbb Q\)-Cartier. Formula (26) bounds the exceptional correction by the loss of volume from the primitive system to its moving part.

## Degree-six consequence

Riemann–Roch and \(c\ge0\) give

\[
d=6s-\frac c2,
\qquad
a\ge s-3.
\tag{27}
\]

Assume \(\delta=6\), and set

\[
\epsilon=a-(s-3)\in\mathbb Z_{\ge0}.
\]

Then

\[
\ell=18-\frac c2-6\epsilon.
\tag{28}
\]

For a nonfree system, \(\ell\ge1\) proves

\[
c+12\epsilon\le34,
\qquad
\epsilon\le2.
\tag{29}
\]

Thus the image has degree at most its codimension plus three. Equations (26) and (28) also give

\[
6A^2\Delta^-\le3\ell-1\le53.
\tag{30}
\]

The exact valuation formula makes every coefficient of \(\Delta\) an element of \(\frac16\mathbb Z\). Consequently every negative coefficient is at least \(-53/6\), the total \(A\)-degree of the reduced negative support is at most 53, and there are at most 53 negative components. This is a finite coefficient statement in the degree-six branch, despite the failure of such a statement for arbitrary bounded-degree rational presentations.

Primitivity gives a further restriction on those negative components. If a prime \(B\subset Y\) has a divisorial preimage \(D\subset X\) dominating it, every hyperplane containing the image of \(B\) gives a section of \(H\) vanishing on \(D\). That subspace has dimension at most one: every member of \(|H|\) is integral, so any such nonzero section must define \(D\) itself. Thus the image of \(B\) spans at least a hyperplane of \(\mathbb P^{s-1}\), and the elementary degree bound for a nondegenerate surface gives

\[
A^2B\ge s-3.
\tag{31}
\]

If \(s\ge57\), (30)–(31) show that every component of \(\Delta^-\) has only exceptional divisorial sheets over it: none of its extending valuations is represented by a divisor on the original \(X\). This identifies where a large-volume degree-six system would have to place its remaining negative correction.

These estimates do not yet bound \(d\). In degree at most five, \(\ell\le d-\delta(s-3)\) can itself grow with \(d\); in degree six, the bounded signed correction still requires a geometric argument controlling the image or selecting a bounded source divisor.

## Scope of the remaining gap

There is no local multiplicity bound from bounded map degree and log canonicity alone. On a smooth affine threefold with coordinates \(u,v,z\), the ideal and system

\[
I=(u,v^r),
\qquad
[u:v^r:v^{r+1}:zv^r]
\tag{32}
\]

define a birational map: on the chart with second coordinate nonzero, the ratios recover \(v,z,u\). A general member is smooth, while its surviving Rees valuation has

\[
v_E(I)=r,
\qquad A_X(E)=r+1.
\tag{33}
\]

This is a local model, not a complete primitive system on a projective Calabi–Yau threefold. It explains why the next selection step must use global completeness and primitivity beyond the local lc and degree conditions.

The established division is therefore precise. An étale normal closure with nonzero intrinsic inertia produces a finite ramified morphism from the original rank-one source and is bounded. A branched normal closure is of general type, and the primitive degree-four example realizes it. Within the direct signed-boundary approach, degree six has bounded volume defect and bounded negative support, while a bounded-volume divisor for the remaining primitive maps has not yet been constructed.
