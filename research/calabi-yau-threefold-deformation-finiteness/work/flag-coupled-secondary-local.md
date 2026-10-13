# The secondary local map in the zero character

Date: 2026-10-14. Status: exact second-order global calculation at the integrated fiber \(Z_1\). Every homogeneous global lift through order two whose first-order class lies in the four-dimensional zero-character tangent space is formally locally trivial at the specified germ through that order. This is a statement about all such lifts, including lifts with other characters in their second-order coefficients. It is not an all-order nonsmoothability theorem.

## Result

Use the projective ring and point of [the complete local deformation calculation](flag-coupled-local-deformation.md). Its completed local ring is

\[
R=\mathbf Q[[z,W,E,v,X]]/(zW,E(W+vX)).
\tag{1}
\]

The preceding calculation proves that the entire homogeneous global tangent maps to zero in \(T^1_R\). That fact does not itself exclude a secondary local deformation. The new calculation proves that the secondary map also vanishes on the entire four-dimensional zero-character subspace.

More precisely, let \(V_0\subset T^1_{\mathrm{global},0}\) be the zero-character subspace for the residual character grading \((u,E,z_0,z_{18},p)\). Then:

* Every vector of \(V_0\) has a homogeneous global lift over \(\mathbf Q[\varepsilon]/(\varepsilon^3)\).
* Every such lift restricts to the constant deformation of (1), up to a formal coordinate change reducing to the identity on the central fiber.
* One simultaneous lift over \(\mathbf Q[\alpha,\beta,\gamma,\delta]/(\alpha,\beta,\gamma,\delta)^3\) is given below. Its completed local ring is the product of (1) with this Artin base.

The first-order directions outside \(V_0\), and orders three and higher even inside \(V_0\), remain uncomputed here.

## A fixed equation criterion

There is a useful simpler set of formal coordinates. Put

\[
W=A-x+\frac y2
\]

in the original homogeneous coordinates and set \(b=1\). Then

\[
(c,W,E,v,x)
\]

are formal coordinates for the central ambient five-space, and the completed central germ is exactly

\[
\mathbf Q[[c,W,E,v,x]]/(cW,E(W+vx)).
\tag{2}
\]

To compare this assertion with (1), use the inverse formulas already established in [the integrated chart](flag-coupled-integrated-chart.md):

\[
L=1+z^2vX^2,\qquad c=zL,\qquad
x=X-\frac{W+vX}{2L}.
\tag{3}
\]

The linear part of (3) is \(c=z\), \(x=X-W/2\), so this is an invertible formal change of coordinates. Moreover

\[
cW=LzW,\qquad
E(W+vx)=\left(1-\frac{v}{2L}\right)E(W+vX),
\tag{4}
\]

and both displayed factors are units.

Now let \(D\) be a local Artin \(\mathbf Q\)-algebra, and let a flat homogeneous deformation of the projective ring retain the following ideal containments:

\[
cW=0,\qquad pE=0,\qquad yE=0,
\qquad vx=pH-A+x
\quad\text{on }b=1,
\tag{5}
\]

where \(H\) may depend on the parameters and coordinates. Then

\[
E(W+vx)=E\left(pH+\frac y2\right)=0.
\tag{6}
\]

Consequently its completed local ring is the constant deformation of (2).

Here is the equality argument, which is stronger than merely finding two equations in the ideal. Let \(B_D\) be the completed local ring of the given flat family. The five functions in (2) generate the central complete local algebra; hence they generate \(B_D\) topologically over \(D\), giving a surjection

\[
Q_D:=\frac{D[[c,W,E,v,x]]}{(cW,E(W+vx))}\twoheadrightarrow B_D.
\tag{7}
\]

Its reduction to the residue field is an isomorphism by (2). Both rings are flat over \(D\): this is explicit for \(Q_D\), and follows for \(B_D\) from flatness of the family and flatness of noetherian completion. If \(K\) is the kernel, the \(\operatorname{Tor}\) sequence gives \(K/\mathfrak m_DK=0\). Since \(\mathfrak m_D\) is nilpotent, \(K=0\). Thus (7) is an isomorphism.

The same argument is an all-order sufficient criterion over a complete noetherian local base, using Nakayama's lemma for the finite kernel. What is proved below is that (5) holds for the new universal second-order lift. Its persistence in every global deformation to all orders is not asserted.

## A simultaneous quadratic lift

A single zero-character solve at \(t=1\) has

\[
\dim\operatorname{Hom}(I,R)_0^{\mathrm{char}=0}=75,
\qquad \dim\operatorname{Der}_{\mathrm{ambient}}^{\mathrm{char}=0}=71.
\]

A quotient basis consists of four representatives \(e_0,e_1,e_2,e_3\), with respectively \(2,2,32,32\) nonzero monomial corrections. The first two change the short-path apex:

\[
\begin{array}{c|cc}
&AC&AE\\\hline
e_0&vB&vC\\
e_1&dB&dC.
\end{array}
\tag{8}
\]

The full 32-term representatives are retained explicitly in [the certificate](flag-coupled-secondary-local-calculation.py); they are not the previously integrated 44-term tangent at the old fiber. The relations needed for the local calculation are particularly short. For each \(i\),

\[
e_i(cA)+\frac12e_i(cy)=0,\qquad
e_i(pE)=e_i(yE)=0,
\tag{9}
\]

as polynomial identities. Their corrections to the gamma equation are

\[
e_0(vx)=e_1(vx)=0,\qquad e_2(vx)=pT,\qquad e_3(vx)=up.
\tag{10}
\]

As in the earlier calculations, a correction adds to the right-hand side of the equation with the indicated quadratic head. Write \(J=(\alpha,\beta,\gamma,\delta)\). A simultaneous flat lift modulo \(J^3\) has tail

\[
\operatorname{tail}_0+
\alpha e_0+\beta e_1+\gamma e_2+\delta e_3
+\gamma^2h_{22}+\gamma\delta h_{23}+\delta^2h_{33}.
\tag{11}
\]

All other square and mixed coefficients are zero. The nonzero second-order corrections are:

| Head | \(h_{22}\) | \(h_{23}\) | \(h_{33}\) |
| --- | --- | --- | --- |
| \(cA\) | \(-vT\) | \(-2T^2+v^2-vb\) | \((v/2-u)T\) |
| \(cy\) | \(2vT\) | \(4T^2-2v^2+2vb\) | \((2u-v)T\) |
| \(ac\) | \(-v^2\) | \(-vT\) | \(0\) |
| \(uA\) | \(-pT\) | \(-up\) | \(0\) |
| \(Aq\) | \(0\) | \(-vd\) | \(-(d+v)T\) |
| \(yq\) | \(0\) | \(2vd\) | \(2(d+v)T\) |

In particular, every second-order coefficient preserves (9), and none changes \(vx\). The actual equations of (11), on \(b=1\), therefore contain

\[
cW=pE=yE=0,\qquad
vx=p\left[\left(\frac12+\gamma\right)T+\delta u\right]-A+x.
\tag{12}
\]

The criterion (5) now proves local triviality of the entire four-parameter second-order family.

The computation imposed all global syzygies in the one required character. The two nontrivial pure directions had respectively 79 and 90 quadratic remainder entries before correction; their corrections have 4 and 8 monomial terms. The mixed sum \(e_2+e_3\) had 311 entries and a 20-term correction. Subtracting its two pure corrections gives the 10 monomial terms of \(h_{23}\). Every pair containing \(e_0\) or \(e_1\) requires no new mixed companion.

Flatness follows from the same standard-monomial reduction used in the preceding global calculations. All four pure lifts and all six sums of two basis directions have zero critical remainder through order two. The coefficient of each quadratic remainder in a general first-order vector is a quadratic form in its four coefficients. The four square tests and six pair tests therefore prove that every coefficient of that form vanishes. This certifies (11) over the full base \(\mathbf Q[\alpha,\beta,\gamma,\delta]/J^3\), rather than only on finitely many one-parameter restrictions.

## Why every companion has the same local result

Fix a homogeneous global first-order deformation and two flat second-order lifts of it. Their difference in order \(\varepsilon^2\) is a homogeneous global ideal homomorphism

\[
\phi\in\operatorname{Hom}(I,R)_0.
\tag{13}
\]

This can be checked directly by subtracting the lifted syzygies: all lower-order terms cancel, leaving exactly the linear central compatibility equation for \(\phi\). Equivalently it is the usual torsor description of lift differences in [the cotangent deformation theorem](https://stacks.math.columbia.edu/tag/08SM).

After the same first-order local trivialization, the difference between their local second-order classes is the restriction of \(\phi\) in \(T^1_R\). The full-module calculation proves that this restriction is zero, for every character of \(\phi\). Thus the local outcome is independent of the second-order global companion. Since (11) supplies one locally trivial lift of each vector in \(V_0\), all other global second-order lifts of that vector are locally trivial as well.

Changing the first-order local trivialization does not introduce an ambiguity here. In characteristic zero, an automorphism of the constant deformation that is the identity modulo \(\varepsilon\) is \(1+\varepsilon D\), for a derivation \(D\) of the central algebra. It extends through order two as \(\exp(\varepsilon D)\). Thus either trivialization gives the same vanishing conclusion.

This also gives a useful higher-order reduction. Whenever a fixed global \((n-1)\)-jet is locally trivial and admits a global \(n\)-jet lift, changing only its highest-order global companion changes the local \(n\)-th class by the same central restriction map. That map is zero here. One must still calculate the class forced by the lower global jet; the tangent theorem removes the freedom to repair it using a different highest-order companion. The new calculation establishes that this forced class is zero for \(n=2\) on \(V_0\).

## Certificate

The retained [Python certificate](flag-coupled-secondary-local-calculation.py) contains the four exact first-order representatives and all three nonzero quadratic companion vectors. It reconstructs the integrated \(t=1\) equations from the retained closed-family source, checks the four square and six pair reductions, and checks the polynomial identities (9) and (12). It does not repeat the 343-character calculation or the known all-order family certificate.

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-secondary-local-calculation.py
```

The successful exploration computed the single-character basis and each required lift, then verified the unchanged local-equation identities. The portable script records those same representatives and companions for independent reproduction; the earlier full-character and Macaulay2 checks were not rerun.

## Twenty-sixth continuation

The [exact nonzero-character slice](flag-coupled-alpha-slice.md) adds a restricted all-order result: its three tangent parameters satisfy one quadratic relation and both resulting parameter planes retain the constant completed germ. Its exhaustive scope requires an equivariant base generated in the specified opposite character; unrestricted mixed-character paths remain open.
