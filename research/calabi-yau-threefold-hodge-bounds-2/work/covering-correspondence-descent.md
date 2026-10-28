# Covering correspondence descent and an infinite closure

Date: 2026-10-28. Status: new trace-factorization theorem and a complete obstruction to a proposed descent mechanism, pending separate mathematical review. This continuation uses [the previous covering-family result](covering-family-production.md) as its baseline. It does not prove a universal bounded-degree production theorem or disprove the Hodge-bound proposition.

The main obstruction is realized inside the exact class in the task. There exists a smooth complex projective threefold $Y$ with

$$
K_Y\simeq\mathcal O_Y,
\qquad H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0,
\tag{1}
$$

and one irreducible covering family of smooth embedded genus-three hyperelliptic curves such that:

* Its normalized incidence map has degree two and is already Galois on function fields.
* The hyperelliptic involution on every general family member is unique.
* Nevertheless, every rational map from $Y$ which identifies the hyperelliptic conjugate pairs on all general members is constant.

Thus finite incidence, finite monodromy of the incidence cover, and uniqueness of the fibrewise involution do not force a finite correspondence quotient, an order-one family, or even a positive-dimensional rational quotient compatible with those pairs. The construction below is used only to disprove this particular descent implication; no Hodge-number table or unbounded source sequence is being proposed.

There is also a positive structural fact. For a correspondence

$$
W\xrightarrow{q}X,\qquad W\xrightarrow{p}S,
\qquad\deg q=a,\quad\deg p=d,
\tag{2}
$$

between varieties of the same dimension, full cycle symmetrization gives a generically finite rational map

$$
\Theta:X\dashrightarrow\operatorname{Sym}^a(S)
$$

onto its image, and its degree divides $d$. In particular, **all** trace coordinates together automatically retain the dimension. The obstruction is the geometry of their image, which can be birational to the original Calabi–Yau source.

## Full cycle trace factorization

Let $W,X,S$ be irreducible complex projective varieties of dimension $n$, and let the two maps in (2) be dominant and generically finite. Resolve their rational maps when necessary; their degrees and function fields are unchanged. On an open subset where $q$ is finite étale, define

$$
\Theta(x)=p_*[q^{-1}(x)]\in\operatorname{Sym}^a(S).
\tag{3}
$$

This construction is algebraic: after an étale base change splitting the finite fibre, it is the unordered tuple of the $a$ images, so the local descriptions descend. Let $Z$ be the closure of its image.

**Theorem.** The map $\Theta:X\dashrightarrow Z$ is generically finite. There are positive integers $r,s,t$ such that, with $\delta=\deg\Theta$,

$$
\boxed{a=rs,\qquad d=r\delta t.}
\tag{4}
$$

In particular, $\delta\mid d$ and $\dim Z=n$.

**Proof.** First shrink the finite-étale locus of $q$ so that every point in its fibre belongs to an open subset on which $p$ is finite. Such a shrinking is possible: the excluded subset of $W$ is proper, and its image under the generically finite $q$ is a proper subset after restricting to the finite locus.

If a positive-dimensional family of points $x$ had the same cycle (3), its entire inverse image under $q$ would map by $p$ into the finite support of that cycle. This contradicts finiteness of $p$ on the chosen open set. Thus $\Theta$ is generically finite.

Let $\Gamma\subset X\times S$ be the reduced image of $(q,p)$ and put

$$
r=\deg(W\dashrightarrow\Gamma),\qquad
s=\deg(\Gamma\longrightarrow X).
$$

Then $a=rs$. Over a general point of $X$, the cycle (3) is $r$ times a reduced set of $s$ distinct points. Let $I\subset Z\times S$ be the reduced support incidence of this general cycle. Equivalently, it is the closure of the image of $W$ under $(\Theta\circ q,p)$, so $I$ is irreducible. Its degree over $Z$ is $s$.

For a general $z\in Z$, there are $\delta$ points of $X$ mapping to $z$. Each of them has exactly the same $s$ support points in $S$. Consequently $\Gamma\to I$ has degree $\delta$. Finally, put $t=\deg(I\to S)$. Factoring $p$ through

$$
W\dashrightarrow\Gamma\longrightarrow I\longrightarrow S
$$

gives $d=r\delta t$. $\square$

On an affine chart of $S$, coordinates of the symmetric cycle can be expressed using traces of monomials and elementary multisymmetric functions. Keeping their full function field gives $\mathbf C(Z)\subset\mathbf C(X)$ with degree $\delta$. Thus the trace paragraph in [covering-family-production.md](covering-family-production.md#incidence-order) can be sharpened: under two generically finite projections, transcendence degree is automatic for the **full** cycle-coordinate field. An arbitrarily chosen small collection of traces may still fail to generate that field. No rational-connectedness conclusion for $Z$ follows from (4).

### A prime-degree dichotomy

Assume $S$ is rationally connected and $d$ is a prime. If $\delta>1$, equation (4) forces

$$
\delta=d,\qquad r=t=1.
$$

Then $I$ is birational to $S$, and $I\to Z$ is dominant. A smooth projective model of $Z$ is rationally connected, being dominated by an RC variety. Therefore full cycle trace gives the dichotomy

$$
\boxed{\Theta\text{ is birational onto its image}\quad\text{or}\quad
X\dashrightarrow Z\text{ has degree }d\text{ and }Z\text{ has an RC model}.}
\tag{5}
$$

For $d=2$ and $X$ in the Calabi–Yau class, the second branch is sufficient for uniform Hodge boundedness: the quadratic extension is Galois, its normal closure is $\mathbf C(X)$, and [the normal-closure theorem](non-general-type-normal-closure.md) applies with degree two. The first branch is real, as the construction below shows. Thus (5) isolates the remaining descent problem rather than solving it.

## Incidence ramification and the étale-web distinction

Suppose a covering family of smooth curves is represented by

$$
q:W\longrightarrow X,
\qquad f:W\longrightarrow B,
\qquad \dim W=\dim X=3,\quad\dim B=2,
\tag{6}
$$

with $W,X$ smooth, $q$ generically finite, and $f$ smooth at its complete generic fibre $C$. Assume $K_X\simeq\mathcal O_X$. Pullback of a nowhere-zero volume form has an effective ramification divisor $R_q$, including exceptional divisors of the resolution. On the generic curve,

$$
K_C\sim R_q|_C,
\qquad
\boxed{\deg(R_q|_C)=2g(C)-2.}
\tag{7}
$$

Indeed, $\operatorname{div}(q^*\Omega_X)=R_q$ represents $K_W$, and restriction of $K_W$ to a smooth fibre is $K_C$. Thus if $q$ is unramified along the entire generic complete curve, $g(C)=1$. Every genus-at-least-two covering family necessarily has horizontal incidence ramification.

This distinguishes ordinary finite étale monodromy on a dense open subset from an **étale web of smooth curves** in [Hwang, *Geometry of webs of algebraic curves*, arXiv:1605.05018, Definition 6.1](https://arxiv.org/pdf/1605.05018). The latter requires evaluation to be unramified along a whole general member. In the present $K$-trivial setting, it therefore belongs to the genus-one branch. Hwang's Theorem 1.3 gives correspondences under its differential-geometric hypotheses; its additional step from correspondence to rational map has extra global requirements, and Example 1.7 shows that it is not automatic.

If $C$ is hyperelliptic of genus at least two and the fibrewise involution $\tau$ is defined over $\mathbf C(B)$, then

$$
\tau^*q^*\Omega_X=-q^*\Omega_X.
\tag{8}
$$

To see this, divide the three-form by a rational two-form on the base. Its generic-fibre restriction is a regular canonical differential, and a hyperelliptic involution acts as minus the identity on all canonical differentials. Equality on the generic fibre gives (8) on the function field. After regularizing this finite involution on a common smooth model, the divisor of the pulled-back form is $\tau$-invariant. Absolute volume is preserved on the open set where the maps are defined. These compatibilities still do not ensure that the group generated with incidence monodromy is finite; no simultaneous regularization of that possibly infinite group is asserted.

## A symmetric Calabi–Yau source

The double-projection geometry used here comes from [Oguiso, *Automorphism groups of Calabi–Yau manifolds of Picard number two*, arXiv:1206.1649v3, §6, Proposition 6.1 and Lemma 6.2](https://arxiv.org/pdf/1206.1649v3). That paper treats a general complete intersection of bidegrees $(1,1),(1,1),(2,2)$. The required symmetric subfamily and symplectic quotient are verified directly below; they are not inferred from the word “general” in that proposition.

Let $V=\mathbf C^4$, with points $([x],[y])$ of $\mathbf P(V)\times\mathbf P(V)$. Choose an invertible symmetric matrix $S$ and an invertible alternating matrix $A$ such that $\det(S+tA)$ has four simple roots. For instance,

$$
S=I_4,
\qquad A=\operatorname{diag}(J,2J),
\qquad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
$$

give $\det(S+tA)=(1+t^2)(1+4t^2)$. Set

$$
s(x,y)=x^TSy,
\qquad a(x,y)=x^TAy,
\qquad M=\{s=a=0\}.
\tag{9}
$$

Let $\sigma$ interchange the two factors. Then $s$ is invariant and $a$ is anti-invariant. Choose a general $\sigma$-invariant section $Q$ of $\mathcal O(2,2)$ and put

$$
X=M\cap\{Q=0\}.
\tag{10}
$$

### Smoothness and the fixed curve

The fourfold $M$ is smooth. Otherwise a nonzero linear combination of the gradients of $s,a$ vanishes. The combination using only $a$ cannot vanish because $A$ is invertible. After rescaling the other case, a singular point would give

$$
(S+tA)y=0,
\qquad (S+tA)^Tx=0
$$

for a root $t$ of $\det(S+tA)$. Simplicity of that root implies corank one and

$$
\frac{d}{dt}\det(S+tA)=c\,x^TAy\ne0
$$

for a nonzero scalar $c$. This contradicts $a(x,y)=0$.

The invariant $(2,2)$ system is basepoint-free and restricts to all quadrics on every vertical $\mathbf P^3$. To check this, write

$$
U=H^0(\mathbf P^3,\mathcal O(2)),
\qquad H^0(\mathcal O(2,2))^\sigma=\operatorname{Sym}^2 U.
$$

For fixed $x$, evaluation gives a nonzero functional $\ell_x\in U^*$, and contraction

$$
\operatorname{Sym}^2 U\longrightarrow U,
\qquad u\odot v\longmapsto\ell_x(u)v+\ell_x(v)u
$$

is surjective. Choose $u_0$ with $\ell_x(u_0)=1$; the contractions of $u_0\odot\ker\ell_x$ span the kernel, and that of $u_0\odot u_0$ supplies $u_0$. Bertini therefore makes $X$ smooth for general invariant $Q$.

The fixed locus of the factor swap in the ambient product is the diagonal. Restricting (9)–(10) to it gives

$$
F=\operatorname{Fix}(\sigma|_X)
=\{x^TSx=0,\ Q(x,x)=0\}\subset\mathbf P^3.
\tag{11}
$$

Invariant $(2,2)$ sections restrict onto all quartics on the diagonal: multiplication $\operatorname{Sym}^2\operatorname{Sym}^2V^*\to\operatorname{Sym}^4V^*$ is surjective. Hence $F$ is a smooth complete-intersection $(2,4)$ curve for general $Q$.

Adjunction gives $K_X\simeq\mathcal O_X$. Weak Lefschetz through these smooth ample intersections gives

$$
H^1(X,\mathbf Z)=0,
\qquad H^2(X,\mathbf Z)=\mathbf Z h_1\oplus\mathbf Z h_2,
\qquad h_i=\mathcal O(1,0)|_X,\ \mathcal O(0,1)|_X.
\tag{12}
$$

Thus $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$ and $\rho(X)=2$.

At a point of the fixed curve, the tangent eigenvalues of $\sigma$ are $(1,-1,-1)$. Its determinant is one, so

$$
\sigma^*\Omega_X=\Omega_X.
\tag{13}
$$

This character calculation depends on the anti-invariant equation $a$. Three invariant defining equations would give a different fixed-locus and volume-character calculation and would not justify the quotient used here.

### The quotient lies in the required class

Let $Z_0=X/\langle\sigma\rangle$. Its only singularities lie along the image of $F$ and are locally

$$
\mathbf C_z\times\{uv=w^2\}.
$$

Blowing up its singular curve gives a smooth projective resolution

$$
\pi:Y\longrightarrow Z_0.
\tag{14}
$$

Locally this is the minimal resolution of an $A_1$ surface singularity times a smooth curve, so it is crepant. By (13), the volume form descends to $Z_0$ and extends nowhere vanishing to $Y$. Hence $K_Y\simeq\mathcal O_Y$. Quotient singularities are rational, and the finite quotient has an invariant direct summand on structure sheaves. Therefore

$$
H^i(Y,\mathcal O_Y)
=H^i(Z_0,\mathcal O_{Z_0})
=H^i(X,\mathcal O_X)^{\langle\sigma\rangle}=0,
\qquad i=1,2.
\tag{15}
$$

This proves (1). Write $q:X\dashrightarrow Y$ for the resulting degree-two rational map. On function fields it is the Galois quotient by $\sigma$.

## The two involutions generate no invariant function

Let $p_i:X\to\mathbf P^3$ be the two projections. Each has generic degree two. The following smallness check is useful because the symmetric family has special equation constraints.

For $p_1$, the two bilinear rows have rank two except at four generalized eigenvectors of the pencil $(S,A)$, where they have rank one. Over the rank-two locus their common zero set in the second factor is a line, and $Q$ restricts to a binary quadratic. The locus where that quadratic vanishes identically has expected codimension three. More precisely, the invariant section space surjects onto all three coefficients on every such fibre, so its universal zero locus has codimension three; a general invariant $Q$ has a zero-dimensional zero locus there. At the four rank-one points, choose $Q$ with nonzero restriction to the fibre plane. These are finitely many further open conditions.

Consequently all positive-dimensional fibres of $p_1$ are curves over finitely many points. The same holds for $p_2$ by symmetry. In the Stein factorization of either projection, the birational contraction is small. The involution of the finite quadratic normalization therefore lifts to a pseudoautomorphism $\tau_i$ of $X$. In particular, its pullback acts on divisorial valuations and on $N^1(X)$ without divisorial exceptional terms.

As a cycle in the ambient product,

$$
[X]=2(h_1+h_2)^3,
\qquad h_1^3=2,
\qquad h_1^2h_2=6.
\tag{16}
$$

For a general divisor $D_2\in|h_2|$, the pushforward $p_{1*}D_2$ has degree six. Its pullback has the two conjugate components, with no divisorial contraction correction. Hence

$$
\tau_1^*h_1=h_1,
\qquad \tau_1^*h_2=6h_1-h_2,
\qquad \sigma^*h_1=h_2,
\qquad \sigma^*h_2=h_1.
\tag{17}
$$

These agree with the projection matrices in Oguiso's Lemma 6.2; the argument above establishes them on this symmetric subfamily. In the basis $(h_1,h_2)$ they are

$$
A=\begin{pmatrix}1&6\\0&-1\end{pmatrix},
\qquad T=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

The matrix $TA$ has eigenvalues $3\pm2\sqrt2$, so the group

$$
G=\langle\sigma,\tau_1\rangle\subset\operatorname{Bir}(X)
\tag{18}
$$

is infinite. Since it is generated by two involutions whose product has infinite order, it is an infinite dihedral group.

There is a stronger field conclusion:

$$
\boxed{\mathbf C(X)^G=\mathbf C.}
\tag{19}
$$

Indeed, the simultaneous fixed subspace of $A$ and $T$ in $N^1(X)_\mathbf R$ is zero. A $T$-fixed vector has equal coefficients, whereas an $A$-fixed vector has second coefficient zero. If a nonconstant $G$-invariant rational function existed, its nonzero effective pole divisor $P$ would be preserved by both pseudoautomorphisms and would have invariant numerical class. Thus $[P]=0$, impossible because $P\cdot H^2>0$ for an ample $H$ on the projective $X$. A nonconstant rational function on a normal projective variety must have a divisorial pole; otherwise normality makes it globally regular and therefore constant. This proves (19).

## One irreducible hyperelliptic family of incidence order two

Fix a general point $o\in\mathbf P^3$ away from the branch and exceptional-fibre loci of $p_1$. Lines $\ell$ through $o$ form an irreducible parameter surface $B\simeq\mathbf P^2$. For a general such line, put

$$
C_\ell=p_1^{-1}(\ell)\subset X.
\tag{20}
$$

It is a smooth curve avoiding the exceptional fibres. General lines give transversality away from the two base points $p_1^{-1}(o)$; at those points $p_1$ is étale, so the curve is smooth there as well. By adjunction,

$$
\deg K_{C_\ell}=(2h_1)\cdot h_1^2=4.
$$

Thus $C_\ell$ has genus three. Its degree-two map to $\ell\simeq\mathbf P^1$ is hyperelliptic and has the unique hyperelliptic involution $\tau_1|_{C_\ell}$.

The general $C_\ell$ is disjoint from $\sigma C_\ell$. To see this, an intersection point would lie in $X\cap(\ell\times\ell)$. For a general line through $o$, the alternating form $A$ restricts nontrivially to its two-dimensional vector space. On that space $a(x,y)=0$ then forces $[x]=[y]$. The point would consequently lie in $F\cap\ell$. General lines through $o$ avoid $F$, proving the assertion.

It follows that the quotient image of $C_\ell$ is a smooth embedded curve lying in the smooth locus of $Z_0$, hence also gives a smooth embedded genus-three curve $D_\ell\subset Y$. Distinct parameters do not identify: equality of two quotient images would imply

$$
C_\ell=C_{\ell'}\quad\text{or}\quad C_\ell=\sigma C_{\ell'}.
$$

The first equality forces $\ell=\ell'$. The second is impossible because its two curve classes are $h_1^2$ and $h_2^2$, whose intersections with $h_1$ are respectively two and six. Thus this is one irreducible family, not a disjoint union of two differently labelled families.

A general point of $Y$ has two lifts $x,\sigma x$ to $X$. It lies on exactly the two image curves corresponding to the lines

$$
\overline{o\,p_1(x)}
\qquad\text{and}\qquad
\overline{o\,p_2(x)},
$$

which are distinct generically. Therefore the normalized incidence space $W$ of this one family is birational to $X$, and

$$
\deg(W\longrightarrow Y)=2.
\tag{21}
$$

Its field extension is already Galois, with incidence involution $\sigma$. The unique fibrewise hyperelliptic involution is $\tau_1$.

This is finite monodromy on the dense open set where incidence is étale. It is not an étale web in the stronger whole-curve sense discussed above. The pencil has two base points on $X$; resolving them supplies horizontal incidence ramification of total degree four, in agreement with (7) for genus three.

### No quotient can identify the conjugate pairs

Suppose a dominant rational map $r:Y\dashrightarrow T_0$ identifies hyperelliptic conjugates on every general family curve. Pulling it back to $X$ gives

$$
r\circ q\circ\tau_1=r\circ q.
$$

The composite is also $\sigma$-invariant by definition of $q$. Hence

$$
(r\circ q)^*\mathbf C(T_0)
\subseteq\mathbf C(X)^{\langle\sigma,\tau_1\rangle}
=\mathbf C.
$$

Therefore $T_0$ is a point. This proves the obstruction stated at the start.

The fibrewise involution is anti-volume: by the hyperelliptic calculation (8), $\tau_1^*\Omega_X=-\Omega_X$, whereas $\sigma$ is symplectic by (13). Thus the group in (18) preserves $\Omega_X\wedge\overline{\Omega_X}$ up to the standard constant factor on its domains of definition. This volume compatibility does not force finite closure of the correspondence.

### The full trace realizes the birational branch

Use the two maps from the incidence field in this example:

$$
X\dashrightarrow Y\quad\text{of degree two},
\qquad p_1:X\longrightarrow\mathbf P^3\quad\text{of degree two}.
$$

The full cycle trace is

$$
Y\dashrightarrow\operatorname{Sym}^2(\mathbf P^3),
\qquad q(x)\longmapsto\{p_1(x),p_2(x)\}.
\tag{22}
$$

The ordered pair $(p_1,p_2)$ is the original embedding of $X$ in $\mathbf P^3\times\mathbf P^3$. Thus the unordered pair distinguishes exactly its $\sigma$-orbits. Map (22) is birational onto its image, which is the quotient $Z_0$ as a subvariety of the symmetric product. It realizes $\delta=1$ in (5). The trace image is birational to $Y$, so it is not rationally connected, despite lying in a symmetric product of projective space.

## Consequence for the production problem

The resulting boundary of the method is sharper than the previous incidence warning.

* Full cycle traces produce the correct transcendence degree and a source-to-image degree dividing the degree on the other side of the correspondence. Algebraic independence of the complete trace collection is not the missing step.
* Already for a quadratic correspondence to a rational threefold, the trace can be birational to the Calabi–Yau source. The image's rational connectedness is not automatic.
* Passing to the incidence Galois closure does not address the problem: the incidence cover in (21) is already quadratic Galois, while adjoining the hyperelliptic involution generates an infinite group with only constant invariant functions.
* Replacing pairwise descent by an algebraic chain quotient does not repair this example. Any rational quotient constant on the generated conjugate-pair chains is already constant by (19). This concerns chains generated by the paired-point correspondence, not arbitrary paths inside whole curves.
* A whole-curve étale-web hypothesis is a different input and forces genus one on a $K$-trivial source. It cannot be silently applied to the genus-at-least-two hyperelliptic or prime-gonal families of the previous note.

The construction does not rule out finding a different favourable rational map on $Y$, a different family on the same source, or a direct Hodge argument for all sources admitting such correspondences. It rules out the proposed universal step from finite incidence and unique low-degree fibrewise pairing to a rational quotient. No theorem producing low-genus covering families, finite generated correspondence closure, or a nonbirational trace map for every unrestricted Calabi–Yau threefold has been obtained. The original uniform Hodge-bound question remains unresolved.
