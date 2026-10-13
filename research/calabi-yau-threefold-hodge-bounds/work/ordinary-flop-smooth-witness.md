# Smooth detection of an ordinary flop

Date: 2026-10-14. Status: new criterion and compact obstruction, pending independent review.

This note addresses the smooth detecting-prime hypothesis in [the Chern budget for null flops](chern-null-flop-budget.md). Ordinary local geometry alone does not supply a smooth negative prime. The exact additional condition is integral degree one on every exceptional curve. It suffices globally, but the resulting construction does not uniformly bound the witness's Chern pairing.

## Result

Let

\[
X\xrightarrow{q}W\xleftarrow{q^+}X^+
\]

be a projective ordinary flop between smooth projective threefolds. Assume that the exceptional loci are disjoint unions of curves

\[
C_1,\ldots,C_r,\qquad C_1^+,\ldots,C_r^+,
\]

each with normal bundle \(\mathcal O_{\mathbf P^1}(-1)^{\oplus2}\), and that \(q,q^+\) are isomorphisms away from the corresponding ordinary double points of \(W\). Then the following conditions are equivalent.

* There is a smooth prime divisor \(B\subset X\) with \(BC_i<0\) for every \(i\).
* There is a line bundle \(L^+\in\operatorname{Pic}(X^+)\) with \(L^+C_i^+=1\) for every \(i\).

When these conditions hold, \(B\) can be obtained as the strict transform of a general member of a very ample linear system on \(X^+\), and

\[
BC_i=-1\quad\text{for every }i.
\tag{1}
\]

For a contraction of one extremal ray, let \(\Lambda=\operatorname{NS}(X)/\mathrm{tors}\) and let \(\eta\) be the primitive generator of the ray in the dual lattice \(\Lambda^\vee\). Write the numerical intersection functional of each actual exceptional curve as

\[
[C_i]=d_i\eta,\qquad d_i\in\mathbf Z_{>0}.
\]

The equivalent conditions above hold precisely when

\[
\boxed{d_1=\cdots=d_r=1.}
\tag{2}
\]

Here primitivity refers to the integral Cartier-intersection functional, rather than merely to the local analytic contraction. An ordinary curve can have \(d_i>1\).

## Local obstruction

Let \(C\simeq\mathbf P^1\) have normal bundle \(\mathcal O(-1)^{\oplus2}\) in a smooth threefold. If a line bundle \(M\) has

\[
MC=-d<0,
\]

then every global section of \(M\) vanishes to order at least \(d\) along \(C\). Indeed, with \(I=\mathcal I_C\), its successive normal jets belong to

\[
H^0\!\left(C,M|_C\otimes I^k/I^{k+1}\right)
=H^0\!\left(\mathbf P^1,\mathcal O(k-d)\right)^{\oplus(k+1)}.
\tag{3}
\]

These groups vanish for \(0\leq k<d\). Induction through the exact sequences of ideal powers gives

\[
H^0(X,M)=H^0(X,I^d\otimes M).
\tag{4}
\]

If \(d\geq2\), every effective member is singular along the entire curve. In particular, a prime member is not normal: its singular locus contains the codimension-one subset \(C\), violating Serre's condition \(R_1\). Thus every normal negative prime, and in particular every smooth negative prime, necessarily has degree \(-1\). For degree \(-1\), its first normal jet is a pair of constants; if nonzero, this pair makes the divisor smooth at every point of \(C\).

This proves necessity in the result, since degrees reverse under an ordinary flop. It also proves the arithmetic obstruction directly: a smooth negative divisor would satisfy

\[
-1=BC_i=d_i(B\eta)
\]

for every \(i\), forcing all \(d_i=1\).

More geometrically, if a smooth divisor on \(X^+\) meets \(C_i^+\) transversely in \(d\) distinct points, its strict transform on \(X\) has multiplicity exactly \(d\) along \(C_i\). In the common blowup, its normalization has \(d\) exceptional curves mapping isomorphically onto \(C_i\). Thus \(d\geq2\) produces several branches along that curve. Taking a high tensor power of a positive line bundle on the flopped model increases this multiplicity; it does not improve smoothness of the transform.

## Global construction

Suppose \(L^+C_i^+=1\) for all \(i\). Put \(\mathcal F=q^+_*L^+\). The evaluation

\[
(q^+)^*\mathcal F\longrightarrow L^+
\tag{5}
\]

is surjective. This is automatic off the exceptional locus. At a node, the pullback of its maximal ideal is the ideal \(I\) of the reduced exceptional curve, and

\[
L^+|_{C_i^+}\otimes I^k/I^{k+1}
\simeq\mathcal O_{\mathbf P^1}(k+1)^{\oplus(k+1)}.
\]

All first cohomology groups vanish. The maps of sections on successive infinitesimal neighborhoods are consequently surjective. The [theorem on formal functions](https://stacks.math.columbia.edu/tag/02O7), followed by faithful completion and Nakayama's lemma, shows that local sections of \(\mathcal F\) surject onto \(H^0(C_i^+,\mathcal O(1))\). They generate \(L^+\) along the exceptional curve, proving (5).

In fact \(L^+\) is relatively very ample. The morphism

\[
j:X^+\longrightarrow\mathbf P_W(\mathcal F)
\]

induced by (5) is a closed immersion on every fiber: it is the complete degree-one embedding on an exceptional \(\mathbf P^1\), and a point elsewhere. Since \(j\) is proper and has finite fibers, it is finite. The cokernel of \(\mathcal O_{\mathbf P_W(\mathcal F)}\to j_*\mathcal O_{X^+}\) restricts to zero on each fiber over \(W\); Nakayama's lemma gives surjectivity, so \(j\) is a closed immersion.

Choose a very ample line bundle \(A\) on \(W\). For some \(m_0\), the coherent sheaf \(\mathcal F\otimes A^{m_0}\) is globally generated. This embeds \(X^+\) into \(W\times\mathbf P^M\), with relative hyperplane bundle \(L^+\otimes(q^+)^*A^{m_0}\). Composing with the Segre embedding makes

\[
A_m^+=L^+\otimes(q^+)^*A^m
\tag{6}
\]

very ample for all sufficiently large \(m\), while retaining \(A_m^+C_i^+=1\).

A general divisor \(B_m^+\in|A_m^+|\) is smooth and irreducible and meets every \(C_i^+\) transversely in exactly one point. Its strict transform \(B_m\) is the blowup of \(B_m^+\) at these \(r\) points. It is therefore a smooth prime and satisfies (1).

For a single extremal ray, if every \(d_i=1\), primitivity of the functional \(\eta^+\in\Lambda^\vee\) supplies an integral divisor class with degree one on it. Represent this class by a line bundle and apply the construction. This proves sufficiency in (2).

## Chern cost

Now assume \(K_X\sim0\). The smooth witness just constructed has exact Chern pairing

\[
\boxed{
c_2(X)B_m
=c_2(X^+)L^+
+m\,c_2(X^+)(q^+)^*A
+2r.}
\tag{7}
\]

One can see this directly from the surface blowup. Adjunction gives \(e(B)=c_2(X)B+B^3\); blowing up \(r\) points raises the surface Euler number by \(r\) and lowers its canonical square by \(r\). Thus \(c_2(X)B_m=c_2(X^+)B_m^++2r\), yielding (7). This agrees with [Wilson's Chern transformation formula](https://arxiv.org/pdf/alg-geom/9707008#page=4).

Suppose also that \(N\not\equiv0\) is nef, \(NC_i=0\), and \(c_2(X)N=0\). Its transform \(N^+\) is nef. Since \(B_m^+\) is ample,

\[
N^+(B_m^+)^2>0,
\]

so \(N^+|_{B_m^+}\not\equiv0\). The restriction of \(N\) to \(B_m\) is its pullback through the surface blowup, and is likewise nontrivial. Hence these witnesses meet the restriction hypothesis of the existing Chern-budget theorem automatically.

The construction supplies no uniform bound on \(m_0\), on the initial line bundle \(L^+\), or on the right-hand side of (7). Adding pullbacks preserves degree one, but changes the Chern cost. Multiplying a line bundle to invoke an effective very-ampleness theorem usually destroys degree one and invokes the local obstruction instead. A bound on regularity of the rank-one coherent sheaf \(q^+_*L^+\), together with bounds on the displayed Chern pairings, would be a sufficient additional quantitative input.

## Compact Calabi–Yau obstruction

Consider a general complete intersection

\[
X=V\bigl(q_{2,3},\ell_{1,1}\bigr)
\subset\mathbf P^2_x\times\mathbf P^3_y.
\tag{8}
\]

This is the projective Calabi–Yau threefold \(X_{7883}\) in [Brodie–Constantin–Lukas–Ruehle, Example 5.8, pp. 17–18](https://arxiv.org/pdf/2112.12106#page=17). Their projective small contraction has \(72\) exceptional curves of primitive class \(\eta\) and one of class \(2\eta\), and its flop sends

\[
H_1\longmapsto-H_1+5H_2,
\qquad H_2\longmapsto H_2.
\tag{9}
\]

Here \(H_1,H_2\) are the ambient hyperplane restrictions. The obstruction can be checked directly on this compact example, as follows.

The two defining divisors are very ample, so integral Lefschetz gives

\[
\operatorname{Pic}(X)=\mathbf ZH_1\oplus\mathbf ZH_2.
\tag{10}
\]

Their sum is \(3H_1+4H_2=-K_{\mathbf P^2\times\mathbf P^3}\), giving \(K_X\sim0\). The projection to \(\mathbf P^3\) is generically of degree two. Its Stein factorization gives the projective small contraction to the singular double cover. Its contracted curves all have \(H_2\)-degree zero; (10) makes their relative numerical span one-dimensional, so this is an actual extremal ray.

Write

\[
\ell_{1,1}=b_0(y)x_0+b_1(y)x_1+b_2(y)x_2.
\]

The independent linear forms \(b_0,b_1,b_2\) vanish at one point \(p\in\mathbf P^3\). Over \(p\), the remaining equation defines a smooth plane conic \(C\). Hence

\[
H_1C=2,\qquad H_2C=0,
\tag{11}
\]

and every Cartier divisor has even degree on \(C\).

Nevertheless, \(C\) is an ordinary \((-1,-1)\)-curve. Near \(p\), the \(b_i\) form local coordinates. The nondegenerate quadratic form defining the plane conic can be trivialized holomorphically; the resulting change in the coefficient coordinates is invertible at \(p\). Parametrize the constant conic as

\[
[x_0:x_1:x_2]=[s^2:st:t^2].
\]

The local threefold is then

\[
\{b_0s^2+b_1st+b_2t^2=0\}
\subset\mathbf P^1_{[s:t]}\times\mathbf C^3_b.
\tag{12}
\]

It is the total space of the kernel of

\[
\mathcal O_{\mathbf P^1}^{\oplus3}
\xrightarrow{(s^2,st,t^2)}\mathcal O_{\mathbf P^1}(2).
\]

The two linear syzygies give that kernel as \(\mathcal O(-1)^{\oplus2}\). Its Stein-factor contraction has equation \(z^2=b_1^2-4b_0b_2\), an ordinary double point. At each exceptional line over a point with \((b_0,b_1,b_2)\neq0\), trivialize the line cut out by \(\ell\). The three coefficients of its restricted binary quadratic form a general section of a generated rank-three bundle on this open base, so their common zeros are transverse. The same local model (12) applies. Thus the entire small contraction is ordinary, with disjoint exceptional curves.

If a normal prime \(B\) detected this extremal ray negatively, then \(BC\) would be a negative even integer. Equations (3)–(4) and (11) put its local defining section in \(I_C^2\), forcing \(B\) to be singular along \(C\). This violates \(R_1\), so

\[
\boxed{\text{This compact projective Calabi–Yau ordinary small ray has no normal negative prime.}}
\tag{13}
\]

There are effective negative primes; their singularity is forced. For example, transform a general hyperplane divisor of class \(H_1\) from the flopped model. Its class on \(X\) is \(-H_1+5H_2\). It is smooth along the \(72\) degree-one exceptional curves and has two branches along the conic, because the original hyperplane meets that conic in two distinct points.

For completeness, the ambient Chern calculation gives

\[
c_2(X)=H_1^2+7H_1H_2+3H_2^2,
\qquad
(H_1^2H_2,H_1H_2^2,H_2^3)=(3,5,2).
\]

Consequently

\[
(c_2H_1,c_2H_2)=(36,44),
\qquad c_2(-H_1+5H_2)=184.
\]

The Chern difference \(184-36=148=2(72+2)\) records the doubled contribution of the conic. It does not remove its forced singularity.

## Scope

The criterion identifies exactly which ordinary extremal contractions admit smooth negative witnesses. The compact example shows that actual projectivity, smoothness of the Calabi–Yau model, and ordinary local flops do not even ensure a normal negative prime. In particular, they do not ensure a Du Val negative witness, since Du Val surfaces are normal.

The example is not in the Chern-null residual setting: its supporting class \(H_2\) is big, with \(H_2^3=2\) and \(c_2H_2=44\). Thus it does not disprove normal or Du Val detectability under all of the additional hypotheses on \(N\). Those hypotheses would still need to exclude divisible exceptional curve functionals, or a counting argument would need to accommodate nonnormal witnesses. Even in the primitive case, uniformly bounded total Chern cost remains a separate problem.
