# Canonical surface variation and section count

Date: 2026-10-14. Status: the determinant estimate and the Cayley–Bacharach calculation below are unconditional in the stated Picard-generator setting. The stronger stability, multiplication, and section estimates are proved under the explicitly displayed restriction-vanishing hypotheses. A recent maximal-variation theorem would supply those hypotheses, but a concern about its presented proof remains unresolved here, so its consequences are not promoted unconditionally.

## Setup and result

Let $X$ be a smooth strict Calabi–Yau threefold, let $H$ be very ample, and assume $\rho(X)=1$. Put

\[
d=H^3,\quad c=c_2(X)H,\quad h=h^{2,1}(X),\quad
r=h^0(X,H)=\frac{2d+c}{12},\quad
s=h^0(X,\Omega_X^1(H)).
\]

Choose a very general smooth $S\in|H|$, write $K=K_S=H|_S$, and choose a general smooth $C\in|K|$. The accepted [section-count calculation](negative-weight-section-count.md) gives

\[
q(S)=0,\qquad K^2=d,\qquad c_2(S)=d+c,\qquad
h^0(S,\Omega_S^1(K))=s.
\tag{1}
\]

Without a maximal-variation hypothesis, the additional condition $\operatorname{Pic}(X)=\mathbf ZH$ gives the determinant bound

\[
s\le\left\lfloor\frac{38d+c+36}{24}\right\rfloor.
\]

The Cayley–Bacharach calculation in the final section reproduces the existing Riemann–Roch lower bound; it gives no new positive lower bound for $c/d$. These two statements are independent of the conditional results that follow.

The following two additional conditions are kept explicit:

\[
\begin{split}
(V_X)&:\quad H^0(S,T_X|_S)=0,\\
(V_S)&:\quad H^0(C,T_S|_C)=0.
\end{split}
\tag{2}
\]

Under $(V_X)$, multiplication by the section defining $S$ induces injections

\[
H^1(X,T_X(-(m+1)H))\hookrightarrow H^1(X,T_X(-mH))
\qquad(m\ge0).
\tag{3}
\]

Writing $v_m=h^1(X,T_X(-mH))$ and $b_1=h^1(X,\Omega_X^1(H))$, one obtains

\[
v_{m+1}\le v_m\le v_0=h,
\qquad
\boxed{s-b_1\ge\frac d2-\frac{3c}{4}-1.}
\tag{4}
\]

If additionally $\operatorname{Pic}(X)=\mathbf ZH$, condition $(V_X)$ makes $\Omega_X^1|_S$ slope stable with respect to $K$ and gives

\[
\boxed{s\le\left\lfloor d+\frac32r\right\rfloor
=\left\lfloor\frac{10d+c}{8}\right\rfloor.}
\tag{5}
\]

Under $(V_S)$, for $a_k=h^0(X,\Omega_X^1(kH))$ one has the improved recurrence

\[
\boxed{a_k\le ks+(k-1)r+\frac{k(k^2-1)}2d-1\qquad(k\ge2).}
\tag{6}
\]

In particular,

\[
a_4\le4s+3r+30d-1,
\qquad
\sum_{k=1}^4a_k\le10s+6r+45d-3.
\tag{7}
\]

Neither (4) nor (5) is an absolute bound. No universal vanishing of $s$ or of the low-twist obstruction groups is asserted.

## Source scope

[Bricalli–Pirola, Theorem 2.1](https://arxiv.org/html/2606.27893v1#S2.Thmtheorem2.1), states maximal variation for every very ample linear system on a smooth projective $n$-fold with $h^{n,0}>0$ and $h^{n-1,0}=0$. These numerical hypotheses hold both for $X$ and for $S$. [Beauville, *Maximal variation of linear systems*, Proposition 1(ii)](https://math.univ-cotedazur.fr/~beauvill/pubs/MaxVar.pdf#page=2), identifies maximal variation with the needed restriction vanishing when the ambient irregularity and the section's vector fields vanish. Here $H^0(S,T_S)=0$ and $H^0(C,T_C)=0$, because $K$ is ample and $g(C)=d+1>1$. Thus the stated maximal-variation theorem would supply both conditions (2). Beauville's published introduction also records the theorem.

There is, however, a specific unresolved concern about the proof as displayed in the cited preprint. Its equation (3) asserts a nonzero Picard–Lefschetz coefficient after the ramified base change used in the argument. For surface fibers, local Picard–Lefschetz monodromy is a reflection of order two, and even ramification can make it the identity. The subsequent calculation also treats monodromy images of holomorphic one-forms as still holomorphic, which needs justification. These are concerns about presented proof steps, not counterexamples to the statement. A possible invariant-tensor-support repair was considered but is not established in this note. Conditions (2) therefore remain explicit.

Even the claimed theorem concerns general smooth sections. It does not give these vanishings for every section, especially singular ones. In particular, (3) does not assert that the bilinear multiplication map has no decomposable kernel for all sections of $H$, so a stronger universal Hopf-lemma dimension estimate is not used.

## Stable restriction and negative weight

First assume $(V_X)$. Multiplying a section of $T_X|_S(-mK)$ by a nonzero section of $mK$ shows that

\[
H^0(S,T_X|_S(-mK))=0\qquad(m\ge0).
\]

The restriction sequence for $T_X(-mH)$ proves (3). Serre duality on $X$ also gives surjections

\[
H^2(X,\Omega_X^1(mH))\twoheadrightarrow
H^2(X,\Omega_X^1((m+1)H))\qquad(m\ge0).
\tag{8}
\]

Riemann–Roch at twist one is

\[
s-b_1+v_1=\frac d2-\frac{3c}{4}+h-1.
\]

Since $v_1\le h$, this proves (4).

For stability, impose $\operatorname{Pic}(X)=\mathbf ZH$. The accepted [canonical-surface theorem](canonical-surface-negative-tangent-bound.md) gives $\operatorname{Pic}(S)=\mathbf ZK$. Put $E=\Omega_X^1|_S$. Conormal restriction gives $H^0(S,E)=0$, and $(V_X)$ says $H^0(S,E^*)=0$. Also $\det E=\mathcal O_S$, so $\bigwedge^2E\simeq E^*$.

If a saturated subsheaf $A\subset E$ of rank $j=1$ or $2$ had nonnegative slope, its determinant would be $\mathcal O_S(aK)$ with $a\ge0$. Exterior powers would give a nonzero section of $\bigwedge^jE(-aK)$. Multiplication by a nonzero section of $aK$ would then give a nonzero section of $E$ or $E^*$, a contradiction. Hence $E$ is slope stable. Its discriminant is $6c$; the ordinary Bogomolov–Gieseker inequality alone gives only $c\ge0$.

## Rank-three section estimate

Continue under $(V_X)$ and $\operatorname{Pic}(X)=\mathbf ZH$. Set $F=E(K)$. By (1) and the twisted conormal sequence,

\[
h^0(S,F)=s+1,\qquad \det F=\mathcal O_S(3K).
\]

Every rank-one subsheaf of $F$ has determinant $aK$ with $a\le0$, by stability. Thus it has at most one section.

Suppose first that no three independent sections of $F$ are generically dependent. The kernel of

\[
\bigwedge^3H^0(S,F)\longrightarrow H^0(S,3K)
\]

contains no nonzero decomposable element. The projective dimension theorem applied to the Plücker Grassmannian $\operatorname{Gr}(3,s+1)$ gives

\[
3s-5\le h^0(S,3K)=3d+r.
\tag{9}
\]

When $s+1<3$ the desired estimate is already trivial.

In the remaining case, three independent sections generate rank two at the generic point. Let $A\subset F$ be their saturated rank-two image and put $t=h^0(S,A)\ge3$. Write $\det A=bK$. Stability gives $b\le1$. Any two independent sections of $A$ are generically independent, because a rank-one subsheaf of $F$ has at most one section. Applying the same Grassmannian argument in rank two yields

\[
2t-3\le h^0(S,bK).
\]

Since $t\ge3$, this forces $b=1$, and therefore

\[
t\le\frac{r+2}{2}.
\]

The rank-one torsion-free quotient $F/A$ is an ideal sheaf twisted by $2K$, so

\[
s+1\le t+h^0(S,2K)
\le\frac{r+2}{2}+r+d.
\]

This proves (5) in the second case. It also dominates the first-case bound (9), since $r\ge5$ for a very ample strict Calabi–Yau threefold.

## Improved curve restriction

Here only $(V_S)$ and the original rank-one setup are needed; stability and the integral Picard assertion are not used. Put $M=K|_C$. Adjunction gives

\[
K_C=2M,\qquad \deg M=d,\qquad g(C)=d+1.
\]

For every $k\ge2$, curve duality and $(V_S)$ give

\[
H^1(C,\Omega_S^1(kK)|_C)^*
\simeq H^0(C,T_S|_C((2-k)M))=0.
\]

The negative twists vanish by multiplication into $H^0(C,T_S|_C)=0$. Riemann–Roch on $C$ consequently gives the exact value

\[
h^0(C,\Omega_S^1(kK)|_C)=(2k-1)d\qquad(k\ge2).
\]

Writing $u_k=h^0(S,\Omega_S^1(kK))$ and starting from $u_1=s$, restriction yields

\[
u_k\le s+(k^2-1)d\qquad(k\ge2).
\tag{10}
\]

Now let $F_k=\Omega_X^1(kH)|_S$. Its conormal sequence and the surface plurigenus formula give

\[
\begin{split}
h^0(S,F_2)&\le s+r+3d-1,\\
h^0(S,F_k)&\le s+r+\frac32k(k-1)d\qquad(k\ge3).
\end{split}
\]

Summing the restriction inequalities $a_k\le a_{k-1}+h^0(S,F_k)$ proves (6) and (7).

For primitive $H$ and $d>625$, combining (7) with the accepted [negative-direction integration criterion](negative-direction-dimension-criterion.md) gives the conditional necessary inequality

\[
\boxed{4h+b_1\le10s-4d+8c+1.}
\tag{11}
\]

Indeed, $v_3=v_4=0$ in this degree range, and the same Riemann–Roch cancellation as in [the earlier section count](negative-weight-section-count.md) gives

\[
v_1+v_2-(b_2+b_3+b_4)
\ge4h+b_1-10s-96r+20d-1.
\]

The left side is nonpositive because an extension of either permitted normal multiplicity is excluded. This proves (11). Condition $(V_S)$ remains necessary for using the improved section count here.

There is a lower-degree consequence using the separate weight-two argument. For primitive $H$ with $d>128$, [the weighted obstruction calculation](weighted-obstruction-duality-model.md) proves unconditionally that $v_2\le b_4$. Its Riemann–Roch consequence is $h+v_2\le a_4-32d+3c+1$. Combining this with (7), still under $(V_S)$, gives

\[
\boxed{h+v_2\le4s-\frac32d+\frac{13}{4}c
\qquad(d>128).}
\tag{11a}
\]

The conditional input in this last inequality is precisely the improved section estimate, rather than the weight-two integration statement.

## Unconditional determinant and Cayley–Bacharach limit

This section assumes $\operatorname{Pic}(X)=\mathbf ZH$ but neither condition in (2). Let $G=\Omega_S^1(K)$. A nonzero section has no divisorial zero: a divisor $bK$, $b\ge1$, would give a section of $\Omega_S^1((1-b)K)$, contrary to $q(S)=0$ or negative Kodaira–Akizuki–Nakano vanishing. Thus every rank-one subsheaf of $G$ has at most one section. The rank-two determinant map has no decomposable kernel and gives the unconditional estimate

\[
\boxed{s\le\left\lfloor\frac{h^0(S,3K)+3}{2}\right\rfloor
=\left\lfloor\frac{38d+c+36}{24}\right\rfloor.}
\tag{12}
\]

If a nonzero section exists, its zero scheme $Z$ is zero dimensional and locally a complete intersection. It fits into

\[
0\longrightarrow\mathcal O_S\longrightarrow G
\longrightarrow\mathcal I_Z(3K)\longrightarrow0,
\qquad \ell(Z)=c+3d.
\tag{13}
\]

Twisting (13) by $-K$ gives $H^0(S,\mathcal I_Z(2K))=0$. The same extension gives the Cayley–Bacharach property with respect to $4K$ and adjunction $\omega_Z\simeq\mathcal O_Z(4K)$. Define

\[
H_Z(a)=\dim\operatorname{im}\bigl[H^0(S,aK)\longrightarrow H^0(Z,\mathcal O_Z(aK))\bigr].
\]

Finite-scheme duality gives a perfect residue pairing between $H^0(Z,aK)$ and $H^0(Z,(4-a)K)$. The images of global sections are orthogonal: their products lift to $H^0(S,4K)$ and hence have zero residue in the Koszul trace associated with (13). Consequently

\[
H_Z(a)+H_Z(4-a)\le c+3d.
\tag{14}
\]

At $a=2$, this says $2(d+r)\le3d+c$, equivalent to $4d+5c\ge0$. At $a=1$, since

\[
H_Z(1)=r-1,\qquad H_Z(3)=3d+r-s+1,
\]

it gives only

\[
s\ge2r-c=\frac{2d-5c}{6}.
\]

That is precisely the existing Riemann–Roch lower bound from $H^2(S,G)=0$. Thus these basic Cayley–Bacharach inequalities do not give a positive lower bound for $c/d$ or the needed upper bound for $s$.

The new stable-restriction and recurrence consequences therefore remain conditional on (2), while (12) and the explicit limitation of (14) require no maximal-variation input. No universal degree, Chern, or Hodge bound is obtained.
