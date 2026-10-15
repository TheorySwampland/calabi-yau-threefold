# Birational transfer of the section obstruction

Date: 2026-10-16. Status: complete conditional section-transfer lemmas, including finite-index Du Val boundaries, contractions to a point, and the specified negative-pairing curve case. These results do not establish an unrestricted iteration through terminal models and flips.

## Result

The [anticanonical section obstruction](k3-anticanonical-section-volume.md) can be transferred without proving that the pushed divisor is ample. What must be retained is an unbounded space of sections and a finite orbit of restriction classes. This gives a controlled transfer for a contraction to a point, and a conditional transfer for a smooth contraction to a curve.

The section lemma also extends to a \(\mathbb Q\)-Cartier boundary with a normal Du Val elephant. The proof below keeps track of the finitely many divisorial-sheaf quotients associated with the local index. No Kodaira-vanishing assertion on the singular target is used.

## Filtration without ampleness

Let \(Y\) be a normal connected projective variety and \(S'\subset Y\) a nonzero effective Cartier divisor. Assume that \(S'\) is a normal surface with Du Val singularities and that its minimal resolution

\[
\mu:\widetilde S\longrightarrow S'
\]

is a projective K3 surface. Put

\[
n'=\mu^*\mathcal O_{S'}(S').
\]

Let \(M_i\) be Cartier divisors on \(Y\). Suppose the classes

\[
G_i=\mu^*(M_i|_{S'})
\]

belong to finitely many orbits under a subgroup of \(\operatorname{Aut}(\widetilde S)\) fixing \(n'\).

**Proposition.** If \(-n'\) is not pseudoeffective, then \(h^0(Y,M_i)\) is bounded independently of \(i\). No positivity assumption on \(M_i\) is needed.

Choose representatives \(G_1^\circ,\ldots,G_r^\circ\). Closedness of the pseudoeffective cone gives an integer \(k_0\) such that every \(G_j^\circ-kn'\) is non-pseudoeffective for \(k\ge k_0\). Otherwise, division by an unbounded sequence of such \(k\) would show that \(-n'\) is pseudoeffective. Therefore

\[
h^0(S',M_i|_{S'}-kS'|_{S'})
=h^0(\widetilde S,G_i-kn')=0
\qquad(k\ge k_0).
\]

The equality uses \(\mu_*\mathcal O_{\widetilde S}=\mathcal O_{S'}\) and the projection formula. Iterating

\[
0\longrightarrow\mathcal O_Y(M_i-(k+1)S')
\longrightarrow\mathcal O_Y(M_i-kS')
\longrightarrow\mathcal O_{S'}(M_i|_{S'}-kS'|_{S'})
\longrightarrow0
\]

gives a uniform bound by the finite sums

\[
\sum_{k=0}^{k_0-1}h^0(\widetilde S,G_j^\circ-kn').
\]

For each \(i\), the tail on \(Y\) eventually vanishes: intersection of \(M_i-kS'\) with a fixed ample complete-intersection curve becomes negative. This proves the proposition.

## Boundary of finite index

Now suppose that \(Y\) is normal, that \(S'\) is a prime \(\mathbb Q\)-Cartier divisor, and that \(Y\) is smooth at the generic point of every curve in \(S'\). A terminal threefold satisfies the last condition. Assume again that \(S'\) has Du Val singularities and its minimal resolution \(\widetilde S\) is K3. Fix \(r>0\) such that \(rS'\) is Cartier, and define the rational normal class

\[
n'=\frac1r\mu^*((rS')|_{S'}).
\]

Keep \(M_i\) Cartier, and assume their pulled-back restriction classes \(G_i\) have finitely many orbits under a subgroup fixing \(n'\) and preserving the finite set of \(\mu\)-exceptional curves. Passing to a finite-index subgroup, one can require that it fix each exceptional component.

**Finite-index extension.** Under these assumptions, \(-n'\) non-pseudoeffective still implies a uniform bound on \(h^0(Y,M_i)\).

Use the divisorial sheaves

\[
\mathcal O_Y(M_i-kS')
\]

and their successive quotients on \(S'\). Such a quotient is torsion-free of rank one over \(\mathcal O_{S'}\). This follows directly from the valuation definition of a divisorial sheaf: if a function nonzero at the generic point of \(S'\) takes a local section into \(\mathcal O_Y(M_i-(k+1)S')\), its \(S'\)-valuation was already large enough to put the section in that subsheaf. Conditions at other prime divisors already hold because the section belongs to \(\mathcal O_Y(M_i-kS')\).

For \(0\le s<r\), put

\[
\mathcal F_s=
\left(
\mathcal O_Y(-sS')/
\mathcal O_Y(-(s+1)S')
\right)^{**},
\]

where the double dual is taken on the normal surface \(S'\). Write \(k=qr+s\). The reflexive hull of the \(k\)-th quotient for \(M_i\) is

\[
\mathcal O_{S'}(M_i-qrS')\otimes\mathcal F_s.
\]

On the complement of finitely many points, \(\mathcal F_s\) is the ordinary restriction of \(\mathcal O_Y(-sS')\). Thus

\[
\mathcal F_s^{[r]}\simeq\mathcal O_{S'}((-rsS')|_{S'}),
\]

because this equality extends uniquely across codimension two for reflexive sheaves on a normal surface.

Represent \(\mathcal F_s\) by an integral Weil divisor \(A_s\) on \(S'\). Du Val surface singularities are \(\mathbb Q\)-factorial, so its rational pullback is defined, with numerical class

\[
[\mu^*A_s]=-s n'.
\]

Sections of \(\mathcal O_{S'}(A_s)\) agree with sections of
\(\mathcal O_{\widetilde S}(\lfloor\mu^*A_s\rfloor)\). Indeed, an effective rational Cartier divisor has effective pullback, and the assertion in the opposite direction follows by pushforward. The difference between \(\mu^*A_s\) and its round-down is a fixed fractional divisor \(\delta_s\) supported on the exceptional curves. Hence the \(k\)-th quotient has at most

\[
h^0\bigl(\widetilde S,G_i-(qr+s)n'-\delta_s\bigr)
\]

sections.

There are only finitely many \(\delta_s\), and the chosen automorphism subgroup fixes each of them. If \(-n'\) is not pseudoeffective, closedness of the pseudoeffective cone gives a uniform \(q\)-cutoff for all the finitely many orbit representatives and residues \(s\). The divisorial filtration therefore has a uniformly vanishing tail. Its spaces of sections on \(Y\) eventually vanish for each individual \(i\) by intersection with a fixed ample curve, exactly as in the Cartier case. This proves the extension.

## Source of unbounded sections

Suppose initially that \(X\) is a smooth projective threefold with a smooth anticanonical K3 divisor \(S\), and \(L_i\) are ample Cartier divisors satisfying

\[
H_i=L_i|_S,\qquad H_i^2=g,\qquad H_in=B,\qquad L_i^3\longrightarrow\infty.
\]

Kodaira vanishing and the anticanonical restriction sequence imply \(h^0(X,kL_i)=\chi(X,kL_i)\) for \(k>0\). Riemann–Roch gives, for every fixed integer \(k\ge2\),

\[
h^0(X,kL_i)-k h^0(X,L_i)
=\frac{k^3-k}{6}L_i^3
+\frac{k^2-k}{4}g
+1-k.
\]

Thus \(h^0(X,kL_i)\longrightarrow\infty\) for every fixed \(k\ge2\). This conclusion does not require a sign or an asymptotic bound for \(L_i c_2(X)\).

Now let \(\pi:X\to Y\) be birational, with exceptional divisor \(E\), and suppose

\[
\pi^*M_i=L_i+a_iE,\qquad a_i\ge0.
\]

After a fixed denominator-clearing multiplication, if available, the inclusion of section spaces gives

\[
h^0(Y,kM_i)
=h^0(X,k\pi^*M_i)
\ge h^0(X,kL_i)
\longrightarrow\infty.
\]

Consequently, the preceding filtration proposition forces \(-n'\) to be pseudoeffective whenever the target restriction classes have the required finite-orbit property. The divisors \(M_i\) need not be ample or nef.

## Controlled contraction to a point

Assume that \(\pi:X\to Y\) is a \(K_X\)-negative elementary divisorial contraction to a point, that \(S'=\pi(S)\) is \(\mathbb Q\)-Cartier with Du Val singularities, and that \(\pi|_S:S\to S'\) is its minimal resolution. Assume also that \(Y\) is smooth at the generic point of every curve in \(S'\), as holds for a terminal target. Write

\[
\pi^*S'=S+bE,\qquad b>0,\qquad F=E|_S.
\]

Suppose also that

\[
-n=N
\]

is an effective rational divisor with negative-definite intersection matrix. In the irrational-nef setting this is the zero-positive-part Zariski decomposition. Its uniqueness implies that \(\operatorname{Aut}(S,n)\) preserves \(N\) and permutes its finitely many irreducible components.

Every irreducible component \(\Gamma\) of \(F\) is contracted by \(\pi\), and hence

\[
n\Gamma=S\Gamma=(-K_X)\Gamma>0.
\]

It follows that \(N\Gamma<0\), so \(\Gamma\) belongs to \(\operatorname{Supp}(N)\). Thus \(F\) is supported on \(\operatorname{Supp}(N)\).

The original degree constraints give finitely many \(\operatorname{Aut}(S,n)\)-orbits of the ample \(H_i\). This is the finite-polarization theorem together with the negative-definite lattice argument for the normal class. Passing to a finite-index subgroup fixing every component of \(N\) preserves finiteness of the orbit set and fixes \(F\).

Choose one component \(\Gamma\subset F\). Because \(-E\) is relatively ample, \(E\Gamma<0\). In

\[
L_i=\pi^*M_i-a_iE
\]

the coefficient is

\[
a_i=\frac{H_i\Gamma}{-E\Gamma}>0.
\]

The finite-orbit statement makes \(H_i\Gamma\), and hence \(a_i\), take only finitely many values. With a fixed Cartier denominator for the descended classes, the pulled-back restriction classes

\[
(\pi|_S)^*(M_i|_{S'})=H_i+a_iF
\]

therefore have finitely many orbits under a group fixing

\[
(\pi|_S)^*n'=n+bF.
\]

The section obstruction transfers to \(Y\), using the finite-index extension if \(S'\) is not Cartier. The exceptional curves of \(S\to S'\) are among the components of \(N\), so the same finite-index subgroup fixes the fractional correction divisors.

There is also a direct normal-class argument in this case:

\[
-n'=(\pi|_S)_*N
\]

as a rational divisor class on \(S'\). The exceptional contribution \(F\) pushes to zero, so the new negative normal class is effective. Its pullback to \(S\) is pseudoeffective as well.

The new normal class may be zero. Neither this direct argument nor the section obstruction guarantees another negative root on the next model.

## Controlled contraction to a curve

Assume now that \(\pi:X\to Y\) is the blowup of a smooth curve \(C\subset S'\), that \(Y,S'\) are smooth, and that \(\pi|_S:S\to S'\) is an isomorphism. Identify the two K3 surfaces. Then

\[
E|_S=C,\qquad C^2=-2,\qquad n'=n+C,\qquad -n'=N-C.
\]

Here \(C^2=-2\) is an additional consequence of the intended setting when \(D|_S\) is irrational isotropic nef and \(D|_S\cdot C=0\): a nonzero irreducible rational class orthogonal to that ray has negative square.

Suppose, in addition, that

\[
NC<0.
\]

Then \(C\) is a component of \(N\), the numbers \(d_i=H_iC\) range over a finite set, and \(nC=-NC>0\). Writing \(L_i=\pi^*M_i-a_iE\), standard blowup intersection identities give

\[
L_i^2E=2a_i d_i-a_i^2(nC).
\]

For completeness, \(M_iC=d_i-2a_i\), while

\[
E^3=-\deg N_{C/Y}=2-n'C=4-nC.
\]

Substitution into \(L_i^2E=2a_i(M_iC)+a_i^2E^3\) gives the displayed formula. Since \(L_i\) is ample,

\[
0<a_i<\frac{2d_i}{nC}.
\]

A fixed denominator then makes the set of \(a_i\) finite. A finite-index subgroup of \(\operatorname{Aut}(S,n)\) fixes \(C\). Hence the classes \(H_i+a_iC\) have finitely many orbits under a group fixing \(n'=n+C\). Applying the section obstruction to the unbounded pushed section spaces shows that \(N-C=-n'\) is pseudoeffective.

In the irrational-nef setting, the rational Zariski positive part of \(N-C\) vanishes, so \(N-C\) is represented by an effective rational root divisor. Thus, under the stated volume and negativity hypotheses, subtraction of the center does not destroy effectiveness.

## Gap

The curve-contraction argument does not establish persistence when \(NC\ge0\), nor when the main center curve is outside \(\operatorname{Supp}(N)\). In those cases the area identity does not bound \(a_i\), and the original normal-preserving automorphism group need not control \(H_iC\).

It is also essential not to identify a negative root with the chosen Mori ray without justification. When \(S\to S'\) is an isomorphism, no curve in \(S\) is contracted. A \(K_X\)-negative extremal ray selected from a cone decomposition of a root can instead be generated by fibers outside \(S\).

These statements give controlled birational steps, not a rank-free iteration theorem through arbitrary terminal divisorial contractions and flips. Normality and the Du Val property of each new anticanonical surface remain hypotheses to establish in an intended MMP application.

## Source

The only non-elementary finite-orbit input is finiteness of ample polarizations of fixed degree on a fixed K3 surface up to automorphism: Daniel Huybrechts, *Finiteness of polarized K3 surfaces and hyperkähler manifolds*, Annales Henri Lebesgue **1** (2018), Theorem 0.1, [full text](https://ahl.centre-mersenne.org/item/10.5802/ahl.6.pdf). The orbit refinement for a fixed normal class and the contraction calculations above are included explicitly.
