# Projective K3 gluing with controlled restriction cones

Date: 2026-10-12. Status: a derived finiteness criterion for fixed projective building blocks. It does not bound arbitrary building blocks or smoothings of nonprojective central spaces.

## Result

Fix smooth projective threefolds \(Y_1,Y_2\), smooth divisors \(S_i\subset Y_i\), and identifications \(S_i\simeq S\) with one projective K3 surface. For \(\phi\in\operatorname{Aut}(S)\), form the normal crossing gluing

\[
Z_\phi=Y_1\cup_\phi Y_2.
\]

Write \(r_i:N^1(Y_i)_{\mathbb R}\to N^1(S)_{\mathbb R}\) for restriction. Let \(G_i\subset\operatorname{Aut}(S)\) be the image of the automorphisms of the pair \((Y_i,S_i)\).

Assume there are rational polyhedral cones

\[
\Pi_i\subseteq\operatorname{Nef}(S)
\quad\text{such that}\quad
r_i\operatorname{Amp}(Y_i)\subseteq G_i\Pi_i.
\tag{1}
\]

**Theorem.** Only finitely many isomorphism classes of projective gluings \(Z_\phi\) occur. More precisely, the gluing automorphisms which admit a projective gluing belong to finitely many double cosets under \(G_1,G_2\).

A concrete sufficient hypothesis is that both \(\operatorname{Nef}(Y_i)\) are rational polyhedral. In that case take \(\Pi_i=r_i\operatorname{Nef}(Y_i)\) and use the identity elements in (1). In fact there are then only finitely many possible gluing automorphisms themselves.

If also

\[
S_i\in|-K_{Y_i}|,
\qquad H^1(Y_i,\mathcal O_{Y_i})=H^2(Y_i,\mathcal O_{Y_i})=0,
\tag{2}
\]

the strict smooth projective CY threefolds obtained by smoothing these projective gluings represent finitely many deformation classes. Requiring the normal-bundle matching condition

\[
N_{S_1/Y_1}\otimes\phi^*N_{S_2/Y_2}\simeq\mathcal O_S
\tag{3}
\]

only decreases the collection. The theorem does not assert existence of a smoothing from (2)–(3) alone.

## A finite transporter

Let \(V=N^1(S)_{\mathbb R}\), let \(\Lambda=\operatorname{NS}(S)\), and let \(C\subset V\) be the component of the positive cone containing the ample cone. The intersection form has signature \((1,\rho(S)-1)\). Put

\[
C_+=\operatorname{conv}(\overline C\cap\Lambda_{\mathbb Q}).
\]

Every rational polyhedral cone in \(\operatorname{Nef}(S)\) lies in \(C_+\). The image \(\Gamma\) of \(\operatorname{Aut}(S)\) preserves \(C\) and \(\Lambda\).

The primary convex-geometric input is [Looijenga, *Discrete automorphism groups of convex cones of finite type*, Theorem 3.8, printed p. 1946](https://webspace.science.uu.nl/~looij101/conepaper.pdf): for a lattice-preserving cone group, transporters between relative interiors of polyhedral cones in \(C_+\) are finite modulo the pointwise stabilizer of the containing face of \(C_+\).

Consequently, for rational polyhedral \(\Pi_1,\Pi_2\subseteq\overline C\),

\[
\{\gamma\in\Gamma:\gamma\Pi_2\cap\Pi_1\cap C\ne\varnothing\}
\quad\text{is finite}.
\tag{4}
\]

To apply the theorem precisely, partition each \(\Pi_i\) into relative interiors of its finitely many faces. If two such relative interiors meet after applying \(\gamma\) at a point of \(C\), the smallest face of \(C_+\) containing either is all of \(C_+\). Its pointwise stabilizer in \(\Gamma\subset\operatorname{GL}(V)\) is trivial. The transporter for this pair of faces is therefore finite. Taking the finite union gives (4), including intersections on proper faces of \(\Pi_i\).

The kernel of \(\operatorname{Aut}(S)\to\Gamma\) is finite: it fixes an ample line bundle, and a polarized K3 surface has finite automorphism group. Thus (4) also holds for actual automorphisms of \(S\). No finite-generation claim for the building-block automorphism groups is required.

## Projectivity supplies the matching positive class

Suppose \(Z_\phi\) is projective. Restrict an ample line bundle on \(Z_\phi\) to obtain ample line bundles \(A_i\) on \(Y_i\). Their restrictions satisfy

\[
r_1A_1=\phi^*r_2A_2\in\operatorname{Amp}(S)\subset C.
\tag{5}
\]

Choose \(g_i\in G_i\) carrying these two classes into \(\Pi_i\), as allowed by (1). Changing the two identifications by these pair automorphisms replaces \(\phi\) within its double coset and changes (5) into a positive intersection between \(\Pi_1\) and a translate of \(\Pi_2\). Equation (4) leaves finitely many representatives. Pair automorphisms give isomorphic glued spaces, proving the theorem.

For the concrete rational-nef hypothesis, the linear image \(r_i\operatorname{Nef}(Y_i)\) is rational polyhedral. The restriction of a nef divisor is nef, and the restriction of an ample divisor is ample. Thus it has exactly the containment and positive-class properties used above. This argument allows the restriction cone to have smaller dimension than \(V\), and allows its boundary generators to be isotropic or zero.

## From a fixed projective gluing to smoothing classes

Fix one of the finitely many projective \(Z=Z_\phi\) satisfying (2). The structure-sheaf sequence

\[
0\longrightarrow\mathcal O_Z
\longrightarrow\mathcal O_{Y_1}\oplus\mathcal O_{Y_2}
\longrightarrow\mathcal O_S\longrightarrow0
\]

gives \(H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0\). The anticanonical identifications give \(\omega_Z\simeq\mathcal O_Z\); the constants used to identify the two residue forms can be rescaled to agree.

Choose one ample line bundle \(A\) on this fixed \(Z\), and replace it by a sufficiently high power. The obstruction to extending \(A\) across an infinitesimal deformation lies in \(H^2(Z,\mathcal O_Z)=0\). After shrinking a deformation germ, \(A\) therefore extends, stays relatively ample, and supplies an embedding with one fixed Hilbert polynomial. Equivalently, the sufficiently positive embedded deformation space covers the abstract deformation germ: the Euler sequence and \(H^1(Z,A)=H^2(Z,\mathcal O_Z)=0\) give the needed smoothness of the forgetful map.

Hence every sufficiently nearby abstract smoothing is represented in a finite-type Hilbert scheme with this chosen polynomial. The strict smooth CY locus near \([Z]\) is open: smoothness and the two structure-sheaf vanishings are open, while a generator of \(\omega_Z\) extends because \(H^1(Z,\omega_Z)=0\) and remains nowhere zero after shrinking. It has finitely many irreducible components. Their smooth dense open subsets, and a finite smooth stratification of the remainder, provide finitely many smooth quasi-projective bases. These are families in the exact deformation relation of the problem. Thus finitely many deformation classes occur near \(Z\).

Every smoothing germ has fibers arbitrarily close to \(Z\), so its smooth projective fibers give one of these classes. Apply this to the finite list of projective gluings. This proves the smoothing conclusion without choosing a bound on all possible polarizations of those fibers.

## Scope of the criterion

The recent [Lee survey, §2 and §5](https://arxiv.org/html/2608.07694v1) describes unbounded non-Kähler constructions by gluing quasi-Fano pieces, and retains simultaneous projectivity and normal-bundle matching as the difficulty for the projective finiteness problem. This does not contradict the criterion: the construction varies the blown-up blocks with the gluing parameter.

There is a second distinction. A smoothing with projective general fiber need not have a projective central space. [Hashimoto–Sano, §3.3, Lemma 3.14 and Proposition 3.18](https://arxiv.org/html/1902.01027v2#S3.SS3) use a weaker limiting big line bundle to exclude projective smoothings of their particular nonprojective gluings. Such a line bundle is not automatically ample on both components. It does not give (5), so it cannot be substituted into the proof above.

The present result therefore closes the following proposed source of infinitude: vary only the K3 gluing automorphism of fixed projective blocks while their restricted ample cones admit the control (1), and retain projectivity of the glued central space. Any construction escaping it must change a building block, leave that cone hypothesis, or allow nonprojective central spaces and prove projectivity only after smoothing. No claim is made that these remaining options are impossible.
