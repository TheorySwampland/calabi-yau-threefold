# A rigid hyperquotient with a smooth crepant resolution

Date: 2026-10-27. Status: an explicit local family, with a crepant chart construction and an exact symmetric-square defect calculation. Independent mathematical review remains pending. This gives a counterexample to a proposed intermediate quotient criterion, not to the global Calabi–Yau finiteness statement and not to the conjectural criterion using every cotangent Schur module.

The [crepant-model rigidity theorem](general-crepant-partial-extraction.md#result) turns MCM reflexive cotangent into rigidity of every smooth projective crepant resolution. The next possible shortcut would be to infer quotient singularities from that rigidity and the existence of such a resolution. The family below rules out this shortcut. Its first cotangent defect vanishes, its smooth crepant resolution has arbitrarily many exceptional primes, and its next symmetric defect is exactly three.

## Result

Fix an odd integer \(k\geq3\), put \(N=k+2\), and define

\[
Z_k=\{x_1^2+x_2^2+x_3^2+w^k=0\}\subset\mathbf C^4,
\qquad
X_k=Z_k/\mu_N,
\tag{RH1}
\]

where

\[
\zeta\cdot(x_1,x_2,x_3,w)
=(\zeta^k x_1,\zeta^k x_2,\zeta^k x_3,\zeta^2w).
\tag{RH2}
\]

Then the germ at the origin has the following properties.

* \(X_k\) is an isolated Gorenstein canonical threefold singularity. The cover \(Z_k\to X_k\) is finite and étale away from the origin, of degree \(k+2\).
* \(X_k\) is infinitesimally rigid and its reflexive cotangent module is MCM:
    \[
    T^1_{X_k}=0,
    \qquad d_{1,0}(X_k)=0.
    \tag{RH3}
    \]
* \(X_k\) is not a quotient of a smooth threefold germ by a finite group.
* There is a smooth projective crepant resolution \(Y_k\to X_k\). Its reduced exceptional fiber is an SNC chain
    \[
    \mathbf P^2\;\text{—}\;\mathbb F_6\;\text{—}\;\mathbb F_8
    \;\text{—}\;\cdots\;\text{—}\;\mathbb F_{2k+2},
    \tag{RH4}
    \]
    with \(k\) irreducible components. The curve on the plane is a smooth conic. The [crepant-model theorem](general-crepant-partial-extraction.md#result) consequently gives \(H^1(Y_k,T_{Y_k})=0\).
* The next symmetric cotangent module already detects the nonquotient germ:
    \[
    \boxed{
    d_{2,0}(X_k)
    =\ell\operatorname{Ext}^1_{\mathcal O_{X_k}}
    \bigl(\operatorname{Sym}^{[2]}\Omega_{X_k}^{[1]},\mathcal O_{X_k}\bigr)
    =3.
    }
    \tag{RH5}
    \]
* The hypersurface cover \(Z_k\) has no smooth projective crepant resolution. Thus existence of a smooth projective crepant resolution need not ascend through a finite cover that is étale on the puncture. MCM cotangent does not ascend through this cover either.

These are local germs. No projective Calabi–Yau compactification satisfying the original global hypotheses is constructed here.

## Canonical quotient and universal cover

Write \(F=x_1^2+x_2^2+x_3^2+w^k\). The hypersurface \(Z_k\) is smooth away from the origin and is an isolated cDV threefold singularity: a general surface section has a nondegenerate quadratic term and hence type \(A_1\). In particular it is Gorenstein terminal by [Reid, Main Theorem 0.6(I)](https://scispace.com/pdf/minimal-models-of-canonical-3-folds-3ae4q7zekq.pdf#page=4). The cDV designation here refers to the general section; it is not being called a \(cA_{k-1}\) germ.

Since \(k\) and \(N\) are odd and \(\gcd(k,N)=\gcd(2,N)=1\), all four weights in (RH2) are units modulo \(N\). No nonidentity group element fixes a nonzero point. Thus the quotient map is étale on the punctured hypersurface and \(X_k\) is isolated.

The equation has character \(2k\). Its residue volume form has character

\[
3k+2-2k=k+2=N\equiv0\pmod N.
\tag{RH6}
\]

The quotient is klt, and its descended reflexive canonical sheaf is trivial. Since klt singularities are Cohen–Macaulay, this makes \(X_k\) Gorenstein; integrality of discrepancies then makes it canonical. Alternatively, the explicit crepant model below, whose only singularities are products of Du Val surface singularities with a smooth curve, gives the canonical assertion directly.

The link of an isolated hypersurface of complex dimension three is simply connected. This is [Milnor, Theorem 5.2](https://djvu.online/file/kCFrJq27uCPRi). Hence

\[
\pi_1(Z_k\setminus\{0\})=1,
\qquad
\pi_1(X_k\setminus\{0\})\simeq\mu_N.
\tag{RH7}
\]

The existing finite map \(Z_k\to X_k\) therefore completes the universal cover of the puncture. If \(X_k\) were a smooth quotient, its universal punctured cover would complete to a smooth threefold germ. Uniqueness of normalization in the corresponding finite function-field extension would identify that completion with \(Z_k\). This is impossible because \(Z_k\) is singular.

There is also a useful distinction between the cover and the quotient. After a linear change of the first two coordinates, the cover has equation

\[
uv+x_3^2+w^k=0.
\tag{RH8}
\]

The plane power series \(x_3^2+w^k\) is irreducible because \(k\) is odd. The complete local ring is factorial by [Iyama–Wemyss, Proposition 5.1](https://www.pure.ed.ac.uk/ws/portalfiles/portal/16949950/Singular_derived_categories_of_Q_factorial_terminalizations_and_maximal_modification_algebras.pdf#page=20). That proposition also excludes any nontrivial projective crepant modification. Equivalently, terminality would make a crepant resolution small, while factoriality excludes a projective small resolution. This is the source of the last assertion in the result.

## First cotangent defect

We keep the characters in the hypersurface presentation. Let

\[
A=\mathbf C\{x_1,x_2,x_3,w\}/(F),
\qquad
V=\chi_k^{\oplus3}\oplus\chi_2,
\qquad d=2k,
\tag{RH9}
\]

where \(\chi_a(\zeta)=\zeta^a\). The module of Kähler differentials has an equivariant resolution

\[
0\longrightarrow A\otimes\chi_d
\xrightarrow{\,dF\,}A\otimes V
\longrightarrow\Omega_A^1\longrightarrow0.
\tag{RH10}
\]

The first map is injective because \(A\) is a domain. The cokernel has depth at least two and is free off the origin. It has no torsion supported at the origin, so it is reflexive. Thus \(\Omega_A^1=\Omega_A^{[1]}\).

Dualizing (RH10) gives

\[
T^1_{Z_k}
\simeq\operatorname{Ext}^1_A(\Omega_A^{[1]},A)
\simeq\frac{\mathbf C\{w\}}{(w^{k-1})}\otimes\chi_{-2k}.
\tag{RH11}
\]

The basis element \(w^a\), for \(0\leq a\leq k-2\), has character \(2a-2k\). Invariance would require

\[
2(a-k)\equiv0\pmod{k+2}.
\tag{RH12}
\]

As \(2\) is invertible modulo \(N\), this would require \(a\equiv k\pmod N\), which is outside the stated range. Hence \((T^1_{Z_k})^{\mu_N}=0\).

For completeness, this invariant calculation computes the actual deformation space of \(X_k\), not merely deformations with a chosen presentation. Let \(U_Z\) and \(U_X\) denote the two punctures. For a three-dimensional isolated Cohen–Macaulay germ, restriction identifies its first deformation space with \(H^1(U,T_U)\). The finite étale map of punctures and exactness of invariants give

\[
T^1_{X_k}
\simeq H^1(U_X,T_{U_X})
\simeq H^1(U_Z,T_{U_Z})^{\mu_N}
\simeq(T^1_{Z_k})^{\mu_N}
=0.
\tag{RH13}
\]

One can equally apply this restriction statement to the reflexive cotangent module and its dual: on a three-dimensional Gorenstein isolated germ,

\[
\operatorname{Ext}^1_R(E,R)\simeq H^1(U,E^*|_U)
\tag{RH14}
\]

for a reflexive module \(E\) that is locally free off the origin. Local duality identifies vanishing of this group with depth three. Applied to \(E=\Omega_{X_k}^{[1]}\), it proves (RH3). Applied upstairs, (RH11) shows that \(\Omega_{Z_k}^{[1]}\) has defect \(k-1\), so the cotangent MCM property does not ascend through this cover.

## Crepant weighted extraction

View the ambient quotient as the affine toric variety with lattice

\[
\Lambda=\mathbf Z^4+\mathbf Z\frac{(k,k,k,2)}{N}.
\tag{RH15}
\]

Subdivide its positive orthant along the primitive ray

\[
v=\frac{(k,k,k,2)}N.
\tag{RH16}
\]

The vector is primitive because \(\gcd(k,2)=1\). This is a projective weighted blowup of the quotient. Let \(\widetilde X_k\) be the strict transform of \(X_k\). The equation is weighted homogeneous of weight \(2k/N\), so adjunction gives discrepancy

\[
\left(\frac{3k+2}{N}-1\right)-\frac{2k}{N}=0.
\tag{RH17}
\]

Thus \(\widetilde X_k\to X_k\) is crepant. The following charts also check normality and all remaining singularities.

Start with the \(x_1\)-chart on the weighted blowup of the cover, using

\[
x_1=s^k,\quad x_2=s^ky_2,\quad x_3=s^ky_3,\quad w=s^2z.
\tag{RH18}
\]

The strict transform equation is

\[
1+y_2^2+y_3^2+z^k=0.
\tag{RH19}
\]

The original \(\mu_N\) acts by \(s\mapsto\zeta s\), leaving \(y_2,y_3,z\) fixed. Passing to \(u=s^N\), the remaining weighted-chart group is \(\mu_k\), acting by

\[
(u,y_2,y_3,z)\longmapsto
(\epsilon^N u,y_2,y_3,\epsilon^{-2}z)
=(\epsilon^2u,y_2,y_3,\epsilon^{-2}z).
\tag{RH20}
\]

The hypersurface (RH19) is smooth. The only fixed locus is \(u=z=0\). Near that locus a coordinate along the curve can be used in place of one of \(y_2,y_3\); the quotient is therefore

\[
\bigl(\mathbf C^2/\mu_k(1,-1)\bigr)\times\mathbf C.
\tag{RH21}
\]

The \(x_2\)- and \(x_3\)-charts have the same description. In the \(w\)-chart put \(w=s^2\), \(x_i=s^ky_i\), and again \(u=s^N\). The strict transform is \(y_1^2+y_2^2+y_3^2+1=0\), modulo

\[
(u,y_1,y_2,y_3)\longmapsto(-u,-y_1,-y_2,-y_3).
\tag{RH22}
\]

This action is free, since the three \(y_i\) cannot all vanish. This chart is smooth.

The coarse exceptional surface is

\[
D_k=\{x_1^2+x_2^2+x_3^2+w^k=0\}
\subset\mathbf P(k,k,k,2).
\tag{RH23}
\]

Forgetting \(w\) identifies it with \(\mathbf P^2\). Indeed, the \(x_i\) cannot all vanish; on an \(x_i\)-chart the invariants replace \(z\) by \(z^k\), and (RH19) then eliminates \(z^k\). Globally the singular locus of the threefold \(\widetilde X_k\) is the smooth conic

\[
C=\{x_1^2+x_2^2+x_3^2=0\}\subset D_k\simeq\mathbf P^2.
\tag{RH24}
\]

It has constant transversal type \(A_{k-1}\). The two transversal branches are distinguished by the exceptional divisor \(D_k\), so there is no monodromy reversing the \(A_{k-1}\) chain.

Resolve this curve by successively blowing up the reduced singular locus. Transversally these are the usual point blowups of \(ab=c^k\), which give the minimal Du Val resolution. Each step is projective and crepant. There are \(k-1\) exceptional ruled surfaces over \(C\), and the marked branch prevents their permutation. The result is a smooth projective crepant resolution \(Y_k\to X_k\). Its exceptional components form a chain, with no triple point. The strict transform of \(D_k\) remains \(\mathbf P^2\), since the induced modification of that smooth surface is along a Cartier curve.

The Hirzebruch indices in (RH4) can now be read without a formal-neighborhood classification. The first double curve is a conic in \(\mathbf P^2\), so its self-intersection is four. For a double curve \(C_i\simeq\mathbf P^1\) in a smooth crepant threefold,

\[
(C_i^2)_{E_i}+(C_i^2)_{E_{i+1}}=-2.
\tag{RH25}
\]

The first ruled surface therefore has a section of square \(-6\), and is \(\mathbb F_6\). Its other attaching section is disjoint and has square \(+6\). The next surface is consequently \(\mathbb F_8\), and induction gives the full chain (RH4). Every new surface is a smooth \(\mathbf P^1\)-bundle over the conic because the transversal type is constant; no singular fiber is being suppressed in this description.

## Symmetric-square presentation

The symmetric algebra of (RH10) is the polynomial algebra on \(V\) modulo the one linear relation \(dF\). Since \(A\) is a domain, multiplication by that nonzero linear polynomial is injective. Its degree-two piece is therefore an exact sequence

\[
0\longrightarrow A\otimes\chi_d\otimes V
\xrightarrow{\,dF\,}A\otimes\operatorname{Sym}^2V
\longrightarrow\operatorname{Sym}^2\Omega_A^1\longrightarrow0.
\tag{RH26}
\]

As before, the cokernel has depth at least two and is free off the origin. It is torsion-free and reflexive. Thus the ordinary and reflexive symmetric squares agree on \(Z_k\).

Let

\[
Q=\operatorname{Ext}^1_A(\operatorname{Sym}^{[2]}\Omega_A^{[1]},A),
\qquad s=w^{k-1}.
\tag{RH27}
\]

Dualizing (RH26), and rescaling the four generators to absorb the nonzero gradient constants \(2,2,2,k\), presents \(Q\) by generators \(e_1,e_2,e_3,e_4\) and relations

\[
\begin{aligned}
x_ie_i&=0 &&(1\leq i\leq3),\\
x_ie_j+x_je_i&=0 &&(1\leq i<j\leq3),\\
se_4&=0,\\
x_ie_4+se_i&=0 &&(1\leq i\leq3).
\end{aligned}
\tag{RH28}
\]

Their characters are

\[
\operatorname{wt}(e_i)=-3k\quad(i\leq3),
\qquad
\operatorname{wt}(e_4)=-2k-2.
\tag{RH29}
\]

Put \(a_{ij}=x_ie_j=-x_je_i\) for \(1\leq i<j\leq3\). Repeatedly applying the skew relation in (RH28) shows that every product \(x_ix_j\) kills each of \(e_1,e_2,e_3\): moving indices around changes its sign while leaving the product unchanged. The same conclusion holds for \(e_4\), since \(x_ix_je_4=-s x_ie_j\) is symmetric in \(i,j\), whereas \(x_ie_j\) is skew. Consequently

\[
x_ix_jQ=0,\qquad
w^ke_i=0,\qquad
sa_{ij}=0.
\tag{RH30}
\]

The middle relation uses the hypersurface equation. A spanning set is

\[
\begin{array}{ll}
w^ae_i,&1\leq i\leq3,\quad0\leq a\leq k-1,\\
w^ae_4,&0\leq a\leq k-2,\\
w^aa_{ij},&1\leq i<j\leq3,\quad0\leq a\leq k-2.
\end{array}
\tag{RH31}
\]

This set is also linearly independent. To check that assertion construct a vector space with precisely the displayed basis. Let \(w\) shift each row until its displayed endpoint, and let

\[
x_ie_j=a_{ij},\qquad
x_ie_i=0,\qquad
x_ie_4=-w^{k-1}e_i,\qquad
x_ia_{jl}=0,
\tag{RH32}
\]

with the skew convention for \(a_{ij}\), extending all actions by commutation with \(w\). These operators commute, satisfy \(F=0\), and satisfy every relation (RH28). They therefore define a quotient representation of the presented module in which the spanning set remains a basis. In particular

\[
\dim_{\mathbf C}Q=3k+(k-1)+3(k-1)=7k-4.
\tag{RH33}
\]

The characters of the three rows of (RH31), reduced modulo \(N=k+2\), are respectively

\[
2a+6,\qquad2a+2,\qquad2a+4.
\tag{RH34}
\]

Only the first row contains invariant elements: it has exactly

\[
w^{k-1}e_1,\quad w^{k-1}e_2,\quad w^{k-1}e_3.
\tag{RH35}
\]

The ranges in (RH31) exclude the required exponents for the other two rows. Thus \(\dim Q^{\mu_N}=3\).

Finally apply (RH14) to the symmetric-square module. Its restriction pulls back through the finite étale puncture cover to the corresponding bundle upstairs. Cohomology and invariants commute, so

\[
\begin{aligned}
\operatorname{Ext}^1_{\mathcal O_{X_k}}
\bigl(\operatorname{Sym}^{[2]}\Omega_{X_k}^{[1]},\mathcal O_{X_k}\bigr)
&\simeq
\operatorname{Ext}^1_A
\bigl(\operatorname{Sym}^{[2]}\Omega_A^{[1]},A\bigr)^{\mu_N}\\
&=Q^{\mu_N}\simeq\mathbf C^3.
\end{aligned}
\tag{RH36}
\]

This proves the exact defect (RH5). The canonical generator is invariant by (RH6), so the same calculation may be expressed using equivariant local duality without a hidden canonical-character twist.

## Topology and remaining criterion

The integral incidence lattice of the chain (RH4) is primitive. Indeed, use the negative section as one basis element in the second homology of each Hirzebruch surface. In the incidence matrix, the rows of these negative sections form a triangular square minor with diagonal entries \(-1\). Thus the torsion group \(T\) in the [exceptional topology calculation](general-cotangent-exceptional-rigidity.md#integral-incidence-calculation) vanishes. That calculation gives

\[
H_2(\operatorname{Link}(X_k),\mathbf Z)=0,
\qquad
H_1(\operatorname{Link}(X_k),\mathbf Z)=\mathbf Z/(k+2).
\tag{RH37}
\]

Therefore neither rational link cohomology nor this integral middle-link vanishing distinguishes these germs from possible smooth quotients. The nonquotient obstruction is already visible in the analytic completion of the universal punctured cover.

The family gives a definite boundary for the previous geometric route:

\[
\boxed{
\Omega_X^{[1]}\text{ MCM}
\; +\;
\text{smooth projective crepant resolution}
\;\not\Longrightarrow\;
X\text{ is a smooth quotient}.
}
\tag{RH38}
\]

Even adding rigidity of that smooth resolution does not repair the implication. The exceptional chain can grow without bound, while (RH3), (RH37), and \(H^1(Y_k,T_{Y_k})=0\) continue to hold. Counting abstract deformations of its Hirzebruch components cannot contradict these facts: those deformations can be obstructed in the actual crepant neighborhood.

The all-Schur question remains intact. These examples fail it at the first symmetric square, by a uniform nonzero defect. The [finite hypersurface detector](general-cotangent-hypersurface-detector.md#result) now proves that every singular isolated finite hypersurface cover produces some symmetric defect, in degree at most the cover degree. The general problem still requires that extra tensor information, or an equivalent connection or differential-operator condition, beyond rigidity, punctured Picard torsion, or the existence of a smooth crepant model. The [spinor-depth calculation](general-cotangent-spinor-depth.md) and [leaf-pole calculation](general-crepant-leaf-transport.md) record two further attempts to use that additional structure.
