# Isolated foliation defect

## Result and scope

There is no uniform local bound for the zero-dimensional defect of a canonical nondicritical codimension-one foliation on a smooth threefold. The stronger class of terminal foliation singularities already contains

\[
\mathcal F_q=\ker(df_q),\qquad
f_q=x^2+y^2+z^{q+1},\qquad q\ge1,
\]

with

\[
\lambda_0=\mu(f_q)=\tau(f_q)=q.
\tag{1}
\]

These examples have index one and the defining one-form has multiplicity one.

There is also a global limitation to an argument based only on the presence of isolated points. On one fixed smooth simply connected quintic Calabi–Yau threefold, canonical nondicritical logarithmic foliations can have arbitrarily many isolated Morse points and no nonconstant meromorphic first integral, while a fixed ample class \(H\) satisfies \(c_2(X)H=50\).

The global examples have ample normal bundle \(N_{\mathcal F}=mH\), hence numerical dimension three and abundance. They do not satisfy the residual assumptions

\[
N_{\mathcal F}=K_{\mathcal F}=kD,\quad
\nu(D)=1,\quad c_2(X)D=0,\quad \kappa(D)=-\infty.
\]

Thus neither result supplies a counterexample in that residual class. They identify which hypotheses any successful bound must use.

## Local terminal example

The decisive primary statement is [Spicer–Svaldi, Proposition 5.19, p. 4008](https://ems.press/content/serial-article-files/32764?nt=1), in *Local and global applications of the Minimal Model Program for co-rank 1 foliations on threefolds*, JEMS 24 (2022), 3969–4025. Its list includes the \(A_q\) equation with arbitrary \(q\), and its converse states that the foliation given by the smoothing parameter is terminal when the ambient threefold has at most an isolated singularity.

Apply that converse to

\[
Y_q=\{x^2+y^2+z^{q+1}-t=0\}\subset\mathbf C^4,
\qquad
\mathcal G_q=\ker(dt|_{Y_q}).
\]

The graph \(Y_q\) is smooth and isomorphic to \(\mathbf C^3\), and \(\mathcal G_q\) becomes \(\mathcal F_q\). Therefore \(\mathcal F_q\) is terminal, in particular canonical. It is nondicritical: for any exceptional divisor over the origin, the pulled-back first integral is constant on that divisor, and its saturated differential makes the divisor invariant.

The singular ideal is

\[
J(df_q)=(2x,2y,(q+1)z^q)=(x,y,z^q).
\]

It has colength \(q\). Since the singularity is isolated, this is its contribution to the sheaf \(U\) and hence to \(\lambda\) in [Foliation Chern defect](foliation-chern-defect.md). It is also the Milnor algebra. Weighted homogeneity gives \(f_q\in J(df_q)\), so adding \(f_q\) does not change the quotient and the Tjurina number is the same.

In particular, restrictions on the discrepancy class, Cartier index, or multiplicity of the defining one-form do not bound this length. Even requiring the local length to be even would not help: take \(q=2r\).

## Discrepancy criterion for a first integral

The local mechanism can also be expressed directly. Let \(f:(X,p)\to(\mathbf C,0)\) be a holomorphic germ on a smooth threefold with an isolated critical point, and let \(S=(f=0)\). The differential has no divisorial common factor, and \(S\) is reduced. Let \(\pi:Y\to X\) be a smooth birational model and let \(E\) be an exceptional prime centred at \(p\).

At a general point of \(E\), write

\[
f\circ\pi=u\,t^r,\qquad u\text{ a unit},\quad E=(t=0).
\]

Then

\[
d(f\circ\pi)=t^{r-1}(ru\,dt+t\,du),
\]

so saturation removes exactly \(r-1\) copies of \(E\). Using \(K_{\mathcal F}=K_X+N_{\mathcal F}\), one obtains

\[
a(E,\mathcal F)
=a(E,X)-(r-1)
=a(E,X)+1-\operatorname{ord}_E(S)
=A(E;X,S).
\tag{2}
\]

The final quantity is the ordinary log discrepancy of the pair \((X,S)\). Hence, in this isolated first-integral setting, canonicity at \(p\) is precisely the nonnegativity of these log discrepancies; terminality is their strict positivity. This explains why a Du Val central surface yields a terminal foliation, consistently with the cited classification.

Equation (2) is a direct calculation for first-integral germs. It is not a criterion for an arbitrary codimension-one foliation without such a first integral.

## Morsification conserves nearby defect

Consider the explicit deformation

\[
f_{q,s}=x^2+y^2+z^{q+1}-sz.
\]

For \(s\ne0\), the critical equations are

\[
x=y=0,\qquad z^q=\frac{s}{q+1}.
\]

There are \(q\) distinct solutions, and the Hessian is nondegenerate at every one. Thus one \(A_q\) point splits into \(q\) Morse points, each of defect one. The nearby total remains \(q\).

At the marked origin, \(df_{q,s}(0)=-s\,dz\ne0\), so the pointed foliation germ is regular for \(s\ne0\). This is compatible with the local smoothing statement in [Spicer–Svaldi, Corollary 5.21, pp. 4008–4009](https://ems.press/content/serial-article-files/32764?nt=1). It does not imply that a fixed neighbourhood becomes free of singularities: the \(q\) critical points approach the origin as \(s\to0\).

There is a corresponding conditional global conservation statement, without rederiving the Chern identity. In a smooth proper family of residual Calabi–Yau foliations, suppose the pure singular curves \(C_t\) form a proper flat family. Then \(e(X_t)\) and \(\chi(\mathcal O_{C_t})\) are constant. The identity

\[
e(X_t)=-2\chi(\mathcal O_{C_t})-\lambda_t
\]

from [Foliation Chern defect](foliation-chern-defect.md) makes the total \(\lambda_t\) constant. Defect can therefore disappear globally only if some other premise changes, for example the flatness or arithmetic contribution of the curve part. This is conservation within a family, not a bound across families.

## Explicit Calabi–Yau example

Let

\[
X=\{z_0^5+z_1^5+z_2^5+z_3^5+z_4^5=0\}\subset\mathbf P^4
\]

be the Fermat quintic, with hyperplane class \(H\). Adjunction and Lefschetz give a smooth simply connected Calabi–Yau threefold. Its numerical data are

\[
H^3=5,\qquad c_2(X)=10H^2,\qquad e(X)=-200.
\]

Let \(D_i=(z_i=0)|_X\). Their union is a simple normal crossings divisor and at most three components meet at any point of \(X\). Choose

\[
(\rho_1,\rho_2,\rho_3,\rho_4)
=(1,\sqrt2,\sqrt3,\sqrt5),
\qquad
\rho_0=-(1+\sqrt2+\sqrt3+\sqrt5).
\]

The logarithmic form

\[
\eta=\sum_{i=0}^4\rho_i\,d\log z_i
\]

is well-defined on projective space because \(\sum_i\rho_i=0\). Restrict it to \(X\), and clear its poles. The resulting saturated foliation has

\[
N_{\mathcal F}=\mathcal O_X(5H)=K_{\mathcal F}.
\tag{3}
\]

There are no divisorial zeros: near a general point of \(D_i\), the nonzero residue \(\rho_i\) leaves a nonzero transverse coefficient after clearing the pole.

On the coordinate torus, the critical equations are

\[
z_i^5=t\rho_i\quad(0\le i\le4)
\]

for a common nonzero scalar \(t\). After fixing projective scale, they give exactly \(5^4=625\) points.

Each point is Morse. In logarithmic coordinates, the relevant quadratic form is proportional to

\[
Q(v)=\sum_{i=0}^4\rho_i v_i^2
\]

on \(\sum_i\rho_i v_i=0\), modulo the diagonal vector \((1,\ldots,1)\) representing projective scaling. Its radical on the hyperplane is exactly that diagonal line: orthogonality to the hyperplane forces \(v_i\) to be independent of \(i\). Thus the induced quadratic form on the three-dimensional quotient is nondegenerate.

Along the boundary, the form has the logarithmic normal form

\[
(x_1\cdots x_r)\sum_{j=1}^r\rho_{i_j}\frac{dx_j}{x_j},
\qquad r\le3.
\]

Every subset of at most three chosen residues has no nontrivial nonnegative integral relation. These are simple foliation singularities, hence canonical and nondicritical; the isolated Morse points are terminal. The boundary normal-form construction is described in [Cukierman–Soares–Vainsencher, §2, formula (2)](https://mate.dm.uba.ar/~fcukier/pdfs/singlog.pdf); the implication from simple to canonical nondicritical is recalled in [Spicer–Svaldi, §1.9](https://ems.press/content/serial-article-files/32764?nt=1).

There is no nonconstant meromorphic first integral. At a general point of \(D_1\cap D_2\), the transverse logarithmic model has residues \(1,\sqrt2\). Holonomy around the puncture of one separatrix acts on a transverse coordinate by

\[
u\longmapsto e^{-2\pi i\sqrt2}u.
\]

A meromorphic germ invariant under this map has a Laurent expansion in which every nonconstant coefficient vanishes, because the multiplier is not a root of unity. A global meromorphic first integral would restrict to such an invariant germ and would therefore be locally, hence globally, constant.

Thus the presence of isolated terminal points does not force algebraic integrability, even on a strict simply connected Calabi–Yau threefold. The ample normal bundle in (3) is the essential scope difference from the residual problem.

## Unbounded global defect with fixed \(c_2(X)H\)

The same fixed quintic supports an unbounded sequence after the numerical-dimension-one condition is dropped.

For \(m\ge5\), take \(m\) general hyperplanes \(L_i\) in \(\mathbf P^4\), with \(D_i=L_i\cap X\), and put \(B_m=\sum_iD_i\). Choose very general nonzero residues with \(\sum_i\rho_i=0\). They define a closed logarithmic form

\[
\eta_m=\sum_i\rho_i\,d\log L_i
\in H^0(X,\Omega_X^1(\log B_m)).
\]

These residue forms generate the logarithmic cotangent bundle. To see this at a point \(x\), choose five of the hyperplanes containing every boundary component through \(x\). There are at most three such components. Five hyperplanes in general position form the coordinate boundary of a projective coordinate system on \(\mathbf P^4\), whose logarithmic cotangent bundle is trivial and generated by four logarithmic ratios. The remaining hyperplanes are units near \(x\), so adding them does not change the local logarithmic bundle there. The logarithmic conormal sequence for \(X\) then gives generation of \(\Omega_X^1(\log B_m)\) at \(x\).

A general member of this generating vector space has a transverse zero scheme. Because every residue is nonzero, it has no zero on \(B_m\). Its zeros are therefore isolated points in \(X\setminus B_m\); closedness makes them nondegenerate critical points of local holomorphic primitives, hence Morse.

Very general residues also ensure the preceding nonresonance and irrational-holonomy conditions. Thus every resulting foliation is canonical and nondicritical and has no nonconstant meromorphic first integral.

The number of isolated points is the top Chern number of the logarithmic cotangent bundle. The residue sequence gives

\[
c\bigl(\Omega_X^1(\log B_m)\bigr)
=c(\Omega_X^1)(1-H)^{-m}.
\]

Consequently

\[
\boxed{
\lambda_m
=200+50m+5\binom{m+2}{3}
\longrightarrow\infty,
\qquad
c_2(X)H=50.
}
\tag{4}
\]

There are no hidden zero-dimensional contributions along the boundary: the local singular ideals are \((x,y)\) at a double intersection and \((xy,xz,yz)\) at a triple intersection, both pure Cohen–Macaulay curve ideals. Thus the number in (4) is precisely the total isolated defect.

For \(m=5\), formula (4) gives \(625\), agreeing with the explicit Fermat computation. In every case

\[
N_{\mathcal F_m}=K_{\mathcal F_m}=mH,\qquad
\nu(N_{\mathcal F_m})=\kappa(N_{\mathcal F_m})=3,\qquad
c_2(X)N_{\mathcal F_m}=50m.
\]

The sequence disproves a bound depending only on \(c_2(X)H\) under the ambient Calabi–Yau and canonical nondicritical hypotheses. It does not disprove such a bound with the additional residual hypotheses.

## Remaining global question

The local defect is unbounded even for terminal singularities. Its total is also unbounded on a fixed strict simply connected Calabi–Yau threefold when the normal bundle is allowed to be ample.

No global example or theorem obtained here settles the case of a nonabundant nef normal bundle of numerical dimension one with zero \(c_2\)-pairing. Any successful restriction must use those global numerical conditions, rather than terminality, local first integrals, simple connectedness, or local smoothing alone.
