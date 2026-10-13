# Integral character on the isotrivial surface complement

## Result

The topology of the surviving order-two isotrivial strong surface does not force its integral fiber-holonomy character to vanish. After both \(I_0^*\) fibers enter the cofactor divisor, every integral character of the elliptic fiber lattice extends to a sign-twisted character of the surface complement. For a distinguished multiple fiber of multiplicity \(r\), prescribing the geometric strong meridian to have value one imposes exactly one congruence. That congruence has nonzero solutions for every \(r\).

In fact, the resulting fundamental-group representations can take values in an actual divergent reversible saddle-node holonomy group. Thus the fundamental group, the multiplicity of the distinguished fiber, and the local relations at the two \(I_0^*\) fibers do not by themselves exclude the divergent branch in [Riccati reduction at order-two elliptic monodromy](order-two-riccati-holonomy.md).

This is a precise limitation of the topological approach, not a construction of a projective Calabi–Yau foliation. Extending such a representation across the cofactor divisor with the required foliation and normal bundle remains a separate geometric problem.

## Complement group

Retain the smooth relatively minimal rational surface and notation of [Boundary cost for isotrivial fiber holonomy](isotrivial-holonomy-boundary.md). Thus \(f:A\to\mathbf P^1\) has two \(I_0^*\) fibers \(Z_1,Z_2\), a distinguished smooth fiber divisor \(rC_s\), and

\[
G=C_s+f^*D,
\qquad \deg D=b\ge2,
\qquad Z_1+Z_2\le f^*D.
\tag{1}
\]

Let \(P\subset\mathbf P^1\) consist of the distinguished parameter and \(\operatorname{Supp}D\), and put

\[
B=\mathbf P^1\setminus P,
\qquad A^\circ=A\setminus\operatorname{Supp}G=f^{-1}(B).
\tag{2}
\]

If \(\ell=|P|\), then \(\ell\ge3\). The map \(A^\circ\to B\) is a smooth proper genus-one fibration. Its homotopy sequence, using \(\pi_2(B)=0\), gives

\[
1\longrightarrow\Lambda\simeq\mathbf Z^2
\longrightarrow\Gamma:=\pi_1(A^\circ)
\longrightarrow\Pi:=\pi_1(B)\simeq F_{\ell-1}
\longrightarrow1.
\tag{3}
\]

Since \(\Pi\) is free, choosing lifts of free generators splits (3). The conjugation action on \(\Lambda\) is the homological monodromy, so

\[
\Gamma\simeq\Lambda\rtimes_\varepsilon\Pi,
\qquad
\varepsilon:\Pi\longrightarrow\{1,-1\},
\tag{4}
\]

where \(\varepsilon=-1\) around each \(I_0^*\) parameter and \(\varepsilon=1\) around every other puncture. No algebraic section of the pencil is asserted: (4) is a splitting of its fundamental group. A genus-one torsor creates no additional extension relation over a graph.

Only the support of \(D\) enters (3); increasing a cofactor multiplicity while fixing that support does not change \(\Gamma\). In particular, when \(b=2\), the base is already a three-punctured sphere with free fundamental group of rank two.

## Character extension

A sign-twisted integral character is a map \(\chi:\Gamma\to\mathbf Z\) satisfying

\[
\chi(gh)=\chi(g)+\varepsilon(g)\chi(h),
\tag{5}
\]

where \(\varepsilon\) is pulled back from \(\Pi\). Its restriction to \(\Lambda\) is an ordinary additive character

\[
n:\Lambda\longrightarrow\mathbf Z.
\]

Conversely, every such \(n\) extends. Choose arbitrary integers on free generators of \(\Pi\) and extend them uniquely to a crossed homomorphism \(c:\Pi\to\mathbf Z_\varepsilon\). In the splitting (4), set

\[
\chi(v,\gamma)=n(v)+c(\gamma).
\tag{6}
\]

The semidirect-product law and \(n(\varepsilon(\gamma)v)=\varepsilon(\gamma)n(v)\) verify (5). Thus there is no further invariance obstruction: the two minus signs, one on the lattice and one on the target, agree.

Equivalently, (6) gives a representation

\[
(\chi,\varepsilon):\Gamma\longrightarrow
\mathbf Z\rtimes\{1,-1\}=D_\infty.
\tag{7}
\]

The relation among all puncture loops is already accounted for by choosing a free basis. Since there are two \(I_0^*\) punctures, one may omit one of them and include the distinguished puncture loop in that basis.

## Multiple-fiber meridian

The geometric meridian \(\mu_s\) around the reduced curve \(C_s\) differs from a single lifted base loop when \(r>1\). This is the only additional datum needed to normalize (7).

The local isotrivial model is

\[
U=(E\times\Delta_z)/\langle T\rangle,
\qquad
T(p,z)=(p+u/r,\zeta_r z),
\qquad E=\mathbf C/\Lambda,
\tag{8}
\]

where \(u\in\Lambda\) has exact order \(r\) modulo \(r\Lambda\). The quotient fibration has base coordinate \(t=z^r\). The general local multiple-fiber construction is recalled in [Lee–Parker, proof of Proposition 6.5, p. 499](https://users.math.msu.edu/users/parker/leeparkerstructurethmjdg.pdf#page=17); here isotriviality makes its smooth covering family constant. The local translation quotient is also part of [Seo, §2](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.721.pdf#page=4).

On the universal cover of \(E\times\Delta_z^*\), use \(z=e^w\). A lift of one positive base loop acts by

\[
T(p,w)=(p+u/r,w+2\pi i/r),
\]

whereas the positive geometric normal meridian is

\[
\mu_s(p,w)=(p,w+2\pi i).
\]

Writing \(\lambda_u\) for the fiber-lattice translation by \(u\), one obtains the exact relation

\[
T^r=\lambda_u\mu_s,
\qquad
\boxed{\mu_s=T^r\lambda_{-u}.}
\tag{9}
\]

Choose the splitting (4) so its distinguished generator lifts to this \(T\). Its sign is positive. Therefore, with \(q=\chi(T)\),

\[
\boxed{\chi(\mu_s)=rq-n(u).}
\tag{10}
\]

The integer \(q\) is freely selectable globally. For a fixed \(n\), the possible geometric-meridian values are exactly

\[
-n(u)+r\mathbf Z.
\tag{11}
\]

Consequently prescribing \(\chi(\mu_s)=1\) is possible precisely when

\[
n(u)\equiv-1\pmod r.
\tag{12}
\]

Changing the lift \(T\) changes \(u\) by an element of \(r\Lambda\), so this criterion is independent of that choice. Prescribing merely a nonzero meridian imposes no obstruction for any fixed \(n\), since at most one choice of \(q\) in (10) makes the value zero.

There always exist nonzero \(n\) satisfying (12). Writing \(u=(u_1,u_2)\), its exact order modulo \(r\Lambda\) is equivalent to

\[
\gcd(r,u_1,u_2)=1.
\tag{13}
\]

Bezout's identity supplies integers \(q,n_1,n_2\) with \(rq-n_1u_1-n_2u_2=1\). For \(r>1\), the resulting character \(n(v_1,v_2)=n_1v_1+n_2v_2\) is necessarily nonzero. For \(r=1\), choose any nonzero \(n\) and then choose \(q\) using (10). Thus every distinguished-fiber multiplicity admits a nonzero fiber character and a normalized strong meridian simultaneously.

This congruence is exact for the integral target (7). The full virtually cyclic holonomy group in the divergent branch can have additional finite rotations; no assertion is made that every such group has an integral character normalized in this way. The explicitly realized subclass already suffices to disprove a general topological exclusion.

## Singular-fiber meridian

The local \(I_0^*\) quotient is \((E\times\Delta_z)/((p,z)\mapsto(-p,-z))\), followed by resolution of its four \(A_1\) singularities; see [Seo, §2 and Table 1](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.721.pdf#page=4). On the complement of the entire fiber, its group has a generator \(T_i\) with

\[
T_i\lambda_vT_i^{-1}=\lambda_{-v}.
\tag{14}
\]

In compatible local choices, the meridian of the doubled central component is \(T_i^2\). The four outer-component meridians are represented by \(\lambda_aT_i\), with \(a\) running through the four classes in \(\Lambda/2\Lambda\); the representatives are understood up to the choices of paths and conjugation.

These statements can be seen directly in the quotient. At a generic central point, one turn of \(z\) projects to two turns of the base \(z^2\), giving \(T_i^2\). Near the fixed point \(p=a/2\), write \(p=a/2+x\). The involution is \((x,z)\mapsto(-x,-z)\). In a resolution chart set \(x=s,z=sv\), then pass to \(e=s^2\). The exceptional component is \(e=0\), and a meridian in \(e\) lifts to \((x,z)\mapsto(-x,-z)\), which is \(\lambda_aT_i\) in the global fiber coordinate.

Under (7), each \(T_i\) and \(\lambda_aT_i\) has negative sign and is a reflection. Thus the central meridian has identity image and every outer meridian has image of order two. All local singular-fiber relations are compatible with the nonzero fiber character.

There is a related restriction for the full divergent holonomy group. Let \(V\) be its residue-zero formal generator, vanishing to order \(k+1\). Every negative-sign element \(h\) satisfies \(h_*V=-V\). In a formal coordinate \(Q=-1/(kz^k)\), this gives \(Q\circ h=-Q+c\), hence \(Q\circ h^2=Q\). It follows that

\[
h^{2k}=\mathrm{id}.
\tag{15}
\]

Therefore outer \(I_0^*\) meridians have finite holonomy of order dividing \(2k\), and central meridians have order dividing \(k\), under the common-generator hypotheses. This does not make the strong meridian finite: a product of two finite reversers can be a nontrivial parabolic element, as in \(D_\infty\).

## Divergent germ realization

Let \(h_s\) be the actual strong saddle-node holonomy constructed in [the nontrivial reversible modulus example](order-two-riccati-holonomy.md#nontrivial-reversible-modulus), and let \(R(z)=-z\) be its analytic reverser. That construction gives

\[
R^2=\mathrm{id},
\qquad Rh_sR^{-1}=h_s^{-1},
\qquad \log h_s\text{ divergent}.
\tag{16}
\]

Choose \(n,q\) satisfying (12), and extend them by (6). Compose (7) with the faithful representation

\[
(m,1)\longmapsto h_s^m,
\qquad
(m,-1)\longmapsto h_s^mR.
\tag{17}
\]

The resulting representation of the actual surface-complement group satisfies

\[
\rho(v)=h_s^{n(v)},
\qquad
\rho(\mu_s)=h_s,
\tag{18}
\]

with nontrivial fiber image and divergent strong generator. It automatically respects the local \(I_0^*\) meridian relations just computed. This construction works already for the minimal boundary support \(C_s\cup Z_1\cup Z_2\), and for every \(r\).

No foliation realizing (18) across the compact boundary is constructed here. In particular, the finite central and outer meridian images must still be compatible with the singularities, cofactor multiplicities, global normal bundle, and Calabi–Yau volume. The remaining obstruction must use such analytic or algebraic compatibility; the integral character and the surface-complement fundamental group alone allow the divergent branch.
