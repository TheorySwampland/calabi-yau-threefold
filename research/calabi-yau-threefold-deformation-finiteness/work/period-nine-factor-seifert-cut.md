# A full-tuple Seifert constraint on the proposed four-conifold cut

Date: 2026-10-16. Batch 37. The primitive four-factor family from [Batch 36](period-zero-four-central-family.md) has the same four-factor Seifert form as the actual constant block \((D,S,U,V)\), but a different integral relation among its vectors. The full nine-factor tuple supplies additional information: its relation lattice is \(U\oplus U(2n)\oplus0\), with a specified primitive radical and boundary normalization.

If the proposed family is an actual embedded four-conifold cut, its complementary five factors must generate a sublattice of index exactly six in the ambient integral lattice. This is a necessary condition on the whole factorization. It neither proves an actual Hurwitz realization nor excludes all such realizations.

## The actual nine-factor object

Use the original basis \((e_1,e_2,f_1,f_2)\) and alternating form \(J\). The nine columns of the actual vanishing-vector matrix are

\[
V_n=(a,\ w,\ b+w,\ 2b+w,\ d,\ r,\ s,\ s+r,\ s+2r),
\tag{1}
\]

where

\[
a=e_1+ne_2,\quad b=e_1-ne_2,\quad
w=e_2+3f_1,\quad d=f_2,\quad r=f_1,\quad s=-3e_1+e_2.
\]

Their positive transvection product is \(T_n^{-1}\). The columns \((a,w,r,d)\) form a unimodular basis, so \(V_n:\mathbf Z^9\to\mathbf Z^4\) is surjective.

Let \(G=V_n^tJV_n\). Define the integral upper-triangular Seifert matrix

\[
L_{ii}=1,\qquad L_{ij}=-G_{ij}\ (i<j),\qquad L_{ij}=0\ (i>j).
\tag{2}
\]

Thus

\[
L-L^t=-V_n^tJV_n,\qquad \det L=1.
\]

The positive-transvection product formula is

\[
T_n^{-1}-I=V_nL^{-1}V_n^tJ.
\tag{3}
\]

The relation lattice

\[
\mathcal K_n=\ker(V_n:\mathbf Z^9\to\mathbf Z^4)
\tag{4}
\]

has rank five. The restriction of \(L\) to it is symmetric.

This pair, together with its inclusion in the full Seifert lattice and its vanishing-vector map, is preserved under actual Hurwitz transport. For the convention

\[
(v_i,v_{i+1})\longmapsto
(v_{i+1},v_i+\omega(v_i,v_{i+1})v_{i+1}),
\]

the column change is the integral unimodular block

\[
M_i=
\begin{pmatrix}
0&1\\1&\omega(v_i,v_{i+1})
\end{pmatrix}.
\]

A direct calculation gives

\[
V'=VM_i,\qquad L'=M_i^tLM_i,\qquad
\mathcal K'=M_i^{-1}\mathcal K.
\tag{5}
\]

Signs of individual vanishing vectors are also integral basis changes. Treating the unique original MUM as the exterior puncture, embedded cuts among the other nine marks are described by these disk braid transports. Simultaneous integral symplectic conjugation preserves (2) as well.

## Exact relation lattice and boundary normalization

An integral basis \(c,e,s_0,u_0,v_0\) of \(\mathcal K_n\) is obtained by expressing columns \(3,4,7,8,9\) through the unimodular columns \((a,w,r,d)\). Its matrix is

\[
K=
\begin{pmatrix}
-1&-2&3&3&3\\
2n-1&4n-1&-3n-1&-3n-1&-3n-1\\
1&0&0&0&0\\
0&1&0&0&0\\
0&0&0&0&0\\
-6n&-12n&9n+3&9n+2&9n+1\\
0&0&1&0&0\\
0&0&0&1&0\\
0&0&0&0&1
\end{pmatrix}.
\tag{6}
\]

The following basis change makes its restricted form explicit. Put

\[
\begin{aligned}
v&=s_0-2u_0+v_0,&
u&=e-2c,\\
x&=s_0-(45n^2+30n+10)v,&
p&=u+(3n+1)v,\\
z&=c+(60n^2+26n+5)v-(10n+2)p,&
\delta&=-6c+3e+3s_0-5u_0+2v_0.
\end{aligned}
\]

The change from (6) to \((v,x,p,z,\delta)\) has determinant one, and its Gram matrix is

\[
\boxed{
L|_{\mathcal K_n}\simeq
U\oplus U(2n)\oplus0,\qquad
U=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
}
\tag{7}
\]

In the original nine coordinates, the primitive radical generator is

\[
\boxed{\delta=(0,3,-6,3,0,1,3,-5,2)^t.}
\tag{8}
\]

It satisfies the stronger identity

\[
\boxed{
L\delta=-V_n^tJe_1.
}
\tag{9}
\]

Equation (9) fixes its boundary coefficient to a primitive ambient vector; it is more information than the abstract zero summand in (7). Under a Hurwitz change (5), it becomes

\[
L'\delta'=-V'^tJe_1,\qquad \delta'=M^{-1}\delta.
\tag{10}
\]

A simultaneous conjugation transports \(e_1\) accordingly. If the original \(T_n\) is put back in its stated integral normalization, its primitive canonical generator is again \(\pm e_1\).

## The proposed four-factor relation

In the original coordinate order, the Batch-36 four vectors are

\[
(0,0,0,1),\quad
(-3,1,0,18),\quad
(-1,1,0,15),\quad
(2n-1,1,0,12).
\tag{11}
\]

Their common Seifert matrix is

\[
L_4=
\begin{pmatrix}
1&1&1&1\\
0&1&3&6\\
0&0&1&3\\
0&0&0&1
\end{pmatrix}.
\tag{12}
\]

It is exactly the matrix of the actual constant block \((D,S,U,V)\). Their primitive vector relation, however, is

\[
\rho_n=(3(n-1),-n,n+1,-1)^t,
\qquad
V_4\rho_n=0,
\tag{13}
\]

and

\[
\rho_n^tL_4\rho_n=8(n-1)^2.
\tag{14}
\]

The constant block instead has the isotropic relation \((0,1,-2,1)^t\). Thus a braid confined to that block cannot supply (11), consistent with its unchanged boundary conjugacy class. Any actual realization must involve factors outside the block.

The first full-kernel test does not exclude (13): the primitive vector

\[
(1,4(n-1)^2,0,0,0)
\]

in the basis of (7) has precisely the square (14). Matching a single primitive square is far weaker than constructing a four-column Seifert embedding or extending it to an exceptional basis reached by Hurwitz moves. No such extension has been established here.

## The complementary relation must be the full radical

Suppose an actual braid places the complementary five factors first and the proposed four factors last, so

\[
T_nB_5B_4=I,\qquad
V'=(V_5,V_4).
\tag{15}
\]

Assume the five factors span the ambient rational space and \(B_5\) is regular with canonical kernel \(\mathbf Re_1\), as in the proposed Batch-36 central family. The spanning condition is also necessary for a branch with positive outer energy: a proper vanishing span gives a common fixed vector.

Let \(\rho_5\in\mathbf Z^5\) be the primitive relation of the five vectors. Since \(B_5e_1=e_1\), the product formula implies

\[
L_5\rho_5=-V_5^tJh
\tag{16}
\]

for some nonzero rational multiple \(h\) of \(e_1\).

The four-factor span in (11) is \(e_1^\perp\). For any relation \(y=(y_5,y_4)\in\mathcal K_n\), therefore,

\[
V_5y_5=-V_4y_4\in e_1^\perp.
\]

The upper cross block of the full Seifert matrix is \(-V_5^tJV_4\). Because \(V_5\rho_5=0\), pairing the extended vector \((\rho_5,0)\) with \(y\) reduces to its pairing through (16), which vanishes. Hence

\[
(\rho_5,0)\in\operatorname{rad}(L|_{\mathcal K_n}).
\]

The extended vector is primitive in \(\mathbf Z^9\). The radical in (7) is a primitive rank-one summand, so

\[
\boxed{(\rho_5,0)=\pm\delta'.}
\tag{17}
\]

Combining (17) with (10) fixes the coefficient in (16):

\[
\boxed{h=\pm e_1.}
\tag{18}
\]

This unit boundary normalization is an actual full-tuple constraint. It is not a consequence of the four-factor Gram matrix or of the opposite boundary's cubic content alone.

## Five-factor index from the adjugate identity

The following general identity turns (18) into an arithmetic condition. Let five integral transvections span \(\mathbf Q^4\), let \(d\) be the index of their integral vanishing lattice, and suppose their product \(B\) is regular unipotent. Choose the primitive relation \(\rho\) and define \(h\) by

\[
L_5\rho=-V_5^tJh.
\]

Then

\[
\boxed{(B-I)^3=-d^2hh^tJ.}
\tag{19}
\]

To prove it, extend \(\rho\) to an integral basis of \(\mathbf Z^5\). In this basis,

\[
V_5=(C,0),\qquad |\det C|=d,\qquad
L_5=
\begin{pmatrix}
A&b\\b^t&0
\end{pmatrix},
\qquad b=-C^tJh.
\]

The last diagonal entry is zero because \(\rho\) is a relation and \(L_5\rho\) has the displayed form. The determinant of \(L_5\) remains one. If \(D\) denotes the upper-left four-by-four block of \(L_5^{-1}\), Jacobi's complementary-minor identity gives

\[
\operatorname{adj}(D)=-bb^t.
\]

The product displacement is \(N=B-I=CDC^tJ\). Multiplicativity of the adjugate yields

\[
\operatorname{adj}(N)=d^2hh^tJ.
\]

Since \(N\) is regular nilpotent of size four, \(\operatorname{adj}(N)=-N^3\), proving (19).

For the Batch-36 family, \((B_5-I)^3=-36e_1e_1^tJ\). Equations (18)–(19) force

\[
\boxed{[\mathbf Z^4:\langle\text{the five complementary vectors}\rangle]=6.}
\tag{20}
\]

This applies even if the positive five-conifold branch has its allowed further subdivision; the five-factor product and its vanishing lattice are defined before taking component limits.

For comparison, the actual standard five-factor prefix has primitive relation \((0,1,-2,1,0)\), index \(6n\), and boundary coefficient \(h=e_1/3\). Formula (19) gives its familiar cubic content \(4n^2\). At \(n=3\), that content is \(36\), but its index is \(18\), so it does not provide the complement required by (20).

## Remaining realization problem

The Seifert kernel (7), its normalized radical (9), and the resulting index-six condition (20) are genuine information about the full marked tuple. The repeated image group and individual vector orbits do not supply them.

The primitive norm test (14) passes. The stronger problem remains open: find five positive primitive factors of the prescribed opposite matrix with index six and normalized relation (18), and extend the combined nine factors to the actual Hurwitz orbit. Neither existence nor impossibility of that extension is proved here. No polarized infinite attachment is constructed.

The fresh [certificate](period-nine-factor-seifert-cut.py) verifies the integral basis in (7), its primitive radical and normalization, elementary Hurwitz covariance including the off-block entries, the target relation and its square, and the prefix normalization comparison. The general adjugate argument is proved above. No earlier certificate is rerun.

