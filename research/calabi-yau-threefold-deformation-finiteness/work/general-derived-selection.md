# A cohomological obstruction to derived polarization selection

Date: 2026-10-22. Status: a conditional extension of a published finiteness criterion, an actual obstruction on a general quintic, and an integral polarization invariant. The new deductions await independent review. No infinite family of nonisomorphic Fourier–Mukai partners is constructed.

## Main result

A general smooth quintic threefold \(X\subset\mathbf P^4\) has

\[
\mathbf Z^{2874}
\hookrightarrow
\ker\!\left[
\operatorname{Auteq}D^b(X)\longrightarrow
\operatorname{GL}(H^*(X,\mathbf Q))
\right]\big/\langle[2]\rangle.
\tag{1}
\]

Thus the cohomologically invisible autoequivalence group is infinite even for a simply connected, Picard-rank-one strict Calabi–Yau threefold with torsion-free Picard group. This supplies a concrete obstruction to controlling geometric Fourier–Mukai partners by first classifying unipotent cohomological actions and then assuming their categorical lifts differ only by shifts or finitely many choices.

There is a useful conditional finiteness theorem when this kernel modulo even shifts is finite. Its proof survives a finite extra kernel, as shown below. However, (1) rules out that hypothesis for general quintics. The obstruction also defeats the weaker idea that the lift of an individual ample-tensor unipotent subgroup should be virtually nilpotent.

## The published input

Let \(G=\operatorname{Auteq}D^b(X)\), and let

\[
\rho:G\longrightarrow\operatorname{GL}(H^*(X,\mathbf Q)),
\qquad \Gamma=\rho(G).
\]

[Favero, *Reconstruction and finiteness results for Fourier–Mukai partners*, v3, Theorem 4.5](https://arxiv.org/pdf/0712.0201v3) bounds the number of projective partners by the number of conjugacy classes of maximal unipotent subgroups of \(\Gamma\), assuming

\[
\ker\rho=\langle[2]\rangle
\times\operatorname{Aut}^0(X)\ltimes\operatorname{Pic}^0(X).
\tag{2}
\]

Arithmeticity of \(\Gamma\) in a semisimple group supplies finiteness of those subgroup classes. Preservation of an integral lattice alone is not the arithmeticity hypothesis.

For strict Calabi–Yau threefolds, the two connected groups in (2) are trivial: \(\operatorname{Pic}^0(X)=0\), and contraction with a holomorphic volume form identifies \(H^0(T_X)\) with \(H^0(\Omega_X^2)=0\).

The geometric input used below is [Favero, Lemma 4.1, printed pp. 10–11](https://arxiv.org/pdf/0712.0201v3). Call a functor **standard** if it is tensoring by a line bundle, followed by an isomorphism and a shift. If an equivalence conjugates tensoring by an ample line bundle to a standard functor, that equivalence is itself standard.

## A finite-kernel extension

**Proposition 1.** Let \(X\) be smooth and projective over \(\mathbf C\). Suppose

\[
\ker\rho/\langle[2]\rangle
\quad\text{is finite}.
\tag{3}
\]

Then the number of smooth projective Fourier–Mukai partners of \(X\) is at most the number of conjugacy classes of maximal unipotent subgroups of \(\Gamma\). In particular, it is finite if that number is finite.

This is a direct extension proved here, not the stated hypothesis of Favero's theorem. The quotient in (3) is only required to be finite; its elements need not have standard representatives.

**Proof.** Write \(C=\langle[2]\rangle\), a central subgroup of \(G\). Fix a unipotent subgroup \(U\subset\Gamma\), and put

\[
E=\rho^{-1}(U),\qquad
\overline E=E/C,\qquad
K=\ker\rho/C.
\]

The centralizer \(\overline E_0=C_{\overline E}(K)\) has finite index, because conjugation on the finite group \(K\) gives a homomorphism to the finite group \(\operatorname{Aut}(K)\). Its kernel over its image in \(U\) is \(Z(K)\), central in \(\overline E_0\). A unipotent linear group is nilpotent. Thus \(\overline E_0\), a central extension of a nilpotent group, is nilpotent. Its inverse image \(E_0\subset E\) is also nilpotent, because its kernel \(C\) is central. Consequently \(E\) is virtually nilpotent.

Now take partners \(Y,Z\), with equivalences to \(D^b(X)\) and ample line bundles \(H\) and \(L\). Their transported tensor functors have unipotent cohomological actions. Suppose these actions lie in conjugate maximal unipotent subgroups. Alter one equivalence by an autoequivalence of \(X\) to put the actions in the same \(U\).

Common positive powers of the two tensor functors lie in the finite-index nilpotent subgroup \(E_0\). Transporting back to \(D^b(Y)\), they have the form

\[
A=\mu_{H^m},
\qquad
B=F\mu_{L^m}F^{-1},
\qquad
F:D^b(Z)\xrightarrow{\sim}D^b(Y).
\]

Here \(\mu\) denotes tensor multiplication. Define

\[
B_0=B,\qquad B_{j+1}=[A,B_j].
\]

Nilpotence gives \(B_c=1\) for some \(c\). Descend from \(j=c-1\). If \(B_{j+1}\) is standard, then

\[
B_jAB_j^{-1}=B_{j+1}^{-1}A
\tag{4}
\]

is standard. Favero's lemma applies to the equivalence \(B_j\), because \(H^m\) is ample, and makes \(B_j\) standard. Induction makes \(B\) standard. Applying the same lemma to \(F\) then gives \(Y\simeq Z\).

Thus each conjugacy class of maximal unipotent subgroups accounts for at most one partner isomorphism class. \(\square\)

The finite-kernel argument is independent of arithmeticity. Arithmeticity is one separate sufficient condition for finiteness of the subgroup classes. Neither hypothesis is established here for arbitrary Calabi–Yau threefolds.

## A general spherical-curve obstruction

Let \(C_1,\ldots,C_N\subset X\) be pairwise disjoint smooth rational curves with normal bundle

\[
N_{C_i/X}\simeq\mathcal O_{\mathbf P^1}(-1)^{\oplus2}.
\]

Suppose their cohomology classes in \(H^4(X,\mathbf Q)\) agree. Put

\[
S_i=\mathcal O_{C_i}(-1).
\]

The local-to-global self-Ext calculation has terms \(H^p(C_i,\wedge^qN_{C_i/X})\). Its only nonzero groups are \(\mathbf C\) in total degrees zero and three. Since \(K_X\simeq\mathcal O_X\), each \(S_i\) is a 3-spherical object.

Let \(T_i=T_{S_i}\). The spherical-twist construction gives autoequivalences, with

\[
T_i(S_i)=S_i[-2],
\qquad
T_i^H(v)=v-\langle v(S_i),v\rangle\,v(S_i).
\tag{5}
\]

The primary source is [Seidel–Thomas, *Braid group actions on derived categories of coherent sheaves*, Theorem 1.2 and equation (1.2)](https://arxiv.org/pdf/math/0001043). The pairing in (5) is the Euler–Mukai pairing.

Here

\[
v(S_i)=\operatorname{ch}(S_i)
=(0,0,[C_i],0).
\tag{6}
\]

Indeed, \(\chi(\mathcal O_{\mathbf P^1}(-1))=0\), and the Todd correction has no effect on a degree-four class on a threefold. Thus all twists in (5) have the same action on rational cohomology, including the identity action on odd cohomology.

Disjoint support gives \(\operatorname{Ext}^*(S_i,S_j)=0\) for \(i\ne j\). Hence the twists commute, and

\[
\left(\prod_i T_i^{n_i}\right)(S_j)=S_j[-2n_j].
\tag{7}
\]

Every exponent vector satisfying \(\sum_i n_i=0\) therefore gives an element of \(\ker\rho\). If its product were \([2k]\), equation (7) would force \(n_j=-k\) for every \(j\). Summing gives \(k=0\), and then every \(n_j=0\). Consequently

\[
\boxed{\quad
\mathbf Z^{N-1}\hookrightarrow\ker\rho/\langle[2]\rangle.
\quad}
\tag{8}
\]

This is a statement about actual autoequivalences, not only about formal symplectic matrices.

## The quintic realization

For completeness, both the number and the disjointness of the required curves follow from elementary incidence calculations.

Lines in \(\mathbf P^4\) are parametrized by \(\operatorname{Gr}(2,5)\), of dimension six. A quintic equation defines a section of the globally generated rank-six bundle \(\operatorname{Sym}^5S^\vee\). A general section has a reduced zero-dimensional zero locus. Its length is

\[
\int_{\operatorname{Gr}(2,5)}
c_6(\operatorname{Sym}^5S^\vee)=2875.
\tag{9}
\]

Here is the top-Chern calculation. If \(x,y\) are the Chern roots of \(S^\vee\), the relevant polynomial is

\[
\prod_{i=0}^5(ix+(5-i)y)
=25xy(4x^2+17xy+4y^2)(6x^2+13xy+6y^2).
\]

The Grassmannian integral is the coefficient of \(x^4y^3\) after multiplication by \(x-y\), namely

\[
25(269-154)=2875.
\]

At every reduced isolated line \(C\) on a smooth quintic, \(H^0(N_{C/X})=0\). Adjunction gives \(\deg N_{C/X}=-2\); splitting on \(\mathbf P^1\) then forces \(N_{C/X}=\mathcal O(-1)^{\oplus2}\).

Ordered pairs of distinct intersecting lines in \(\mathbf P^4\) form a family of dimension

\[
4+3+3=10:
\]

choose their common point and their two directions. Requiring a quintic to contain their union imposes \(6+6-1=11\) independent linear conditions. Thus the incidence of such pairs and containing quintics has dimension

\[
10+(125-11)=124,
\]

strictly less than the dimension \(125\) of the projective space of quintic equations. A general quintic contains no intersecting pair of distinct lines.

Finally, the Lefschetz theorem gives \(\pi_1(X)=0\) and \(\operatorname{Pic}(X)=\mathbf ZH\). Poincaré duality and the degree-one condition make all its line classes equal in \(H^4(X,\mathbf Q)\). A smooth quintic is strict Calabi–Yau. Applying (8) to its 2875 pairwise disjoint lines proves (1).

This example is nonfibered: a nontrivial morphism to a positive-dimensional lower-dimensional projective base would pull back an ample class to a nonzero nef class of cube zero, impossible when \(\rho(X)=1\).

## Failure even over a cyclic unipotent subgroup

Choose two of the quintic lines and put

\[
\Psi=T_1T_2^{-1}.
\]

For every \(n\ne0\), the functor \(\Psi^n\) is not standard. It fixes every skyscraper sheaf outside \(C_1\cup C_2\). A standard expression \(\mu_M f_*[s]\) would therefore have \(s=0\) and \(f=\mathrm{id}\). But tensoring by \(M\) cannot take the nonzero sheaf \(S_1\) to \(S_1[-2n]\), as required by (7).

For any ample line bundle \(H\), this implies

\[
\boxed{\quad
\langle\mu_H,\Psi\rangle
\text{ is not virtually nilpotent}.
\quad}
\tag{10}
\]

Otherwise positive powers \(\mu_{H^m}\) and \(\Psi^n\) would lie in a common nilpotent subgroup. The commutator descent in (4) would make \(\Psi^n\) standard, a contradiction.

Yet

\[
\rho\bigl(\langle\mu_H,\Psi\rangle\bigr)
=\langle\rho(\mu_H)\rangle
\]

is just a cyclic unipotent group. Thus even the categorical lift over one ample-tensor unipotent subgroup can be much more complicated than its cohomological image. Replacing (3) by virtual nilpotence of such lifts does not cover this basic strict Calabi–Yau example.

## An integral polarization invariant

There is also an exact reason that finiteness of unipotent element-conjugacy classes cannot substitute for the subgroup argument.

Let \(\Lambda=K_{\mathrm{num}}(X)\), let \(p=[\mathcal O_x]\), and let \(T_L\) denote the integral action of tensoring by a line bundle \(L\). For \(d=L^3\),

\[
\boxed{\quad
(T_L-I)^3(v)=d\,\operatorname{rk}(v)\,p.
\quad}
\tag{11}
\]

This follows from \((e^{c_1(L)}-1)^3=c_1(L)^3\) in dimension three and Riemann–Roch; the resulting equality is integral because the numerical \(K\)-group is torsion-free. The class \(p\) is primitive since \(\chi(\mathcal O_X,p)=1\), and rank is surjective since \(\operatorname{rk}(\mathcal O_X)=1\). Therefore

\[
\operatorname{im}(T_L-I)^3=d\mathbf Zp,
\qquad
\operatorname{Sat}\operatorname{im}(T_L-I)^3=\mathbf Zp.
\tag{12}
\]

The unique nonzero Smith invariant in (12) is exactly \(|L^3|\), and is preserved by integral conjugacy. Transporting an ample tensor from any Fourier–Mukai partner preserves this invariant.

Already on one fixed variety, the tensors \(L^m\) yield infinitely many element-conjugacy classes, with cubic invariants \(m^3d\). They can all belong to one maximal unipotent subgroup. Arithmetic finiteness of subgroup conjugacy classes therefore does not provide a bound on these individual cubic invariants.

## Remaining selection problem

Proposition 1 supplies a uniform categorical mechanism when both its group hypotheses hold. The quintic construction shows why a proof for all strict Calabi–Yau threefolds cannot assume a finite cohomological kernel modulo shifts, or even virtually nilpotent lifts of ample-tensor unipotent groups.

The example does not refute finiteness of geometric Fourier–Mukai partners: it produces many invisible categorical symmetries of one geometry. A general selection theorem must account for this infinite subgroup while distinguishing genuinely different geometric point systems and ample tensor functors. No bound of that kind, and no infinite sequence of distinct geometric partners, is obtained here.
