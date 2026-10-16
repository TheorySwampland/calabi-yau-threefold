# Torsion twist along an ADE elliptic curve

Batch-thirty-eight advance: [the Weil periodicity theorem](weil-null-twist-periodicity.md) extends scalar acyclicity to every actual positive-ray Q-Cartier Weil twist rB~tD, retaining singular RR corrections. Quotient-stack regular foliations are excluded, but a nonzero full-scheme divergence residue remains; explicit μ3 models invalidate the Cartier isolated-point pairing argument for opposite Weil twists.

Batch-thirty-seven advance: [the null tensor conversion criterion](null-tensor-form-conversion.md) turns any finite SL3 tensor with a nontrivial Cartier null twist into an ordinary one-form or two-form on a smooth or locally factorial endpoint. It produces no tensor: on the smooth form-free residual every fixed tensor Euler polynomial vanishes. The merely Q-factorial determinant gap remains explicit.

Date: 2026-10-16. Status: new exploration theorem, pending separate independent review. This extends the elliptic zero-twist restriction across the ambient ADE singular curve and, together with the accepted smooth Atiyah-square theorem, excludes the occupied-form branch when the Hessian radical is zero. It does not exclude the form-free endpoint.

## Result

Keep the canonical endpoint of [null-form localization](null-form-koszul-isolated-defect.md). Thus there is a projective crepant morphism $g:X\to Y$ from a smooth projective Calabi–Yau threefold, and a nef Cartier divisor $D$ such that

$$
K_Y\simeq\mathcal O_Y,\qquad
\nu(D)=2,\qquad c_2(X)g^*D=0,\qquad
\kappa(Y,D)=-\infty.
\tag{1}
$$

The divisor $D$ is cohomologically $1$-ample. The accepted [ADE local product theorem](ade-singular-curve-local-triviality.md) makes each positive-dimensional singular component a smooth elliptic $D$-null curve $C$, with constant transverse ADE type. Also $\mathcal O_C(D)$ is nontorsion.

Let

$$
0\ne\sigma\in H^0(Y,\Omega_Y^{[p]}(B)),
\qquad p=1,2,
\qquad B\in\operatorname{Pic}(Y),
\qquad D^2B=0.
\tag{2}
$$

Use the accepted facts that $\sigma$ has no divisorial zero, $B\cdot C=0$, and such an occupied form excludes isolated singular points. Then

$$
\boxed{\mathcal O_C(B)\text{ is torsion for every singular elliptic component }C.}
\tag{3}
$$

The proof actually needs no isolated-point exclusion for (3): it takes place in a neighbourhood of $C$. That exclusion is used only in the final endpoint consequence.

Put $R=\operatorname{rad}q_D$. When $R=0$, every occupied degree satisfies $aB\sim bD$ for some positive integers $a,b$. Equation (3) is then incompatible with the nontorsion of $\mathcal O_C(D)$. Consequently an occupied form forces $Y$ to be smooth. The accepted [smooth Atiyah-square theorem](regular-foliation-atiyah-square-obstruction.md) then gives

$$
\boxed{R=0\quad\Longrightarrow\quad(n_1,n_2)=(0,0),}
\tag{4}
$$

including the endpoint initially allowed to have ADE ambient singular curves.

The new mechanism is semistability of the rank-two conormal bundle on a finite étale formal uniformizing cover of $C$. It permits application of the accepted [elliptic zero-twist theorem](elliptic-zero-twist-torsion.md). A global finite cover of $Y$ is neither constructed nor required.

## Scalar cohomology and Riemann–Roch

For every Cartier divisor $A$ on $Y$, rationality of canonical singularities and projection formula give

$$
Rg_*\mathcal O_X(g^*A)\simeq\mathcal O_Y(A),
\qquad
H^i(Y,\mathcal O_Y(A))\simeq H^i(X,\mathcal O_X(g^*A)).
\tag{5}
$$

Here $R^ig_*\mathcal O_X=0$ for $i>0$ and $g_*\mathcal O_X=\mathcal O_Y$. Smooth Riemann–Roch is applied only on $X$, so (5) yields the exact formula

$$
\chi(Y,\mathcal O_Y(A))
=\frac{(g^*A)^3}{6}+\frac{c_2(X)g^*A}{12}.
\tag{6}
$$

The constant term is zero because $K_X\simeq\mathcal O_X$ and $\dim X=3$. Formula (6) is an identity for the actual Cartier sheaf on the coarse variety. It does not replace $c_2(X)$ by an unspecified coarse or orbifold Chern class. In a different singular Riemann–Roch presentation, all local correction terms must together give the same value as (6); none is silently dropped here.

For completeness, if $L$ is a nef divisor of numerical dimension two on a smooth projective threefold, then $H^1(X,\mathcal O_X(-L))=0$. Choose a smooth ample surface $S$. Surface Kawamata–Viehweg vanishing gives $H^1(S,\mathcal O_S(-L))=0$, since $L|_S$ is nef and big. Threefold Kodaira vanishing gives $H^1(X,\mathcal O_X(-L-S))=0$. The restriction sequence proves the assertion. With $K_X\simeq\mathcal O_X$, Serre duality therefore gives $H^2(X,\mathcal O_X(L))=0$.

Apply this with $L=mg^*D$, $m>0$. Both $H^0(X,L)$ and $H^0(X,-L)$ vanish, the former by (1) and the latter by ample degree. Hence $H^3(X,L)=0$. Formula (6) gives $\chi(X,L)=0$, so $H^1(X,L)=0$ as well. Duality and (5) prove

$$
\boxed{H^i(Y,\mathcal O_Y(mD))=0
\quad\text{for every }m\ne0\text{ and every }i.}
\tag{7}
$$

The same proof applies to a Cartier $B$ with $aB\sim bD$, $a,b>0$, and $H^0(Y,B)=0$. In particular, the exact group needed by an Atiyah-square argument is

$$
H^2(Y,\mathcal O_Y(-B))=0.
\tag{8}
$$

## The stack stratum and its conormal pairing

Work near one fixed singular component $C$. Let $\pi:\mathcal Y\to U$ be the canonical smooth Deligne–Mumford stack of an open neighbourhood $U\subset Y$ containing $C$ and no isolated singular point. Locally it has the form

$$
\mathcal Y=[(\Delta\times\mathbf C^2)/G],
\qquad G\subset\operatorname{SL}_2(\mathbf C),
\tag{9}
$$

where $G$ acts trivially on $\Delta$ and is the nontrivial finite group of the transverse ADE singularity. Existence and the étale-local characterization of this canonical stack are recalled in [Geraschenko–Satriano, *A “bottom up” characterization of smooth Deligne–Mumford stacks*, background and Remark 5, p. 2](https://arxiv.org/pdf/1503.05478#page=2).

Let $\mathcal C=(\pi^{-1}C)_{\mathrm{red}}$, let $p:\mathcal C\to C$ be its coarse map, and let $\mathcal I$ be the ideal of $\mathcal C$ in $\mathcal Y$. The curve $\mathcal C$ is a finite gerbe over $C$; there are no exceptional stacky points with a larger stabilizer. This is where constant ADE local product type is used. Its conormal bundle is

$$
V=\mathcal I/\mathcal I^2,
\qquad\operatorname{rank}V=2.
\tag{10}
$$

Because (9) has determinant-one stabilizer action and no divisorial ramification, $K_{\mathcal Y}=\pi^*K_U\simeq\mathcal O_{\mathcal Y}$. Also $K_{\mathcal C}=p^*K_C\simeq\mathcal O_{\mathcal C}$. Adjunction therefore gives

$$
\det V\simeq\mathcal O_{\mathcal C}.
\tag{11}
$$

The resulting alternating pairing identifies $V$ with $V^*$. For every $j\ge0$, its symmetric power has a nondegenerate invariant pairing

$$
\operatorname{Sym}^jV\otimes\operatorname{Sym}^jV
\longrightarrow\mathcal O_{\mathcal C}.
\tag{12}
$$

Put $E_j=p_*\operatorname{Sym}^jV$. These are vector bundles on $C$. In a gerbe chart they are precisely the invariant summands of the corresponding representations. Taking invariants is exact, by finite-group averaging in characteristic zero. The restriction of (12) to the invariant summand is nondegenerate: an invariant vector orthogonal to every invariant vector is orthogonal to every vector after averaging the second argument. Consequently

$$
E_j\simeq E_j^*,\qquad\deg E_j=0.
\tag{13}
$$

No splitting of $V$, no trivialization of the gerbe and no absence of diagram monodromy are assumed in (13).

## The actual coarse infinitesimal neighbourhood

For $n\ge0$, define the coherent quotient algebra

$$
\mathcal O_{Z_n}
=\pi_*\bigl(\mathcal O_{\mathcal Y}/\mathcal I^{n+1}\bigr).
\tag{14}
$$

Exactness of $\pi_*$ makes this a quotient of $\mathcal O_U$. It defines an ordinary closed subscheme supported on $C$, and hence a closed subscheme of $Y$, by gluing the unit ideal on $Y\setminus C$. In a local chart (9) its functions are

$$
\bigl(\mathcal O_{\Delta}[x,y]/(x,y)^{n+1}\bigr)^G.
\tag{15}
$$

These are the coarse images of the stack's normal-order thickenings. They need not equal the ordinary powers of the reduced ideal of $C$ in $Y$.

Regularity of the embedding $\mathcal C\subset\mathcal Y$ and exactness of invariants give a filtration of $\mathcal O_{Z_n}$ with successive quotients

$$
E_0,E_1,\ldots,E_n,
\qquad E_0=\mathcal O_C.
\tag{16}
$$

Let $L=\mathcal O_C(D)$. Since $C$ is elliptic and $\deg L=0$, (13) and Riemann–Roch on $C$ give, for every integer $m$,

$$
\chi(Y,\mathcal O_{Z_n}(mD))
=\sum_{j=0}^n\chi(C,E_j\otimes L^m)=0.
\tag{17}
$$

Write $J_n=\ker(\mathcal O_Y\to\mathcal O_{Z_n})$. By (7) and cohomological $1$-ampleness,

$$
H^1(Y,\mathcal O_Y(mD))=0,
\qquad H^2(Y,J_n(mD))=0
\qquad(m\gg0).
$$

The quotient sequence proves $H^1(Z_n,\mathcal O_{Z_n}(mD))=0$. Equation (17) then makes its degree-zero cohomology vanish too. The last filtration layer is a subsheaf $E_n\hookrightarrow\mathcal O_{Z_n}$, so

$$
\boxed{H^0(C,E_n\otimes L^m)=0\qquad(m\gg0).}
\tag{18}
$$

The threshold may depend on $n$. This is sufficient: a positive-degree subbundle of $E_n$ would, after every degree-zero twist $L^m$, have positive Euler characteristic and hence a section. Equation (18) rules it out. Therefore every $E_n$ is semistable of degree zero.

## A finite elliptic uniformizing cover

There is a finite étale surjective map

$$
q:C'\longrightarrow\mathcal C
\tag{19}
$$

from a smooth elliptic curve. One may choose it Galois, so $\mathcal C\simeq[C'/H]$ for a finite group $H$, which is allowed to act ineffectively on $C'$. The induced map $f=pq:C'\to C$ is finite étale.

Here is the relevant covering argument. The uniformization theorem for a gerbe over an elliptic curve gives

$$
1\longrightarrow G\longrightarrow\Pi
\longrightarrow\mathbf Z^2\longrightarrow1,
\tag{20}
$$

and $\mathcal C\simeq[\mathbf C/\Pi]$, with the action through the lattice quotient. This is [Behrend–Noohi, Proposition 7.5 and Corollary 7.7, pp. 20–21](https://arxiv.org/pdf/math/0504309#page=20). A finite-index torsion-free subgroup avoiding $G$ can also be obtained directly. The centralizer of $G$ in $\Pi$ has finite index, since $G$ is finite. Its kernel over its image lattice is $Z(G)$ and is central. If $x,y$ lift a basis of that lattice, their commutator lies in the finite central group $Z(G)$. For a sufficiently divisible positive integer $r$, $x^r,y^r$ commute; they generate a copy of $\mathbf Z^2$ mapping injectively onto a finite-index sublattice. This subgroup meets $G$ trivially. Taking its core in $\Pi$ makes it normal while preserving those properties. The corresponding quotient of $\mathbf C$ is $C'$, and its finite quotient stack is $\mathcal C$.

The covering is holomorphic; on compact curves it is algebraic. Equivalently one may use the algebraic–analytic comparison for finite étale stack covers. No covering of the whole threefold follows from (19).

## Semistability on the uniformizing curve

Let $V'=q^*V$. Its determinant is trivial. Suppose it were unstable. Its unique maximal destabilizing line subbundle $A'\subset V'$ has positive degree. The $H$-equivariant structure of $V'$ preserves this unique line, so $A'$ descends to a line subbundle $A\subset V$ on $\mathcal C$.

Choose $r>0$ divisible by the orders of the finite stabilizers. They then act trivially on every fibre of $A^{\otimes r}$. Thus

$$
A^{\otimes r}\simeq p^*P
\tag{21}
$$

for a line bundle $P$ on $C$. This descent is immediate in the local presentation as a finite gerbe: a representation with trivial inertia is a vector bundle on its coarse base. Since $f^*P=(A')^{\otimes r}$,

$$
\deg P=\frac{r\deg A'}{\deg f}>0.
$$

The injection $A^{\otimes r}\hookrightarrow\operatorname{Sym}^rV$, followed by exact coarse pushforward, gives

$$
P\hookrightarrow E_r.
\tag{22}
$$

This contradicts the semistability proved from (18). Therefore

$$
\boxed{V'\text{ is semistable of degree zero, and }\det V'\simeq\mathcal O_{C'}.}
\tag{23}
$$

The argument handles cyclic and noncyclic ADE groups uniformly. In particular it does not presume that the two transverse eigendirections can be globally labelled.

## Passing to the formal neighbourhood

Finite étale covers lift uniquely through nilpotent thickenings. For schemes this is [Stacks Project, Lemma 58.8.3, Tag 0BQB](https://stacks.math.columbia.edu/tag/0BQB); the stack statement follows by applying the same equivalence in étale charts and descending its unique lifts.

Consequently (19) lifts compatibly through every $\mathcal O_{\mathcal Y}/\mathcal I^{n+1}$, giving a finite étale cover of the formal completion $\widehat{\mathcal Y}_{\mathcal C}$ by a smooth formal neighbourhood $\mathfrak U$ of $C'$. It has conormal $V'$. Locally at a point of $C'$, this formal space is the completion along the central curve of a smooth three-dimensional quotient chart. No analytic convergence or global algebraization of $\mathfrak U$ is asserted.

The elliptic zero-twist proof is valid on this formal neighbourhood. Its bundle classification and first nonzero jet use only $C'$ and $V'$; its weight normalization is an induction on the normal order. The final divisorial-zero test takes a further maximal-ideal completion, giving $\mathbf C[[t,x,y]]$. Thus the same proof applies word for word up to that last test. If a formal axis contains the completed coefficient ideal, that ideal has height at most one. Completion is faithfully flat over the actual smooth local quotient chart, so the corresponding holomorphic section has a divisorial zero in that chart. This is exactly the contradiction used in the accepted theorem.

## Torsion of the occupied twist

Assume, toward a contradiction, that $M=\mathcal O_C(B)$ is nontorsion. Reflexive forms on a quotient chart are the invariant holomorphic forms on its smooth cover, so (2) lifts to a section of

$$
\Omega_{\mathcal Y}^1\otimes\pi^*\mathcal O(B)
\quad\text{or}\quad
T_{\mathcal Y}\otimes\pi^*\mathcal O(B),
\tag{24}
$$

where the second identification uses the volume form when $p=2$.

Every nontrivial finite subgroup of $\operatorname{SL}_2$ has no fixed vector in its defining representation. On the stratum, the only invariant cotangent or tangent direction in (9) is therefore the direction along $C$. Exactness of invariants in the tangent and cotangent restriction sequences gives

$$
p_*(\Omega_{\mathcal Y}^1|_{\mathcal C})\simeq\Omega_C^1\simeq\mathcal O_C,
\qquad
p_*(T_{\mathcal Y}|_{\mathcal C})\simeq T_C\simeq\mathcal O_C.
\tag{25}
$$

Since $H^0(C,M)=0$, the lifted section (24) vanishes along $\mathcal C$. Pulling it to $\mathfrak U$, it vanishes along $C'$ and has degree-zero twist $f^*M$.

The pulled section is not identically zero: vanishing at every normal order would give a zero germ by Krull intersection, and hence a zero section on a nonempty open set of $Y$. It also has no divisorial zero in any smooth quotient chart. Indeed a chart divisor maps to a divisor on $Y$, and its generic point lies over $Y_{\mathrm{reg}}$, where the quotient map is étale and vanishing is detected after pullback. This would contradict the accepted divisorial freeness of (2).

Now (23) and the formal version of the elliptic zero-twist theorem force $f^*M$ to be torsion. The norm along the finite étale map $f:C'\to C$ satisfies

$$
\operatorname{Nm}_f(f^*M)=M^{\otimes\deg f}.
$$

Hence $M$ itself is torsion, the required contradiction. This proves (3).

## The precise Atiyah defect on the stack

The preceding proof removes the singular curve rather than pretending the foliation is already regular there. For clarity, the direct square argument has the following exact form. Suppose a twisted vector field on a smooth canonical stack defines a divisorially nonvanishing map

$$
a:F=\pi^*\mathcal O_Y(-B)\longrightarrow T_{\mathcal Y}.
$$

Let $I_a$ be the ideal generated by its local coefficients. Dualizing the anchor gives

$$
0\longrightarrow K\longrightarrow\Omega_{\mathcal Y}^1
\longrightarrow I_aF^*\longrightarrow0,
\qquad
(\bigwedge^2K)^{**}\simeq F.
\tag{26}
$$

The kernel $K$ is reflexive of rank two: it is the kernel of a map from a vector bundle to a torsion-free sheaf, so the depth lemma gives the required depth at least two. The determinant identity in (26) holds off the codimension-two zero set and extends reflexively. Exterior multiplication factors through the natural map $F\to\Omega_{\mathcal Y}^2$ given by contraction with the volume form. This follows off the zero set and extends because the target is locally free.

For a local frame $v_i$ of $F$, write $f_i=\operatorname{div}_\Omega(a(v_i))$. Under $v_j=g_{ij}v_i$,

$$
f_j=g_{ij}f_i+a(v_i)(g_{ij}).
$$

The last term belongs to $I_a$. Thus the residues define a global section

$$
\delta_a\in H^0\bigl(\mathcal Y,(\mathcal O_{\mathcal Y}/I_a)\otimes F^*\bigr).
\tag{27}
$$

It is the exact local lifting obstruction for the volume-form partial connection used in the smooth proof. If $\delta_a=0$, its local connection forms lift through the surjection in (26). Their Čech differences then give $\gamma\in H^1(\mathcal Y,K)$ mapping to $c_1(F)$. Cup product followed by exterior multiplication and reflexive determinant yields

$$
c_1(F)^2\in\operatorname{im}\left[
H^2(\mathcal Y,F)\longrightarrow H^2(\mathcal Y,\Omega_{\mathcal Y}^2)
\right].
\tag{28}
$$

If $\mathcal Y$ is the global canonical stack and $F$ is a Cartier pullback, exact coarse pushforward gives

$$
H^2(\mathcal Y,F)=H^2(Y,\mathcal O_Y(-B)).
\tag{29}
$$

Therefore (8) kills (28) when its lifting hypothesis holds. The quotient-space Hodge identification recorded in [the reflexive Euler calculation](canonical-reflexive-euler.md#quotient-singularity-consequence) identifies this Chern square with the usual rational cohomological square of the Cartier class on $Y$; its pairing with an ample Cartier divisor is $B^2H$. Thus the same numerical contradiction would follow. The crucial missing assertion in an automatic reflexive extension is $\delta_a=0$, not the determinant identity alone. Reduced vanishing of a divergence on $C$ would not prove its vanishing on the full coefficient-zero scheme. The proof of (3) avoids any unproved assertion about (27).

## Endpoint consequence and scope

At the general endpoint, write the occupied degree in its established lattice form

$$
aB\sim bD+M_0,
\qquad a,b>0,
\qquad M_0\in R\cap\operatorname{Pic}(Y).
$$

For every ADE singular component, (3) forces

$$
\mathcal O_C(M_0+bD)\text{ torsion},
\qquad \mathcal O_C(M_0)\text{ nontorsion}.
\tag{30}
$$

Thus an ADE ambient singular curve now imposes the same nonzero radical restriction as a smooth-locus elliptic zero curve. In particular, if $B$ is rationally proportional to $D$, an occupied form excludes every singular curve. The accepted isolated-point exclusion then makes $Y$ smooth. With $R=0$, all occupied degrees are on this ray, and the accepted smooth regularity, Bott and Atiyah-square arguments exclude them, proving (4).

The conclusion concerns the allowed zero-$D^2$ twisted one-forms and two-forms. It does not produce such a form, eliminate the remaining pattern $(0,0)$, bound the Hessian radical, or bound the number or ADE ranks of singular curves in the form-free branch. No absolute Hodge-number bound follows from (4) alone.
