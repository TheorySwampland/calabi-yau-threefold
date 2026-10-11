# Surface section with small Chern difference

## Result and scope

There are smooth simply connected surfaces of unbounded degree whose canonical embedding is projectively normal and whose invariants satisfy

\[
K_S^2=6p_g(S),\qquad q(S)=0,\qquad c_2(S)-K_S^2=12.
\]

These are exactly the intrinsic numerical identities forced on a smooth hyperplane section of a strict Calabi–Yau threefold with a very ample divisor \(H\) satisfying \(c_2(X)\cdot H=12\). An explicit family below also matches the candidate degrees \(210+42r\) along an infinite subsequence.

These surfaces are nonextendable to smooth Calabi–Yau threefolds. Their construction eliminates a degree obstruction based only on these surface invariants, simple connectedness, canonical very ampleness, or canonical projective normality. The obstruction to extending them uses additional tangent-cohomology information.

Related failures of numerical sufficiency for singular threefolds appear in [quadratic-smoothing-obstruction.md](quadratic-smoothing-obstruction.md) and [gorenstein-hilbert-obstruction.md](gorenstein-hilbert-obstruction.md): their unbounded $\Gamma$ is a Hilbert coefficient, whereas the $c_2(S)$ here is the ordinary Chern number of a smooth surface. Those threefolds are not smoothable and do not provide smooth Calabi–Yau extensions of the present surfaces.

The complementary [extension calculation](small-chern-extension.md) proves the stronger statement for every smooth simple bidouble cover of \(\mathbb P^1\times\mathbb P^1\) whose halfbranch coordinates are all at least two: if \(\kappa=c_2(S)-K_S^2<80\), then \(H^0(T_S(-mK_S))=H^1(T_S(-mK_S))=0\) for every \(m\ge1\), and the canonical embedding has only cone extensions. The threshold \(80\) is attained by a smooth Calabi–Yau bidouble cover of \(\mathbb P^3\) branched along two quartics. Thus the entire stated bidouble-cover class is excluded at pairing twelve.

Existence of very amply polarized Calabi–Yau threefolds with pairing twelve is established separately in [heisenberg-chern.md](heisenberg-chern.md): one fixed threefold with Hodge pair \((4,0)\) and fundamental group \((\mathbb Z/3)^2\) has primitive very ample divisors of that pairing and unbounded cube. That example has different hyperplane sections.

The construction and section calculations below are direct. The external input needed for simple connectedness is Catanese's Proposition 2.7, with its hypotheses checked explicitly.

## Construction

Work over \(\mathbb C\). Write \(Q=\mathbb P^1\times\mathbb P^1\), and identify a pair \((u,v)\) with the line bundle \(\mathcal O_Q(u,v)\). For an integer \(b\geq5\), put

\[
L_1=(13,b),\qquad
L_2=(5,23b+29),\qquad
M=K_Q+L_1+L_2=(16,24b+27).
\]

Choose smooth branch curves

\[
B_1=(f=0)\in|2L_1|=|\mathcal O_Q(26,2b)|,
\qquad
B_2=(g=0)\in|2L_2|=|\mathcal O_Q(10,46b+58)|
\]

which meet transversely. Both linear systems are very ample, so such choices exist by Bertini. Let

\[
\pi:S_b\longrightarrow Q
\]

be the simple bidouble cover given in the total space of \(L_1\oplus L_2\) by

\[
z^2=f,\qquad w^2=g.
\]

The cover is finite and flat of degree four, and

\[
\pi_*\mathcal O_{S_b}
=\mathcal O_Q\oplus\mathcal O_Q(-L_1)
\oplus\mathcal O_Q(-L_2)
\oplus\mathcal O_Q(-L_1-L_2).
\tag{1}
\]

The local models are étale away from the branch locus, a single equation \(z^2=x\) along one branch curve, and \(z^2=x,\ w^2=y\) at a transverse branch intersection. Consequently \(S_b\) is smooth. Equation (1) gives \(h^0(\mathcal O_{S_b})=1\), so it is connected. It is projective because it is finite over \(Q\).

Adjunction, or the ramification formula for the two double covers, gives

\[
K_{S_b}=\pi^*M.
\tag{2}
\]

In particular the canonical divisor is ample.

## Invariant

The intersection rule on \(Q\) is \((u,v)^2=2uv\). Hence

\[
K_{S_b}^2=4M^2
=8\cdot16(24b+27)
=3072b+3456.
\tag{3}
\]

Künneth's formula gives \(H^1(Q,\mathcal O_Q(-u,-v))=0\) when \(u,v>0\). Applying this to the three nontrivial summands of (1) gives

\[
q(S_b)=0.
\tag{4}
\]

Projection formula applied to (1) and (2) yields the canonical section decomposition

\[
\begin{aligned}
H^0(S_b,K_{S_b})
={}&H^0(Q,M)\oplus zH^0(Q,M-L_1)\\
&\oplus wH^0(Q,M-L_2)
\oplus zwH^0(Q,M-L_1-L_2).
\end{aligned}
\tag{5}
\]

Here the notation \(z,w\) records the two cover coordinates; the individual summands are the corresponding direct summands after projection formula. Their coefficient bundles are

\[
M=(16,24b+27),\quad
M-L_1=(3,23b+27),\quad
M-L_2=(11,b-2),\quad
M-L_1-L_2=(-2,-2).
\]

The last summand has no sections. Using \(h^0(Q,\mathcal O_Q(u,v))=(u+1)(v+1)\) for nonnegative \(u,v\), we obtain

\[
\begin{aligned}
p_g(S_b)
&=17(24b+28)+4(23b+28)+12(b-1)\\
&=512b+576.
\end{aligned}
\tag{6}
\]

Equations (3) and (6) give \(K_{S_b}^2=6p_g(S_b)\). Since \(\chi(\mathcal O_{S_b})=p_g(S_b)+1\), Noether's formula then gives

\[
c_2(S_b)=12\chi(\mathcal O_{S_b})-K_{S_b}^2
=K_{S_b}^2+12.
\tag{7}
\]

For completeness,

\[
h^{1,1}(S_b)=c_2(S_b)-2-2p_g(S_b)
=\frac23K_{S_b}^2+10.
\tag{8}
\]

## Simple connectedness

Catanese's Proposition 2.7 applies to a smooth connected bidouble cover of a simply connected base with flexible nonempty branch divisors. When one of the three branch divisors is empty, its conclusion is that the covering surface is simply connected. Here the branch data are \(B_1,B_2,B_3=\varnothing\). Each nonempty branch divisor is flexible: its very ample linear system contains another smooth member meeting it transversely and nontrivially. The base \(Q\) is simply connected. Thus

\[
\pi_1(S_b)=1.
\tag{9}
\]

The precise source is F. Catanese, *On the moduli spaces of surfaces of general type*, Journal of Differential Geometry **19** (1984), 483–515, [Definition 1.4 on p. 488 and Proposition 2.7 on pp. 493–494](https://www.mathe8.uni-bayreuth.de/de/team/prof-fabrizio-catanese-old/pdf/017.pdf). The proof explicitly treats the case of two nonempty branch divisors; no divisibility exception remains in that case.

## Canonical embedding

The first block in (5) defines the composite of \(\pi\) with the embedding of \(Q\) by \(|M|\), and has no base point. Therefore equality of canonical images forces equality of their images in \(Q\).

Fix a point of \(Q\), and choose a local trivialization of the cover near it. Since \(M-L_1\) and \(M-L_2\) are globally generated, choose sections \(a\) and \(b'\) of these bundles which do not vanish at that point. Choose also a section \(s\in H^0(Q,M)\) which does not vanish there. On the canonical affine chart defined by \(s\), the canonical map records all the base-coordinate ratios from \(|M|\), together with

\[
\frac{za}{s},\qquad \frac{wb'}{s}.
\]

The two coefficient ratios are units locally. Thus these functions recover \(z,w\) once the base coordinates are known. They separate all points in a fibre. They also detect the \(z\)- and \(w\)-tangent directions where either coordinate vanishes, including points above \(B_1\cap B_2\). Equivalently, the induced map on local coordinate rings contains the base coordinates and the two cover coordinates, so is surjective. The canonical map is therefore a closed immersion.

This proves that \(K_{S_b}\) is very ample, rather than only ample or basepoint free.

## Projective normality

Let \(R_m=H^0(S_b,mK_{S_b})\). For every \(m\geq0\), projection formula gives

\[
\begin{aligned}
R_m={}&H^0(Q,mM)
\oplus zH^0(Q,mM-L_1)\\
&\oplus wH^0(Q,mM-L_2)
\oplus zwH^0(Q,mM-L_1-L_2).
\end{aligned}
\tag{10}
\]

Multiplication of sections of line bundles of nonnegative bidegree on \(Q\) is surjective. All four summands in (10), for \(m\geq2\), are consequently generated by products of degree-one sections from (5):

| Summand in \(R_m\) | Degree-one factors |
| --- | --- |
| \(H^0(mM)\) | \(m\) factors from \(H^0(M)\) |
| \(zH^0(mM-L_1)\) | one from \(zH^0(M-L_1)\), and \(m-1\) from \(H^0(M)\) |
| \(wH^0(mM-L_2)\) | one from \(wH^0(M-L_2)\), and \(m-1\) from \(H^0(M)\) |
| \(zwH^0(mM-L_1-L_2)\) | one from each of the \(z\)- and \(w\)-blocks, and \(m-2\) from \(H^0(M)\) |

In the fourth row the two initial coefficient bundles have sum

\[
2M-L_1-L_2=(14,24b+25),
\]

so the argument includes \(m=2\). Thus \(\operatorname{Sym}^mR_1\to R_m\) is surjective for every \(m\geq0\). Since \(S_b\) is smooth and hence normal, the canonical embedding is projectively normal.

There is no additional obstruction from the arithmetic Cohen–Macaulay condition: \(H^1(S_b,mK_{S_b})=0\) for every integer \(m\). For \(m\geq2\) this is Kodaira vanishing, for \(m=0,1\) it follows from \(q=0\) and Serre duality, and negative \(m\) reduce to \(1-m\geq2\) by Serre duality. Consequently the projectively normal canonical coordinate ring is Cohen–Macaulay. Its canonical module is its degree-one shift, so it is also Gorenstein.

Writing \(N=p_g(S_b)\), Riemann–Roch gives \(\dim R_m=N+1+3Nm(m-1)\) for \(m\geq2\). The Hilbert series is therefore

\[
\sum_{m\geq0}(\dim R_m)t^m
=\frac{1+(N-3)t+(4N+4)t^2+(N-3)t^3+t^4}{(1-t)^3}.
\tag{11}
\]

Thus the construction also realizes the Gorenstein Hilbert numerator required of a projectively normal canonical hyperplane section at these numerical values.

## Candidate degree

Suppose a proposed threefold smoothing has

\[
d=H^3=210+42r,\qquad c_2(X)\cdot H=12.
\]

Riemann–Roch and Kodaira vanishing give

\[
N=h^0(X,H)-1=\frac d6=35+7r.
\]

A smooth hyperplane section would be canonically embedded in \(\mathbb P^{N-1}\), with \(p_g=N\), \(K^2=d\), and the identities in the first section.

Set

\[
b=5+7t,\qquad r=443+512t,\qquad t\in\mathbb Z_{\geq0}.
\]

Our surface family then has

\[
\begin{aligned}
p_g(S_b)&=3136+3584t=35+7r,\\
K_{S_b}^2&=18816+21504t=210+42r.
\end{aligned}
\]

It therefore matches the candidate section data at arbitrarily large candidate degrees, with simple connectedness and canonical projective normality as well. This is an intrinsic surface construction only: it provides neither an extension to a Calabi–Yau threefold nor a smoothing of the proposed degeneration.

## Remaining distinction

For an actual very amply polarized strict Calabi–Yau threefold with \(c_2(X)\cdot H=12\), the elementary section estimate is

\[
h^{1,1}(X)\leq h^{1,1}(S)=\frac23d+10.
\]

Kanazawa's Proposition 5.11 improves this by one using a nonzero vanishing cycle. Combined with Theorem 5.3 and evenness of the Euler characteristic, it gives

\[
h^{1,1}(X)\leq\frac23d+9,\qquad
e(X)\geq-70,\qquad
h^{2,1}(X)\leq\frac23d+44.
\]

These hypotheses impose no Picard-rank-one assumption. The source is [A. Kanazawa, *Chern bounds and tangent geometry of polarized Calabi–Yau threefolds*, arXiv:2609.17513v2, Theorem 5.3 and Proposition 5.11](https://arxiv.org/html/2609.17513v2). The derived upper bound \(e(X)<15c\) in [fixed-chern.md](fixed-chern.md) additionally gives \(e(X)\le178\) at \(c=12\). Thus the Euler characteristic lies in \([-70,178]\), independently of degree, while a uniform Picard-number bound remains unresolved.

The explicit surface family shows why passing to the hyperplane section and retaining only its listed intrinsic properties cannot supply the missing uniform bound. The extension theorem excludes this family, whereas the Heisenberg construction establishes existence and unbounded polarization degree for actual threefolds. Neither result settles Hodge boundedness at fixed pairing twelve.
