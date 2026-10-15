# Hyperplane splitting locus

Date: 2026-10-16. Status: new geometric deduction, pending review. The singular-section argument and finite-locus consequence are proved below. No new integration or absolute Hodge bound is claimed.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, let $H$ be very ample, and write

$$
r=h^0(X,H),\qquad V_m=H^1(X,T_X(-mH)),\qquad
K_f=\ker(f:V_2\longrightarrow V_1).
$$

The following statements hold.

* For a general $f\in H^0(X,H)$, the multiplication map $f:V_2\to V_1$ is injective. This needs no Picard-rank or Chern-number assumption.
* If $S=(f)$ is integral and singular and $r\ge6$, then $K_f=0$.
* For an integral member $S=(f)$ and every $m\ge3$, multiplication $f:V_m\to V_{m-1}$ is injective, with no restriction on $r$ and no smoothness assumption on $S$.
* Consequently, if every member of $|H|$ is integral and $r\ge6$, the projective rank-drop locus

    $$
    D=\{[f]\in |H|:K_f\ne0\}
    $$

    is finite and consists entirely of smooth members. There is a codimension-one vector subspace $F\subset H^0(X,H)$ such that multiplication by every nonzero $f\in F$ is injective on $V_2$.
* Under the same hypotheses, the classes annihilated by at least one nonzero primitive section form a finite union of vector lines in $V_2$, or just the origin. Thus, if $v_2\ge2$, a general $\eta\in V_2$ satisfies $f\eta\ne0$ for every nonzero $f\in H^0(X,H)$.
* In this situation, if $v_2=\dim V_2>0$, then

    $$
    \boxed{v_1\ge v_2+r-2.}
    \tag{1}
    $$

The integrality assumption holds when $\operatorname{Pic}(X)=\mathbf ZH$ with $H$ ample and primitive. Indeed, every effective prime divisor has class $aH$ with integer $a>0$, so a divisor of class $H$ has exactly one component, of multiplicity one.

There is also a separate two-section statement. If $f,g$ are independent and have no common divisorial component, then for every $m\ge2$,

$$
\boxed{\ker(f:V_m\to V_{m-1})\cap\ker(g:V_m\to V_{m-1})=0.}
\tag{2}
$$

Thus under $\operatorname{Pic}(X)=\mathbf ZH$, the annihilator in $H^0(X,H)$ of any nonzero class in $V_m$, $m\ge2$, has dimension at most one.

## Restriction and tangent splitting

For any effective Cartier member $S=(f)$, restriction gives

$$
0\longrightarrow T_X(-2H)\xrightarrow{f}T_X(-H)
\longrightarrow T_X|_S(-H)\longrightarrow0.
\tag{3}
$$

The negative Kodaira–Akizuki–Nakano vanishing $H^0(X,T_X(-H))=H^0(X,\Omega_X^2(-H))=0$ identifies

$$
K_f=H^0(S,T_X|_S(-H)).
\tag{4}
$$

For smooth $S$, adjunction gives $K_S=H|_S$. The twisted tangent-normal sequence is

$$
0\longrightarrow T_S(-H)\longrightarrow T_X|_S(-H)
\longrightarrow\mathcal O_S\longrightarrow0.
\tag{5}
$$

Here $T_S(-H)\simeq\Omega_S^1(-2H)$ has no sections by the same negative vanishing theorem. Consequently $\dim K_f\le1$, and $K_f\ne0$ is equivalent to splitting (5), or equivalently the original tangent-normal sequence. These identifications are recorded in [the preceding multiplication-kernel note](negative-bracket-multiplication-kernel.md). The vanishing input is [Akizuki–Nakano, Theorem 1′, printed p. 269](https://www.jstage.jst.go.jp/article/pjab1945/30/4/30_4_266/_pdf/-char/ja#page=4).

## Singular section

Suppose $S$ is integral and singular. The differential of its local defining equation gives a canonical morphism

$$
df:T_X|_S(-H)\longrightarrow\mathcal O_S.
$$

For a global section $u$ of its source, $df(u)$ is a constant because $H^0(S,\mathcal O_S)=\mathbf C$. At a singular point of $S$, the fiber of $df$ is zero, so this constant is zero. The dual conormal sequence therefore identifies $u$ with a section of $T_S(-H)$. It suffices to prove that

$$
H^0(S,T_S(-H))\ne0
\quad\Longrightarrow\quad
S\text{ is a projective cone}.
\tag{6}
$$

This implication uses a lifting vanishing that is available even when $S$ is singular. The sequence

$$
0\longrightarrow\mathcal O_X(-2H)\longrightarrow\mathcal O_X(-H)
\longrightarrow\mathcal O_S(-H)\longrightarrow0
$$

and Kodaira vanishing with Serre duality give

$$
H^1(S,\mathcal O_S(-H))=0.
\tag{7}
$$

Put $L=H|_S$ and let $p:P=\operatorname{Tot}(L^{-1})\setminus S\to S$ be the associated $\mathbf G_m$-torsor. Locally on a trivialization of $L$, $P$ is a product with $\mathbf G_m$. Its tangent sheaf therefore gives an exact sequence of weight-$-1$ pieces

$$
0\longrightarrow L^{-1}\longrightarrow(p_*T_P)_{-1}
\longrightarrow T_S\otimes L^{-1}\longrightarrow0.
\tag{8}
$$

This remains exact on a singular $S$: on each product chart it is the direct decomposition into the fiber derivation and derivations on $S$. No local freeness of $\Omega_S^1$ is required. Equation (7) lifts any nonzero section in (6) to a nonzero weight-$-1$ vector field $\widetilde u$ on $P$.

Since $L$ is very ample, its degree-one sections embed $P$ as the punctured affine cone over the given projective embedding of $S$. If $A$ denotes the standard graded homogeneous coordinate ring of this embedding, the vector field induces a degree-$-1$ derivation

$$
\delta:A\longrightarrow A.
$$

To see this without assuming projective normality, first let $\widetilde u$ act on the full section ring $\bigoplus_{j\ge0}H^0(S,L^j)$. A degree-one section is sent to a constant. Hence the subalgebra generated by degree-one sections, namely $A$, is preserved. Moreover, $\delta$ is nonzero: the degree-one coordinate functions of the punctured-cone embedding generate its cotangent sheaf, so a derivation annihilating all of them is zero.

Choose a basis $x_0,x_1,\ldots,x_{r-2}$ of $A_1$ with

$$
\delta(x_0)=1,\qquad \delta(x_i)=0\quad(i>0).
$$

Here $\dim A_1=r-1$, because $H^1(X,\mathcal O_X)=0$ makes restriction $H^0(X,H)/\mathbf C f\to H^0(S,L)$ an isomorphism. If $I\subset\mathbf C[x_0,\ldots,x_{r-2}]$ is the homogeneous ideal of $S$, then $I$ is stable under $\partial/\partial x_0$. In characteristic zero this implies

$$
I=(I\cap\mathbf C[x_1,\ldots,x_{r-2}])\,\mathbf C[x_0,\ldots,x_{r-2}].
\tag{9}
$$

Indeed, repeated differentiation extracts the leading coefficient in $x_0$ of an element of $I$; subtract its multiple by the appropriate power of $x_0$ and induct on that degree. Equation (9) proves (6), with vertex $[1:0:\cdots:0]$.

The embedding is nondegenerate, so its homogeneous ideal has no linear terms. In the affine chart $x_0=1$, the cone vertex consequently has embedding dimension $r-2$. On the other hand, a Cartier surface inside the smooth threefold $X$ has embedding dimension at most three at every point. Therefore $r-2\le3$. This proves

$$
\boxed{S\text{ integral and singular},\quad r\ge6
\quad\Longrightarrow\quad K_f=0.}
\tag{10}
$$

## Higher negative twist

The same lifting argument gives a stronger statement after one additional negative twist. For every integral member $S=(f)$ and every $k\ge2$,

$$
H^0(S,T_X|_S(-kH))=0.
$$

Indeed, $df$ takes such a section into $H^0(S,\mathcal O_S((1-k)H))=0$, so it is a section of $T_S(-kH)$. The sequence with $\mathcal O_X(-(k+1)H)$ and $\mathcal O_X(-kH)$ gives $H^1(S,\mathcal O_S(-kH))=0$. Thus it lifts to a degree-$-k$ derivation of the punctured affine cone. This derivation kills every degree-one coordinate because its value would have degree $1-k<0$. Those coordinates generate the cotangent sheaf on the punctured cone, so the lifted vector field, and the original section, are zero.

Restriction therefore gives $f:V_m\hookrightarrow V_{m-1}$ for every $m\ge3$. If every member is integral and $v_m>0$, the same Segre dimension argument used below yields

$$
v_{m-1}\ge v_m+r-1\qquad(m\ge3).
$$

## Discriminant and finite splitting locus

The discriminant $\Delta\subset |H|$ is a hypersurface for this Calabi–Yau embedding. Here is an argument that also handles the potential dual-defective case.

If $\operatorname{codim}\Delta\ge2$, choose a general projective line $\ell\subset |H|$ avoiding $\Delta$. The pencil has a smooth complete-intersection base curve $C$, and blowing up $C$ gives a smooth projective family

$$
\pi:\widetilde X=\operatorname{Bl}_C X\longrightarrow\ell\simeq\mathbf P^1
$$

of smooth surfaces $S$. Its local system $R^2\pi_*\mathbf Q$ is constant, since $\mathbf P^1$ is simply connected. The global invariant cycle theorem therefore makes $H^2(\widetilde X,\mathbf Q)\to H^2(S,\mathbf Q)$ surjective. This is [Deligne, *Théorie de Hodge II*, Theorem 4.1.1(ii), printed p. 40](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf#page=37).

But blowup along a smooth curve adds only a $(1,1)$ class to degree-two cohomology, so $h^{2,0}(\widetilde X)=h^{2,0}(X)=0$. Adjunction and $H^1(X,\mathcal O_X)=0$ give

$$
h^{2,0}(S)=h^0(S,K_S)=r-1>0,
$$

a contradiction to surjectivity of a morphism of Hodge structures. Thus $\Delta$ has codimension one. The discriminant is the dual variety of the embedding and is irreducible, so it is a nonempty projective hypersurface.

Now assume every member is integral and $r\ge6$. The locus $D$ is projective and closed: it is defined by the maximal minors of the matrix of $f:V_2\to V_1$, whose entries are linear in $f$. Equation (10) gives $D\cap\Delta=\varnothing$. Every positive-dimensional projective subvariety meets a hypersurface, by ampleness of its defining line bundle. Consequently $D$ is finite.

For every member of $D$, the smooth-section calculation (5) makes $K_f$ one-dimensional. Hence $\bigcup_{f\ne0}K_f$ is a finite union of lines, or just the origin when $D$ is empty. In particular, if $v_2\ge2$, its complement is a nonempty Zariski open subset of $V_2$, and every class in that complement has zero annihilator in $H^0(X,H)$. This concerns a general tangent class against every primitive section, a different quantifier from generic injectivity for a fixed section.

Choose a projective hyperplane in $|H|$ avoiding the finite set $D$, and let $F\subset H^0(X,H)$ be its corresponding vector subspace. Then $\dim F=r-1$, and

$$
V_2\times F\longrightarrow V_1
$$

has no zero on a pair of nonzero vectors. If $v_2>0$, the projective dimension theorem applied to the Segre variety $\mathbf P(V_2)\times\mathbf P(F)$ and the kernel of the associated linear map $V_2\otimes F\to V_1$ gives

$$
v_1\ge v_2+\dim F-1=v_2+r-2,
$$

as claimed in (1). This proof only removes a finite set of smooth splitting sections. It does not assert that $D$ is empty.

## Generic injectivity without a Picard assumption

For completeness, generic injectivity itself holds even without the integrality hypothesis for every member and without $r\ge6$.

Suppose $K_f\ne0$ for general smooth $S=(f)$. By (5), the tangent-normal sequence then splits. Its cohomological boundary

$$
H^0(S,N_{S/X})\longrightarrow H^1(S,T_S)
$$

is the Kodaira–Spencer map of the complete hyperplane family, so it vanishes on a nonempty open subset of the smooth parameter space. The differential of the period map, which is induced by this Kodaira–Spencer map, vanishes there and hence everywhere on the connected smooth parameter space. Thus the period map is locally constant and $H^{2,0}(S)$ is a monodromy-invariant complex subspace of $H^2(S,\mathbf C)$.

Take a general Lefschetz pencil. Existence and the Picard–Lefschetz conclusions for a complex projective embedding are stated in [Deligne, *La conjecture de Weil I*, §5.1–5.5, printed pp. 289–291](https://www.numdam.org/item/PMIHES_1974__43__273_0.pdf#page=18). Let $E$ be the span of its vanishing cycles. By the invariant cycle theorem and the blowup description,

$$
E^\perp=\operatorname{im}\bigl(H^2(X,\mathbf Q)\to H^2(S,\mathbf Q)\bigr).
$$

Indeed, the exceptional divisor of the pencil blowup restricts to the base-curve class on $S$, which is the restriction of $H$. Hard Lefschetz on $X$ makes the intersection pairing nondegenerate on this image, because it is the pairing $(a,b)\mapsto\int_X a\,b\,H$. Hence $E\cap E^\perp=0$. Deligne's Corollary 5.5 gives absolute irreducibility of the monodromy action on $E$.

Strictness implies that $H^2(X)$ has only type $(1,1)$. Thus both $H^{2,0}(S)$ and $H^{0,2}(S)$ lie in $E_\mathbf C$. They are nonzero, since $h^{2,0}(S)=r-1$. The supposed locally constant period map would therefore make $H^{2,0}(S)$ a nonzero proper monodromy-invariant complex subspace of $E_\mathbf C$, contradicting absolute irreducibility.

Consequently $K_f=0$ on a nonempty Zariski open subset of $|H|$. The Zariski-open assertion follows directly from the matrix-rank description. Unlike the earlier Chern-number application, this conclusion requires neither $c_2(X)H<2H^3$ nor exclusion of a Fano extension.

## Two-section annihilator

Suppose $f,g$ have no common divisorial component, and put $C=(f=g=0)$. Their Koszul sequence, tensored with $T_X(-(m-2)H)$, is

$$
0\longrightarrow T_X(-mH)
\xrightarrow{(-g,f)}T_X(-(m-1)H)^{\oplus2}
\longrightarrow T_X(-(m-2)H)\mathcal I_C
\longrightarrow0.
\tag{11}
$$

For $m=2$, the last sheaf has no sections because it is a subsheaf of $T_X$ and $H^0(X,T_X)=H^{2,0}(X)=0$. For $m>2$, negative Kodaira–Akizuki–Nakano vanishing gives the same conclusion. The long exact sequence proves (2).

In particular, even at an exceptional smooth member in the finite set $D$, its nonzero kernel class cannot be annihilated by an independent primitive section. The tactic of imposing several primitive-section annihilations on the same nonzero negative tangent direction is therefore unavailable.

There is an exact description of the residual common obstruction target. Write $W_m=H^2(X,T_X(-mH))$, and suppose $C$ is smooth. Two Koszul/restriction sequences give

$$
\boxed{
\ker\bigl(W_4\xrightarrow{(-g,f)}W_3^{\oplus2}\bigr)
\simeq
\frac{\ker\bigl(V_2\to H^1(C,T_X|_C(-2H))\bigr)}{fV_3+gV_3}.
}
\tag{12}
$$

For clarity, put $J=T_X(-2H)\mathcal I_C$ and use

$$
0\to T_X(-4H)\to T_X(-3H)^{\oplus2}\to J\to0,
\qquad
0\to J\to T_X(-2H)\to T_X|_C(-2H)\to0.
$$

Adjunction gives $K_C=2H|_C$, and the tangent-normal sequence on $C$ reads

$$
0\to\mathcal O_C(-4H)\to T_X|_C(-2H)
\to\mathcal O_C(-H)^{\oplus2}\to0.
$$

Thus $H^0(C,T_X|_C(-2H))=0$, which identifies $H^1(J)$ with the numerator of (12); the first sequence gives its denominator. If $d=H^3$, Riemann–Roch on $C$ also gives $g(C)=d+1$ and $h^1(C,T_X|_C(-2H))=9d$. The residual restriction kernel in (12) need not vanish from curve negativity alone.

## Scope

The established bracket relation $q_4(K_f)\subseteq\ker(f:W_4\to W_3)$ remains valid. This note controls where its tangent source can occur: generically nowhere; for integral primitive systems with $r\ge6$, at only finitely many smooth hyperplane sections; and never simultaneously for two independent primitive sections on the same nonzero tangent class.

No calculation here proves that the quadratic obstruction vanishes at one of those exceptional smooth sections. In particular, the finite-locus theorem does not replace the missing control of the actual weight-four obstruction, and it does not imply injectivity for every nonzero section of the full linear system.
