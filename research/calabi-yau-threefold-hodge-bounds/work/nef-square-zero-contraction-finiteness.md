# Contraction finiteness from a nef square-zero class

Date: 2026-10-13. Status: a new deduction, pending independent review. The decisive input beyond the individual conic identities is nonnegative intersection of a general ruling fibre with every distinct exceptional prime divisor.

Scope updated: 2026-10-27. The square-zero lemma and its normal-divisor proof are retained. The [complete numerical bridge](complete-type-iii-numerical-bridge.md#fixed-source-cube-growth) supplies the growth condition for every primitive type-III divisor. Together with the positive-sign and Chern-sector arguments, it restores unrestricted divisorial finiteness under strict Chern positivity, without a normality or smooth-centre assumption.

## Result

Let $X$ be a fixed smooth strict projective Calabi–Yau threefold. Assume

$$
c_2(X)D>0\qquad(0\ne D\in\operatorname{Nef}(X)_{\mathbf R}).
\tag{1}
$$

Then $X$ has only finitely many primitive type-III contractions, allowing arbitrary nonnormal exceptional divisors. Consequently all primitive divisorial contractions are finite, since type-II contractions are already finite on a fixed smooth Calabi–Yau threefold. The normal-divisor proof is given below, followed by the extension using the complete numerical bridge and the [Chern-sector theorem](chern-sector-contraction-finiteness.md).

The new geometric statement used in the proof is independent of (1).

**Lemma.** Fix an ample integral $H$ and a nonzero real nef class $\alpha$ with

$$
\alpha^2=0,\qquad\operatorname{rank}q_\alpha\le2,
\qquad q_v(A,B)=vAB.
\tag{2}
$$

There are at most three primitive type-III contractions with normal exceptional divisor $E$ satisfying

$$
E^3<0,\qquad HE^2>0.
\tag{3}
$$

Thus the square-zero limit forced by the normal-divisor argument in [integral-conic-factor.md](integral-conic-factor.md) cannot support an infinite normal exceptional sequence. This closes both accumulation alternatives for that sequence under (1); no smoothness, irreducibility, or singular-locus hypothesis on the projective intersection cubic is needed.

Under (1), $\rho(X)>40$, and absence of small extremal contractions, the high-rank wall-accumulation result therefore forces a proper algebraic fibration. No additional finiteness hypothesis for nonnormal divisors is needed. The argument does not cover a nonzero Chern-null nef class, small contractions, or the independent bounded-Picard problem with unbounded third Betti number.

## Two positive curve factors

Let $E$ satisfy (3), let $f_E$ be the whole general conic fibre, and put $K_E=-E^3>0$. Here $K_E$ denotes a positive number in this proof, not the canonical divisor of the exceptional surface. Define

$$
\gamma_E=-2E^2+\frac{K_E}{2}f_E.
$$

The conic restriction calculation gives

$$
q_E=\frac14(f_E\otimes\gamma_E+\gamma_E\otimes f_E),
\qquad f_E(E)=-2,\qquad\gamma_E(E)=K_E.
\tag{4}
$$

Both $f_E$ and $\gamma_E$ are nonzero members of $\overline{\operatorname{NE}}(X)$, and both pair positively with every ample class. The full derivation, including integrality of $\gamma_E$ in the dual divisor lattice, is in [integral-conic-factor.md](integral-conic-factor.md). The present lemma uses positivity, not integrality.

Equation (2) gives

$$
0=E\alpha^2=\frac12 f_E(\alpha)\gamma_E(\alpha).
\tag{5}
$$

Both factors on the right are nonnegative because $\alpha$ is nef. They cannot both vanish. To see this, the ample Hodge form $q_H$ has signature $(1,\rho(X)-1)$. The class $E$ is a positive vector in its component containing $H$, because $q_H(E,E)=HE^2>0$ and $q_H(H,E)=H^2E>0$. The class $\alpha$ is a nonzero null vector in the closure of that same component, because $q_H(\alpha,\alpha)=H\alpha^2=0$ and $q_H(H,\alpha)=H^2\alpha>0$. Lorentzian linear algebra gives

$$
q_H(E,\alpha)>0.
\tag{6}
$$

On the other hand, (4) gives

$$
q_H(E,\alpha)
=\frac14\bigl(f_E(H)\gamma_E(\alpha)
+\gamma_E(H)f_E(\alpha)\bigr).
$$

Therefore exactly one factor in (5) vanishes. Partition the contractions into the two cases

$$
\begin{array}{ll}
\text{A:}& f_E(\alpha)=0,\quad\gamma_E(\alpha)>0,\\
\text{B:}& \gamma_E(\alpha)=0,\quad f_E(\alpha)>0.
\end{array}
\tag{7}
$$

## At most two rays in case A

In case A, symmetry and (4) imply

$$
q_\alpha(E,-)=q_E(\alpha,-)
=\frac{\gamma_E(\alpha)}4 f_E.
$$

Every ruling class $f_E$ consequently belongs to the fixed vector space

$$
L=\operatorname{im}(q_\alpha:V\longrightarrow V^*),
\qquad\dim L\le2.
$$

Each such fibre spans an extremal ray of the closed Mori cone, and therefore an extremal ray of $\overline{\operatorname{NE}}(X)\cap L$. The latter cone is pointed and has dimension at most two, so it has at most two extremal rays. A primitive contraction ray determines its contraction. Case A contributes at most two contractions.

## At most one divisor in case B

The form $q_\alpha$ has precisely one positive eigenvalue and at most one negative eigenvalue. Indeed, it is the limit of the Lorentzian forms $q_{\alpha+\varepsilon H}$ as $\varepsilon\downarrow0$, so it has at most one positive eigenvalue, while $q_\alpha(H,H)=H^2\alpha>0$ and its rank is at most two. After quotienting by its radical, it therefore has signature $(1,1)$ or $(1,0)$.

For a case-B divisor, (4) gives

$$
q_\alpha(E,E)=\frac{K_E f_E(\alpha)}4>0,
\qquad
q_\alpha(H,E)=\frac{f_E(\alpha)\gamma_E(H)}4>0.
\tag{8}
$$

Thus every case-B divisor is a positive vector in the component containing $H$ for this quotient form. The reverse Cauchy inequality gives, for two such divisors $E_i,E_j$,

$$
q_\alpha(E_i,E_j)>0,\qquad
q_\alpha(E_i,E_j)^2
\ge q_\alpha(E_i,E_i)q_\alpha(E_j,E_j).
\tag{9}
$$

Suppose $E_i\ne E_j$. Write

$$
a=f_i(E_j),\quad b=f_j(E_i),\quad
u=\gamma_i(E_j),\quad v=\gamma_j(E_i),
\quad K_i=-E_i^3,\quad K_j=-E_j^3.
$$

The general ruling fibre of $E_i$ is not contained in the distinct prime divisor $E_j$, so $a\ge0$. Likewise $b\ge0$. This is where actual simultaneous effectivity of the divisors enters.

Since $\gamma_i(\alpha)=\gamma_j(\alpha)=0$, the common mixed pairing in (9) is

$$
q_\alpha(E_i,E_j)
=\frac{f_i(\alpha)u}{4}
=\frac{f_j(\alpha)v}{4}.
$$

It follows from (8)–(9) that

$$
u>0,\qquad v>0,\qquad uv\ge K_iK_j.
\tag{10}
$$

Compute $E_i^2E_j$ in two ways using (4):

$$
E_i^2E_j=\frac{-2u+K_i a}{4}
=\frac{bv}{2}.
$$

Interchanging $i,j$ gives the pair of identities

$$
K_i a=2u+2bv,\qquad K_j b=2v+2au.
\tag{11}
$$

Since $u,v>0$ and $a,b\ge0$, (11) first gives $a,b>0$. Multiplication then yields

$$
K_iK_jab=4(u+bv)(v+au)>4abuv.
$$

Dividing by $ab$ contradicts (10):

$$
K_iK_j>4uv\ge4K_iK_j.
$$

Hence two distinct case-B divisors cannot exist.

A single case-B divisor cannot contribute two different primitive contractions in case B either: (4) and (7) identify its ruling covector as the unique isotropic factor which is positive on $\alpha$ and whose value on $E$ is $-2$. Thus case B contributes at most one contraction. Together with case A, this proves the lemma.

## Completion under strict Chern positivity

Assume (1) and suppose that infinitely many primitive type-III contractions with normal exceptional divisor exist.

Each fixed exceptional divisor supports at most two primitive contraction rays, and the normal divisors with $HE^2\le0$ are finite by [fixed-model-conic-sign-finiteness.md](fixed-model-conic-sign-finiteness.md). Thus there is an infinite sequence of distinct normal exceptional divisors with $HE_i^2>0$. No finite discard of arbitrary nonnormal divisors is used in this normal theorem.

Strict Chern positivity, the uniform nef correction $E_i+4H$, and Riemann–Roch make $E_i^3<0$ eventually. After normalizing by $H^2E_i$ and extracting a subsequence, [integral-conic-factor.md](integral-conic-factor.md) produces a fixed nonzero real nef limit $\alpha$ with

$$
\alpha^2=0,\qquad\operatorname{rank}q_\alpha\le2.
$$

Apply the lemma to this one fixed $\alpha$. Every divisor in the infinite tail satisfies its hypotheses, while the lemma allows at most three contractions. This contradiction proves normal type-III finiteness.

For arbitrary exceptional divisors, the [complete numerical bridge](complete-type-iii-numerical-bridge.md#fixed-source-cube-growth) gives $(-E^3)_+\le(\frac{13}{2}C_0+18)H^2E$. The [positive-sign argument](type-iii-positive-sign-finiteness.md) and [Chern-sector theorem](chern-sector-contraction-finiteness.md) consequently apply to all primitive type-III contractions. Compactness of the nef slice and (1) give $\varepsilon>0$ with $c_2(X)D\ge\varepsilon H^2D$ for every nef $D$. The independent correction $E+2H$ is nef outside a finite set, so, with $m=H^2E$,

$$
c_2(X)E\ge\varepsilon m-B,
\qquad B=2\max\{c_2(X)H-\varepsilon H^3,0\}.
\tag{12}
$$

If $m\ge2B/\varepsilon$, the divisor lies in the finite sector $c_2(X)E\ge(\varepsilon/2)m$. The remaining degrees are bounded and therefore contribute finitely many exceptional divisors by the same nef-correction compactness argument. This proves type-III finiteness without normality. Adding type-II finiteness proves the stated divisorial conclusion.

Under the additional high-rank and no-small-contraction assumptions, the wall-accumulation theorem in [high-rank-cubic-boundary.md](high-rank-cubic-boundary.md) makes the absence of a proper fibration impossible.

## Scope

The proof uses actual prime divisors and their covering fibres. A collection of isolated integral vectors satisfying the conic factorization, Riemann–Roch, the ample signature, and the nef-limit equations would not suffice: it could fail $f_i(E_j)\ge0$ for distinct indices. The contradiction in (11) specifically detects that failure.

All finiteness assertions concern a fixed threefold. The argument gives no uniform numerical bound for the total number of contractions across different threefolds, and it does not settle the unrestricted Hodge-number boundedness problem. The theorem and its new integral-factor input require independent review before being treated as established external results.

## Literature position

A focused source check on 2026-10-13 found the relevant earlier partial statements, without establishing a comprehensive novelty claim. [Oguiso–Peternell, Proposition 4.6, p. 165](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1805786902546571265-1805786902546571265-5fe215890b0ca28d8e9b8695af478bbd.pdf#page=13) proves finiteness for smooth relatively minimal type-III exceptional surfaces under positive second Chern class. [Uehara, Conjecture 2.6 and Theorem 2.7, pp. 11–12](https://arxiv.org/pdf/math/0312498#page=12) states the fibre-space and nonnormal type-III cases. The latter proof uses the conic classification and is not applied to arbitrary vertical nonnormality. The unrestricted extension here instead uses the separate conductor calculations through their numerical bridge. These are research-unit deductions with recorded arguments, not an already located literature theorem or a claim of priority.
