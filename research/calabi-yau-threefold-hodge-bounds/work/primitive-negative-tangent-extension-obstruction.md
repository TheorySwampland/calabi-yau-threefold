# Primitive negative tangent cohomology and canonical Fano extension

Status: the obstruction criterion below has a complete argument, pending review. The Tonoli degree-16 calculation at the end constructs a finite-field model but does not establish the decisive cohomology vanishing. No simply connected Picard-rank-one counterexample to canonical Gorenstein Fano extension is claimed.

## Scope

Let \(X\) be a smooth connected projective threefold over \(\mathbb C\), with \(K_X\simeq\mathcal O_X\) and \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\). Let \(H\) be a very ample line bundle.

An extension here means a normal projective fourfold \(Y\) with canonical singularities, Cartier \(K_Y\), and ample \(-K_Y\), together with an identification of \(X\) with an effective Cartier divisor in \(|-K_Y|\). Its normal line bundle is \((-K_Y)|_X\). This permits singularities away from \(X\); projective normality of \((X,H)\) and very ampleness of \(-K_Y\) are not assumed.

## Criterion

**Proposition.** If

\[
H^1(X,T_X\otimes H^{-1})=0,
\]

then no such extension has normal line bundle \(H^m\), for any integer \(m\geq1\).

If \(\operatorname{Pic}(X)=\mathbb Z[H]\), this excludes every ample normal line bundle. In particular this last conclusion applies to a simply connected strict Calabi–Yau threefold of Picard rank one whose primitive ample generator is very ample. Without the integral Picard-group hypothesis, torsion twists must also be considered.

### Propagation to every positive twist

Embed \(X\subset\mathbb P^N\) by the complete series \(|H|\), and write \(N_X=N_{X/\mathbb P^N}\). The Euler and tangent-normal sequences, together with Kodaira vanishing and Serre duality, give

\[
\alpha(X,H):=h^0(N_X\otimes H^{-1})-N-1
=h^1(T_X\otimes H^{-1}).
\]

For example, \(H^0(T_X\otimes H^{-1})=0\) follows from \(T_X\simeq\Omega_X^2\) and Kodaira–Akizuki–Nakano vanishing for the negative ample twist. This equality also appears as Proposition 2.1(iv) in [Lopez, *On the extendability of projective varieties*, pp. 2–3](https://arxiv.org/pdf/2102.04431#page=2).

Assume \(\alpha(X,H)=0\). Then

\[
H^0(N_X\otimes H^{-2})=0.
\]

Here is the elementary argument in [Lopez, Claim 2.3, p. 3](https://arxiv.org/pdf/2102.04431#page=3). Codimension one is impossible under \(\alpha=0\): a Calabi–Yau hypersurface in \(\mathbb P^4\) is a quintic, for which the displayed normal-section count is larger than \(5\). Thus \(\operatorname{rank}N_X\geq2\). A nonzero section \(\sigma\) of \(N_X\otimes H^{-2}\), multiplied by a basis of \(H^0(H)\), would give \(N+1\) independent sections of \(N_X\otimes H^{-1}\). They would be a basis since \(\alpha=0\). But \(N_X\otimes H^{-1}\) is globally generated, being a quotient of \(\mathcal O_X^{N+1}\) by the Euler and normal sequences. These sections have generic span of rank one, a contradiction.

Multiplication by a nonzero section of \(H^{m-2}\) now gives

\[
H^0(N_X\otimes H^{-m})=0\qquad(m\geq2).
\]

For \(m\geq2\), the Euler sequence gives

\[
H^0(T_{\mathbb P^N}|_X\otimes H^{-m})
=H^1(T_{\mathbb P^N}|_X\otimes H^{-m})=0.
\]

Consequently the tangent-normal sequence proves

\[
H^1(T_X\otimes H^{-m})=0\qquad(m\geq1).
\]

Applying the first equality to the complete embedding by \(H^m\), its invariant \(\alpha(X,H^m)\) is zero for every \(m\geq1\).

### Passage from an abstract extension to a projective extension

Suppose an extension \(Y\) with normal line bundle \(L=H^m\) existed, and put \(A=-K_Y\). Canonical singularities are klt, so Kawamata–Viehweg vanishing gives \(H^1(Y,\mathcal O_Y)=0\). The restriction sequence

\[
0\longrightarrow\mathcal O_Y
\xrightarrow{\ s\ }\mathcal O_Y(A)
\longrightarrow L\longrightarrow0
\]

shows that all sections of \(L\) lift. Since \(L\) is globally generated on \(X\), these lifts generate \(A\) along \(X\); the defining section \(s\) generates it away from \(X\). Thus \(A\) is globally generated. Its morphism

\[
f:Y\longrightarrow W\subset\mathbb P^{h^0(L)}
\]

is finite because \(A\) is ample. Its restriction to \(X\) is the complete embedding by \(L\), and the scheme-theoretic inverse image of the hyperplane \(\{s=0\}\) is exactly \(X\).

The following local argument handles the possibility that the image is nonnormal. The injection

\[
\mathcal O_W\longrightarrow f_*\mathcal O_Y
\]

has coherent cokernel \(Q\). Reducing by the hyperplane equation gives the surjection

\[
\mathcal O_{W\cap\{s=0\}}\longrightarrow f_*\mathcal O_X,
\]

because \(f|_X\) is a closed immersion. Hence \(Q/sQ=0\) at each point of \(f(X)\), and Nakayama's lemma gives \(Q=0\) near \(f(X)\). Therefore \(f\) is an isomorphism there and is birational. Moreover \(W\cap\{s=0\}=f(X)\) scheme-theoretically, since that intersection has no points outside \(f(X)\). Thus \(W\) is a projective extension, smooth along its hyperplane section \(X\).

The applicable Zak–L'vovsky theorem excludes a nonconical extension when \(\alpha(X,L)=0\). Its singular-extension scope is explicit in [Bangere–Mukherjee, Definition 1.1 and Theorem 1.4](https://arxiv.org/html/2409.03960v1#S1); the original source is [L'vovsky, *Extensions of projective varieties and deformations I*, Michigan Math. J. 39 (1992), 41–51](https://doi.org/10.1307/mmj/1029004452). Thus \(W\) must be a projective cone over \((X,L)\).

Since \(Y\) is normal and finite birational over \(W\), it is its normalization. Near the vertex, this is the normal affine cone obtained from the full section ring

\[
R(X,L)=\bigoplus_{k\geq0}H^0(X,L^k).
\]

Using the full ring is necessary when the given embedding is not projectively normal.

The contraction of the zero section in \(\operatorname{Tot}(L^{-1})\) resolves this cone near its vertex. Write its exceptional divisor as \(E\simeq X\). Its normal line bundle is \(L^{-1}\), while adjunction gives

\[
K_{\operatorname{Tot}(L^{-1})}|_E\simeq L.
\]

If \(a\) denotes its discrepancy over the Gorenstein cone, restricting the discrepancy identity to \(E\) gives \(L\simeq L^{-a}\). Ampleness forces \(a=-1\). The normalization therefore is not canonical, contradicting the assumed singularities of \(Y\). This proves the proposition.

## Relation to an older smooth-ambient criterion

[Fujita, *Impossibility criterion of being an ample divisor*, Theorem 1.2, p. 356](https://www.jstage.jst.go.jp/article/jmath1948/34/2/34_2_355/_pdf#page=2), proves that if a smooth ample divisor has all the negative tangent-cohomology vanishings above in a smooth ambient variety, the pair must be projective space and a hyperplane. That theorem alone does not exclude a singular canonical ambient. The finite-map and cone-discrepancy argument above supplies the required singular-ambient step, with very ample normal polarization.

## Tonoli degree-16 computation

The degree-16 format is

\[
F=\ker\bigl(\mathcal O_{\mathbb P^6}^{13}
\xrightarrow{\ \psi\ }\mathcal O_{\mathbb P^6}(1)^2\bigr),
\qquad \sigma\in H^0(\mathbb P^6,\wedge^2F(1)).
\]

It is recorded in [Kapustka–Kapustka, *Tonoli's Calabi–Yau threefolds revisited*, Table 2 and Example 3.1](https://arxiv.org/pdf/1310.0774#page=3). A skew \(13\times13\) matrix \(\Phi\) of linear forms satisfying \(\psi\Phi=0\) represents such a section. Its rank-at-most-eight locus gives the Pfaffian threefold after saturation.

A calculation in Macaulay2 1.26.06 over \(\mathbb F_{101}\), with random seed \(21016\), returned:

```text
matrix 728 546
sections 70
codim/degree 3 16
minimal ideal generators: 22 of degree 4, 1 of degree 5
```

These are construction data only. Smoothness, simple connectedness, and the vanishing \(h^0(N_X(-1))=7\) have not been established by this calculation. In particular they do not establish a counterexample to Fano extension.

There is a useful separate restriction on the fundamental-group gap for a smooth complex member. [Livorni–Sommese, Theorem (1.1), printed pp. 551–552](https://numdam.org/item/ASNSP_1986_4_13_4_537_0.pdf#page=16), proves that a smooth nondegenerate \(n\)-fold in \(\mathbb P^N\) with torsion canonical bundle and degree \(d<n(N+1)\) has finite fundamental group of order at most \((n^2+n-2)/(n(N+1)-d)\). With \((n,N,d)=(3,6,16)\), this gives \(|\pi_1(X)|\le2\). Thus simple connectedness in the proposed degree-16 example would require excluding only a double universal cover. This restriction does not prove the missing exclusion or assert smoothness of the finite-field model.

The exact ideal was saved in the temporary file `/tmp/ample-rank-tonoli16-ideal.m2`; it can be regenerated with the following script. The final two lines ask for the decisive sheaf cohomology rather than merely the degree-minus-one piece of a module. This distinction matters: the Tonoli embedding is not projectively normal, so replacing sheaf sections by the corresponding degree of its homogeneous coordinate ring can miss sections.

```macaulay2
setRandomSeed 21016;
kk=ZZ/101;
S=kk[x_0..x_6];
psi=random(S^{2:0},S^{13:-1});
qmons=flatten entries basis(2,S);
skewPairs=subsets(toList(0..12),2);
cols=flatten apply(skewPairs,p->apply(toList(0..6),k->(
    vals=flatten apply(toList(0..1),a->apply(toList(0..12),b->
        if b==p#1 then psi_(a,p#0)*S_k
        else if b==p#0 then -psi_(a,p#1)*S_k else 0_S));
    flatten apply(vals,f->apply(qmons,q->sub(coefficient(q,f),kk)))
)));
B=transpose matrix cols;
K=gens kernel B;
v=K*random(kk^(numColumns K),kk^1);
phi=matrix table(13,13,(a,b)->0_S);
scan(toList(0..#skewPairs-1),i->(
    p:=skewPairs#i;
    ff:=sum(toList(0..6),k->sub(v_(7*i+k,0),S)*S_k);
    phi=phi+matrix table(13,13,(a,b)->
        if a==p#0 and b==p#1 then ff
        else if a==p#1 and b==p#0 then -ff else 0_S);
));
assert(psi*phi==0);
I=saturate pfaffians(10,phi);
(codim I, degree I, betti gens I)
N=Hom(I,S/I);
rank HH^0((sheaf N)(-1))
```

A successful value of \(7\) would still need a characteristic-zero lifting and semicontinuity argument in the Pfaffian family, and a source or proof of the required fundamental group and Picard group. A value larger than \(7\) would leave the criterion inconclusive for that model. No result for this final value was obtained in batch twenty-one.

## Completed follow-up

Batch twenty-two completes all these steps in [the negative tangent calculation](tonoli-degree-sixteen-negative-tangent-vanishing.md) and [the simple-connectedness proof](degree-sixteen-simply-connectedness.md). A nonempty open complex Tonoli family has Hodge pair $(1,31)$, primitive Picard generator $H$, trivial fundamental group, and $H^1(T_X(-H))=0$. The criterion proved here therefore excludes every canonical Gorenstein Fano fourfold extension with ample normal bundle for those members. The earlier exploratory script and its limitations above are retained as history; the successful full-section-module calculation and lifting certificate are in [the permanent computation directory](tonoli-degree-sixteen/README.md). The completed deductions remain pending independent review.
