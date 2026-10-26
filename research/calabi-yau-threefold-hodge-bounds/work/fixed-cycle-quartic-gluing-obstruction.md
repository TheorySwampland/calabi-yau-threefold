# The exact global quartic gluing obstruction

Date: 2026-10-27. Status: an exact multiplication reduction, pending separate mathematical review. The primitive quartic space is an extension of the intrinsic fixed-scheme cokernel by an explicit finite attachment quotient. The latter includes mixed products, degree-one times degree-three products, and a transgression of actual quadratic relations on the fixed scheme. The subsequent [exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md) proves that this attachment quotient vanishes for the actual source, with every multiplicity retained. The reduction below records the individual multiplication mechanisms.

## Result

Let $S$ be the actual smooth canonical resolution in the large-volume minimum-selector branch. Write

$$
|K_S|=|M|+Z,
\qquad D=C+F\in|K_S|,
\qquad F=Z,
\tag{1}
$$

where $C$ is a general integral moving member. Put $A=K_S|_D$, so $A^2=\omega_D$. The actual section ring $R=\bigoplus H^0(X,dH)$ has the same primitive quartic space as the half-canonical ring of $(D,A)$, by the two actual degree-one restriction sequences.

Define the intrinsic fixed-scheme quotient

$$
Q_F=\frac{H^0(F,A_F^4)}{\operatorname{im}\operatorname{Sym}^2H^0(F,A_F^2)}.
\tag{2}
$$

There is an exact sequence of actual vector spaces

$$
\boxed{0\longrightarrow\operatorname{coker}\tau
\longrightarrow Q_4(R)
\longrightarrow Q_F\longrightarrow0,}
\tag{3}
$$

where $\tau$ is the quadratic-relation transgression defined below on the finite scheme $C\cap F$. All multiplicities in $F$ are retained. In particular,

$$
\boxed{q_4=\dim Q_F+\dim\operatorname{coker}\tau.}
\tag{4}
$$

If the full fixed support is a disjoint union of the selected elliptic blocks and pure null configurations, and every elliptic block is isolated or has nontrivial normal character, [intrinsic multiplication](elliptic-chain-quartic-multiplication.md) gives $\dim Q_F=s$, the number of elliptic blocks. Thus (4) becomes

$$
q_4=s+\dim\operatorname{coker}\tau.
\tag{5}
$$

This is an exact global statement for arbitrary fixed multiplicity. The [exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md#result) now proves $\operatorname{coker}\tau=0$ without the coefficient-one or primitive-multiplicity hypotheses. Hence (5) reduces to $q_4=s$ for every multiplicity in the stated disjoint nontrivial-character branch. A higher-section positive fixed component or an attachment to one remains part of the full $F$; the theorem identifies the full intrinsic quotient and does not discard such components.

## The finite attachment module

Let $T=C\cap F$, put $J=\mathcal I_{T/C}$, and write $A_C=A|_C$. Residual duality gives

$$
\omega_C\simeq J\otimes A_C^2.
\tag{6}
$$

On the smooth resolution, $J=\mathcal O_C(-Z)$ is invertible. The same formula and the argument below also apply after the canonical contraction, with the actual residual scheme $F$, even when $C$ and $J$ are non-Gorenstein and noninvertible.

The kernel of degree-four restriction onto $F$ is

$$
K_4=H^0(C,J A_C^4).
\tag{7}
$$

Products of two sections of $\omega_C$, extended by zero to $D$, fill

$$
K_{22}=H^0(C,J^2A_C^4)\subseteq K_4.
\tag{8}
$$

Indeed $C$ is integral and its normalization is nonhyperelliptic, as established in [the moving-curve argument](even-cover-quartic-generator-bound.md#the-moving-curve-is-not-hyperelliptic). Max Noether gives surjectivity onto the torsion-free square of its dualizing sheaf. For the possibly non-Gorenstein image curve, use [Gagliardi–Martins, arXiv:2202.09349, p. 2, with the power convention on p. 3](https://arxiv.org/pdf/2202.09349#page=2). The torsion-free square is $J^2A_C^4$, and its product inclusion into $\omega_D^2$ is injective by restriction to the integral component $C$.

Set

$$
\mathcal B=(J/J^2)\otimes A_C^4,
\qquad
G=\operatorname{im}\bigl(K_4\longrightarrow H^0(T,\mathcal B)\bigr).
\tag{9}
$$

The exact ideal-square sequence identifies

$$
K_4/K_{22}\simeq G.
\tag{10}
$$

It is important to use the image $G$, rather than assume that restriction onto the entire finite module is surjective.

## The required restriction is surjective

Put

$$
V_q=H^0(D,A^q),\qquad W_q=H^0(F,A_F^q),
\qquad U=H^0(C,\omega_C).
\tag{11}
$$

Restriction $V_q\to W_q$ is surjective for $q=2,3,4$. For $q=2$, the exact sequence is

$$
0\longrightarrow\omega_C
\longrightarrow\omega_D
\longrightarrow A_F^2\longrightarrow0.
\tag{12}
$$

The map $H^1(\omega_C)\to H^1(\omega_D)$ is dual to restriction of constants from $D$ to $C$, hence is an isomorphism. Here $H^0(D,\mathcal O_D)=\mathbf C$ follows from the negative canonical divisor sequence and nef-big vanishing, including when $D$ is nonreduced. This proves surjectivity in degree two and identifies the kernel with $U$.

For $q=3,4$, the kernel sheaf is

$$
J A_C^q=\omega_C\otimes A_C^{q-2}.
\tag{13}
$$

Its first cohomology is dual to $H^0(C,A_C^{2-q})$, which is zero because $A_C$ has positive degree. In the non-Gorenstein case this uses $\mathcal Hom(\omega_C,\omega_C)=\mathcal O_C$, so the same duality calculation is valid. Thus

$$
V_q\twoheadrightarrow W_q\qquad(q=2,3,4).
\tag{14}
$$

Every section of $V_1$ vanishes on the full fixed scheme, so

$$
P:=V_1=H^0(C,J A_C).
\tag{15}
$$

On the original smooth surface, this follows directly from the definition of the full canonical fixed divisor. The actual degree-one restriction sequence identifies $V_1$ with the quotient of the surface canonical section space by the defining section of $D$.

## Two mixed multiplication maps

There are well-defined maps

$$
\begin{aligned}
\gamma_{22}:U\otimes W_2&\longrightarrow G,\\
\gamma_{13}:P\otimes W_3&\longrightarrow G.
\end{aligned}
\tag{16}
$$

For $\gamma_{22}$, lift a section of $W_2$ to $V_2$ using (14), multiply by the section of $U$ extended by zero, and take its class modulo $K_{22}$. A different lift differs by a section of $U$, whose product already lies in $K_{22}$. Thus the result does not depend on the lift.

For $\gamma_{13}$, lift a section of $W_3$ to $V_3$, multiply by its factor in $P$, and again reduce modulo $K_{22}$. A different lift is a section of $J A_C^3$; multiplication by $P=H^0(J A_C)$ lies in $H^0(J^2A_C^4)=K_{22}$. Thus this map is also independent of the lift.

Define

$$
\Gamma=\operatorname{im}\gamma_{22}+\operatorname{im}\gamma_{13}\subseteq G.
\tag{17}
$$

The second summand is essential. A failure of the doubled-canonical mixed products alone need not survive in the actual primitive quartic quotient, because degree-one times degree-three products may fill it.

## The quadratic-relation transgression

Let

$$
I_2(F)=\ker\bigl(\operatorname{Sym}^2 W_2\longrightarrow W_4\bigr).
\tag{18}
$$

For $q\in I_2(F)$, lift its degree-two factors to $V_2$. Its product lies in $K_4$, since its restriction to $F$ is zero. Its class modulo $K_{22}$ lies in $G$. Changing the lifts changes that class by products involving a factor in $U$, hence by $\operatorname{im}\gamma_{22}$. Therefore there is a canonical linear map

$$
\boxed{\tau:I_2(F)\longrightarrow G/\Gamma.}
\tag{19}
$$

The map depends on the actual gluing of $C$ and the thick fixed scheme inside $D$. The intrinsic multiplication cokernel $Q_F$ does not record it. In particular, one cannot infer a nonzero global quartic correction merely from a failure of one canonical restriction map: (19) may still fill the missing finite classes.

## Exactness

The actual primitive quartic quotient on $D$ is

$$
Q_4(R)\simeq
\frac{V_4}{\operatorname{im}(\operatorname{Sym}^2V_2)+P V_3}.
\tag{20}
$$

Restriction onto $F$ induces its surjection to $Q_F$. Every product in $P V_3$ vanishes there. A product expression in $\operatorname{Sym}^2V_2$ vanishes there precisely when its image in $\operatorname{Sym}^2W_2$ is a relation in $I_2(F)$; the kernel of the symmetric-square restriction is generated by products with at least one factor in $U$.

Now divide the restriction kernel $K_4$ by $K_{22}$, which is already filled by (8). Products with a factor in $U$ give $\operatorname{im}\gamma_{22}$, and the products in $P V_3$ give $\operatorname{im}\gamma_{13}$. Lifted quadratic relations give exactly the image of $\tau$. Therefore

$$
\ker\bigl(Q_4(R)\to Q_F\bigr)
\simeq\frac{G/\Gamma}{\operatorname{im}\tau}
=\operatorname{coker}\tau.
\tag{21}
$$

This proves (3)–(5).

## Why finite intrinsic stabilization does not remove this term

For a selected elliptic block, the intrinsic cokernel stabilizes at $P_{\min(m,n+1)}$ and is one-dimensional whenever the normal character is nontrivial. This identifies the corresponding summand of $Q_F$ when the full fixed support decomposes into those blocks. It does not identify $G$, either mixed multiplication map, or the transgression in (19).

The difference is visible after contracting the null chain. For the remainder of this section assume that the full positive fixed support consists of the disjoint selected blocks, so no outside positive fixed component contributes to the attachment being computed. At an end $A_{N-1}$ point, with $N=n+1$, the actual multiplicity-$m$ divisor has symbolic ideal

$$
I_m=y^q(y,z^r)\subset\mathbf C[[x,y,z]]/(xy-z^N),
\qquad m=qN+r,\quad0<r<N,
\tag{22}
$$

and $I_m=(y^q)$ if $r=0$. For $1\le m\le N$, it is the local complete intersection $(y,z^m)$ in the ambient smooth threefold; the primitive-multiplicity theorem controls all mixed layers. Beyond that interval, the reduced attachment to the moving curve can have length greater than two. Global generation of the canonical module and its embedding on the Gorenstein locus no longer automatically imply the required evaluation on that larger finite module.

More precisely, let $p$ be the chain attachment and $T=K|_E(-p)$. The full transform of the symbolic ideal is $qP_N+P_r$. Its restriction gives

$$
\mathcal O_E(K-qP_N-P_r)
\simeq\mathcal O_E((q+1)p)\otimes T^{m+1}.
\tag{23}
$$

If $r>0$, the local residual determinant on the reduced end curve has the additional factor $x$. Thus the reduced attachment $Q=C\cap E$ has

$$
\mathcal O_E(Q)\simeq
\begin{cases}
\mathcal O_E((q+1)p)\otimes T^{m+1},&r=0,\\
\mathcal O_E((q+2)p)\otimes T^{m+1},&r>0.
\end{cases}
\tag{24}
$$

Excess null multiplicity is absorbed by zeros at $p$ of the residual coefficient and does not change this class. Thus $m\le N$ is exactly the initial window in which this attachment has length two (including $m=N$). Nontriviality of $T$ does not prevent the larger attachment in (24), and does not by itself prove the vanishing of (21).

The [first-overflow calculation](first-overflow-canonical-jet.md) now removes the concentrated length-three bottom evaluation obstruction. Its exact dual sheaf $I^{-1}$ has degree three and is noninvertible at the attachment. A missing canonical jet would generate a subsheaf $\mathcal O_C+f\mathcal O_C\subseteq I^{-1}$ whose pencil has degree at most two on the normalization: a proper subsheaf already has degree at most two, while equality retains a strictly positive local loss at the nonfree stalk. This contradicts the established genus and nonhyperellipticity of that normalization. The bottom canonical evaluation is therefore surjective, including for nontrivial two-torsion $T$.

This closes that specific concentrated first-overflow evaluation; it does not identify every larger attachment or every higher mixed layer with this length-three module. The subsequent [Artin-radical and pencil-naturality argument](canonical-quartic-fixed-quotient.md) proves that the total quotient (21) is zero in the unrestricted multiplicity range, without computing each larger evaluation module, $\gamma_{13}$ or the transgression separately. That global argument supplies the step which intrinsic fixed-chain stabilization alone did not provide.
