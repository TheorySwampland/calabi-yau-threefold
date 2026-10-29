# A pseudoeffective fixed center in the presence of a free action

Date: 2026-10-28. Status: a new original-model nefness and fibration theorem, using the frozen fixed splitting and fixed-curve inequality at their recorded evidence status. The deductions await independent review. Pseudoeffectivity of the rational center remains an explicit antecedent. No earlier packet is modified.

## Result

Work in the cubic-zero residual setting of [the fixed-center theorem](quotient-free-core-reflection.md#one-common-subgroup-contains-every-equality-action). Thus \(Y\) is a smooth projective strict Calabi–Yau threefold, \(L\) is its non-elementary actual Lorentz core, \(E\subset N^1(Y)_{\mathbb Q}\) its rational envelope, and

\[
 \Gamma=B_E\text{ is infinite},\qquad
 V=N^1(Y)_{\mathbb Q}=E\oplus U,
 \qquad U=V^\Gamma,
 \qquad F(E,U,U)=0.
 \tag{1}
\]

The cubic vanishes on \(E\). The group \(\Gamma\) has the same non-elementary core \(L\), and the common product relation is

\[
 xy=q(x,y)\gamma\quad(x,y\in L).
 \tag{2}
\]

For a rational ample class \(H\), normalized by \(H\gamma=1\), the frozen construction gives a rational center \(D=D_H\) such that

\[
 D\in U,\qquad H-D\in E,\qquad
 \gamma D=1,\qquad D^2E=0,\qquad
 HD^2=D^3,
 \qquad c_2(Y)D=c_2(Y)H>0.
 \tag{3}
\]

**Theorem.** Suppose \(D\) is pseudoeffective and \(\Gamma\) contains a nontrivial finite subgroup \(G\) acting freely on \(Y\). Then \(D\) is nef on the original \(Y\), with

\[
 D^2=0,\qquad \nu(D)=1.
 \tag{4}
\]

Accepted rational numerical semiampleness therefore gives a fibration of \(Y\) over a curve. Every finite free quotient by a subgroup of \(\Gamma\) likewise has a curve fibration on the original quotient model. The positive Chern degree makes the general smooth fibers K3 surfaces.

In particular, for a nontrivial free equality action, the previous movable-center hypothesis can be weakened to **pseudoeffectivity**. No effective representative of \(D\), no rationality of its divisorial Zariski coefficients, and no nef attainment on a different birational model are assumed.

## A negative-part prime is numerically rigid

Write the divisorial Zariski decomposition

\[
 D=P+N,
 \qquad P=P_\sigma(D)\in\overline{\operatorname{Mov}}(Y),
 \qquad N=\sum_{i=1}^r a_iB_i,
 \qquad a_i=\sigma_{B_i}(D)>0.
 \tag{5}
\]

The support is finite. The basic properties used here are numerical invariance, homogeneity and subadditivity of \(\sigma_B\), its vanishing on the closed movable cone, and the identification of negative-part primes with the divisorial components of the diminished base locus. The finite decomposition and the last identification are recorded in [Lehmann, *The movable cone via intersections*, §2.1 and Proposition 2.3](https://sites.bc.edu/lehmann/wp-content/uploads/sites/36/2019/12/movcone.pdf), with the exact Nakayama references there.

**Lemma 1.** Every \(B_i\) satisfies \(\sigma_{B_i}(B_i)=1\). If an effective prime \(B'\) is numerically equivalent to \(B_i\), then \(B'=B_i\).

**Proof.** Fix \(i\). An effective prime distinct from \(B_i\) has \(\sigma_{B_i}=0\), while \(\sigma_{B_i}(B_i)\le1\). Using (5), subadditivity gives

\[
 a_i=\sigma_{B_i}(D)
 \le a_i\sigma_{B_i}(B_i)\le a_i.
 \tag{6}
\]

Thus equality holds. If \(B'\ne B_i\) were an effective prime with the same numerical class, numerical invariance would give \(\sigma_{B_i}(B')=1\), whereas its effective representative avoids \(B_i\) and gives zero. \(\square\)

Because \(D\) is \(\Gamma\)-fixed, equivariance of the negative part makes \(\Gamma\) permute the finite set \(\{B_i\}\). Pass temporarily to a finite-index subgroup fixing each prime. Its fixed subspace in \(E\) is zero: finite-index passage preserves every loxodromic endpoint and hence the absolutely irreducible core, and each conjugate simple summand of \(E_{\mathbb C}\) remains nontrivial. Therefore its fixed subspace in \(V\) is exactly \(U\). Every \([B_i]\) lies in \(U\).

It follows that the **whole** \(\Gamma\) fixes each numerical class \([B_i]\). Lemma 1 upgrades this to

\[
 g(B_i)=B_i\qquad(g\in\Gamma).
 \tag{7}
\]

This removes the prime-permutation ambiguity before using the free action. Both \(P\) and each prime class are in \(U_{\mathbb R}\).

## Uniruledness and the resolved surface action

**Lemma 2.** Each \(B_i\) is uniruled. If \(\gamma B_i>0\), the minimal resolution of its normalization is a rational surface.

**Proof.** By Lemma 1, \(B_i\) is a divisorial component of \(\mathbf B_-(B_i)\). Apply [Boucksom–Broustet–Pacienza, arXiv:0902.1142v2, Theorem B(i), p. 2](https://arxiv.org/pdf/0902.1142v2) to the pseudoeffective line bundle \(\mathcal O_Y(B_i)\). The theorem applies to a smooth projective variety when \(-K_Y\) is nef; here \(K_Y\simeq\mathcal O_Y\). It makes every such component uniruled. No bigness hypothesis is required. In particular, this step does not require a nonbig boundary MMP or an effective representative of the original center.

Let

\[
 S\xrightarrow{\mu}\overline B_i\xrightarrow{\nu}B_i
 \tag{8}
\]

be the normalization followed by its minimal resolution. This is a smooth projective surface. Normalization is functorial, and uniqueness of the minimal resolution of a normal surface lifts every automorphism in (7). These lifts are compatible with composition. The resolved surface remains uniruled because that property is birational.

Restriction and pullback give an equivariant map \(j:L\to N^1(S)_{\mathbb R}\), with

\[
 j(x)j(y)=B_ixy=(\gamma B_i)q(x,y).
 \tag{9}
\]

If \(\gamma B_i>0\), this form is nondegenerate on \(L\), so \(j\) is injective. A loxodromic actual element of \(\Gamma\) therefore induces an automorphism of \(S\) with an eigenvalue greater than one on its divisor space.

A smooth projective uniruled surface is birationally ruled. If its ruling base had positive genus, its canonical ruling would be preserved by every automorphism; the nonzero integral nef isotropic fiber class would be fixed. An isometry of the surface intersection form fixing that class cannot be loxodromic: a loxodromic's two endpoint eigenlines span the Lorentz plane, and its fixed space lies in the negative-definite complement. Thus its spectral radius would be one, a contradiction. The ruling base is therefore rational, and \(S\) is a rational surface. \(\square\)

This proof applies to normal singular and nonnormal primes alike. It does not replace their normalization by the original prime or use a smooth-surface adjunction formula on that prime.

## Freeness removes every positive-degree negative prime

**Lemma 3.** Under the theorem's free-action hypothesis,

\[
 \gamma B_i=0\qquad\text{for every }i.
 \tag{10}
\]

**Proof.** The nef-square ray \(\gamma\) is nonnegative on every effective prime. If \(\gamma B_i>0\), Lemma 2 supplies a rational surface \(S\) as in (8). The full group \(G\) stabilizes \(B_i\) by (7), and its lifted action on \(S\) is free: a fixed point upstairs would map to a fixed point on \(Y\).

A nonidentity automorphism of a smooth rational projective surface has a fixed point by holomorphic Lefschetz for \(\mathcal O_S\): the alternating trace is one because \(H^0(\mathcal O_S)=\mathbb C\) and \(H^1(\mathcal O_S)=H^2(\mathcal O_S)=0\). This contradicts freeness of any nonidentity member of \(G\). Hence (10) holds. \(\square\)

There is no assumption that the finite group is cyclic, that its extension splits, or that the original prime is smooth. The contradiction takes place on a functorial smooth surface carrying the actual lifted free action.

For later use, (10) implies a stronger curve statement:

\[
 EC=0\qquad\text{for every curve }C\subset B_i.
 \tag{11}
\]

One proof uses the retained field map: \(B_i\) is rational, so \(\gamma B_i=0\) forces \(a_{B_i}=0\); together with \(B_i\in U\) and \(F(E,U,U)=0\), this gives \(B_iE=0\). There is also a direct surface proof that avoids field coordinates. In (9), the image of \(L\) is now totally isotropic, hence has dimension at most one by surface Hodge index. The map is equivariant for the irreducible \(\Gamma\)-module \(L\), of dimension at least three, so it is zero. Its rational kernel contains the minimal rational envelope \(E\). Therefore every class in \(E\) restricts numerically trivially to \(S\), and projection formula for curves dominating \(C\) gives (11), including curves in the conductor or singular locus.

## Nefness on the original model

Choose a timelike nef \(\alpha\in L\) whose minimal rational envelope is \(E\), as in the frozen core construction. Since \(P\in U_{\mathbb R}\), equation (1) gives

\[
 \alpha P^2=0.
 \tag{12}
\]

The retained [fixed-curve inequality](quotient-movable-null-limit.md#a-quantitative-fixed-curve-inequality), applied to the closed-movable \(P\) and nef \(\alpha\), implies

\[
 PC<0\quad\Longrightarrow\quad \alpha C=0
 \quad\Longrightarrow\quad EC=0.
 \tag{13}
\]

The last implication uses the minimal rational envelope. No uniform constant in the fixed-curve estimate is needed.

Suppose an irreducible curve \(C\) had \(DC<0\). If \(C\subset\operatorname{Supp}N\), equation (11) gives \(EC=0\). If it is not contained in that support, effectivity of \(N\) gives \(NC\ge0\), so \(PC<0\), and (13) gives the same conclusion. In both cases \(H-D\in E\) yields

\[
 DC=HC>0,
 \tag{14}
\]

a contradiction. Thus \(D\) is nef on the original smooth \(Y\). In particular its divisorial negative part is actually zero.

An infinite actual subgroup cannot fix a big class on a strict Calabi–Yau source, by the retained compact-degree-slice argument in [the fixed-center note](quotient-free-core-reflection.md#a-movable-center-closes-the-remaining-equality-case). Hence the \(\Gamma\)-fixed nef class \(D\) is nonbig. Equations (3) now give

\[
 0=D^3=HD^2.
 \tag{15}
\]

The nef-square curve class \(D^2\) has zero degree against ample \(H\), so it vanishes numerically. Since \(\gamma D=1\), the class \(D\) is nonzero and has numerical dimension one, proving (4).

Apply [the accepted numerical-semiampleness paper, October 3, 2026, Corollary 1.2](../input/openai/numerical-semiampleness/sections/introduction.tex) to the rational nef divisor on \((Y,0)\). A semiample numerical representative defines a curve fibration. For any finite free subgroup of \(\Gamma\), a norm of an integral representative of a multiple of \(D\) descends with its actual linearization; its quotient class is nef and has numerical dimension one. The same accepted theorem applies on that original quotient. Since the Chern degree is positive in (3), the general smooth fiber is K3, rather than abelian. No flop is used in this conclusion.

## Nonnormal adjunction and its precise role

The surface proof above deliberately does not identify \(K_S\) with \(B_i|_{B_i}\). For completeness, the correct comparison is as follows. A prime Cartier divisor \(B_i\) in smooth \(Y\) is Gorenstein, with \(\omega_{B_i}\simeq\mathcal O_{B_i}(B_i)\). Let \(C_{\mathrm{cond}}\) be the effective conductor Weil divisor on its normalization. Finite duality gives

\[
 K_{\overline B_i}+C_{\mathrm{cond}}
 =\nu^*(B_i|_{B_i}).
 \tag{16}
\]

The sum on the left is Cartier; \(K_{\overline B_i}\) is not assumed separately \(\mathbb Q\)-Cartier. The relevant general statement is [Reid, *Nonnormal del Pezzo surfaces*, arXiv:alg-geom/9404002v1, Proposition 2.3](https://arxiv.org/pdf/alg-geom/9404002v1), which is formulated for an \(S_2\) scheme with invertible dualizing sheaf and is not restricted to the anticanonical ampleness used elsewhere in that paper.

On the resolution in (8), write

\[
 \mu^*\nu^*(B_i|_{B_i})
 =K_S+\widetilde C_{\mathrm{cond}}+Z_{\mathrm{exc}}.
 \tag{17}
\]

The divisor \(Z_{\mathrm{exc}}\) is exceptional and may have coefficients of either sign. Pullback of \(\alpha|_{B_i}\) has degree zero on every exceptional curve. Thus (1) would give only

\[
 K_S\alpha_S
 =-\widetilde C_{\mathrm{cond}}\alpha_S\le0,
 \tag{18}
\]

not an unqualified equality \(K_S\alpha_S=0\). This weaker adjunction inequality is not the uniruledness input in Lemma 2. The latter comes directly from the exact diminished-base-locus theorem and remains valid with arbitrary singularities of the prime. No conductor coefficient or discrepancy sign is suppressed.

## Source boundary and remaining antecedent

The new decisive steps are numerical rigidity of negative-part primes, their full actual stabilization, rationality of a resolved positive-\(\gamma\) prime, and its exclusion by the lifted free action. The final curve-sign argument upgrades the center from pseudoeffective to nef on the original source. It retains the frozen fixed splitting and fixed-curve inequality at their stated research evidence status, and invokes accepted semiampleness only after rational nefness is established.

What is not proved is pseudoeffectivity of \(D_H\) in general. Without that antecedent there is no divisorial Zariski decomposition to which this proof applies. Without a nontrivial free subgroup, the rational negative primes are not excluded by the surface argument. No uniform Type-III Chern estimate, assumed effectivity of the center, or arithmetic replacement for the actual group is used.
