# Four-conifold MUM bound

For a rank-four unimodular symplectic lattice, four positive conifold factors whose inverse product has eigenvalue \(-1\) and positive regular square have bounded cubic content. More precisely, if
\[
Q=(\tau_{v_1}\tau_{v_2}\tau_{v_3}\tau_{v_4})^{-1},
\qquad
\chi_Q(X)=(X+1)^4,
\]
and \(Q^2\) is positive MUM, then
\[
\boxed{\quad
\mu(Q^2)\in
\{88,160,216,256,288,352,640,864,1024,1152\}.
\quad}
\]
There are also at most \(43\) integral symplectic conjugacy classes of these node products. Both conclusions use the matrix classification in Loginov–Orlov's September 2026 preprint. The new ingredient here is the positivity bridge that verifies its hypotheses from the polarized boundary sign.

These are upper bounds for the abstract polarized factorization problem. The actual \(\Gamma_n\)-orbit with its \(q_1\) constraint is a subset and inherits them. No realization of every listed possibility in that orbit is asserted.

## Convention

Let \(L\cong\mathbb Z^4\), let \(J\) be its unimodular alternating matrix, and put
\[
\omega(x,y)=x^{\mathsf T}Jy,\qquad
N_v=v v^{\mathsf T}J,\qquad
\tau_v=I+N_v.
\]
The four \(v_i\) are integral and primitive. A regular unipotent \(U\) is positive MUM when
\[
(U-I)^3=\mu(U)N_k,\qquad
\mu(U)>0,
\]
for a primitive integral generator \(k\) of its last image line. In a unimodular lattice, \(N_k\) has entry content one, so this coefficient is the greatest common divisor of the entries of \((U-I)^3\).

Write
\[
V=(v_1\ v_2\ v_3\ v_4),\qquad
\Lambda=\sum_i\mathbb Zv_i,\qquad
M=\tau_{v_1}\tau_{v_2}\tau_{v_3}\tau_{v_4}=Q^{-1}.
\]
The vectors span the rational space: otherwise a nonzero vector orthogonal to all of them would be fixed by \(M\), contradicting its characteristic polynomial. The argument below also recovers \([L:\Lambda]=|\det V|=4\).

## Seifert identity

Set \(G=V^{\mathsf T}JV\), and let \(S\) be the upper triangular integral matrix defined by
\[
S_{ii}=1,\qquad S_{ij}=-G_{ij}\quad(i<j),\qquad S_{ij}=0\quad(i>j).
\]
Multiplying the four transvections in their vanishing-cycle basis gives
\[
M_\Lambda=S^{-1}S^{\mathsf T},\qquad
G=S^{\mathsf T}-S.
\]
Put
\[
K=M_\Lambda+I,\qquad A=S+S^{\mathsf T}=SK.
\]
Regularity of \(Q^2\) implies \(K^4=0\), \(K^3\ne0\), and \(\operatorname{rank}A=3\). Moreover
\[
G=S(M_\Lambda-I),\qquad
\det G=\det(M_\Lambda-I)=16,
\]
hence \(|\det V|=4\).

Changing a sign \(v_i\mapsto-v_i\) leaves its positive transvection unchanged and simultaneously conjugates \(G,S,A\) by the corresponding diagonal sign matrix.

## Boundary sign and Lorentz form

Let \(N=\log(M_\Lambda^2)\). Since \(M_\Lambda\) has sole eigenvalue \(-1\),
\[
M_\Lambda=-\exp(N/2),\qquad
A=G\tanh(N/4)
 =\frac14 GN-\frac1{192}GN^3.
\]
Writing \(R=I-N^2/96\), the symplectic identity \(N^{\mathsf T}G=-GN\) gives the exact congruence
\[
A=\frac14R^{\mathsf T}(GN)R.
\]
The inverse boundary has the assumed positive sign, so \(M_\Lambda^2\) has negative cubic sign. Choose a cyclic vector \(z\) and put
\[
c=\omega_\Lambda(z,N^3z)>0.
\]
The radical of \(GN\) is \(\ker N\). On the quotient, in the basis represented by \(N^2z,Nz,z\), its matrix is
\[
\begin{pmatrix}
0&0&c\\
0&-c&0\\
c&0&\omega_\Lambda(z,Nz)
\end{pmatrix}.
\]
It has one positive and two negative eigenvalues. Thus \(A\) has inertia
\[
(1\text{ positive},\,2\text{ negative},\,1\text{ zero}).
\]
The sign is essential: the opposite MUM sign gives the opposite quotient inertia.

Every coordinate vector \(e_i\) has \(A(e_i,e_i)=2\). Using the harmless sign changes above, orient their images in the Lorentz quotient into the same component of its timelike cone. Their pairings then satisfy \(A_{ij}\ge2\).

## Positivity bridge

Choose a primitive integral generator \(r\) of \(\ker A\), and define the primitive covector
\[
\ell=r^{\mathsf T}S.
\]
It satisfies
\[
\ell K=r^{\mathsf T}A=0,\qquad \ell(r)=0.
\]
Choose \(z_0\) with \(K^3z_0=r\), and put \(w=K^2z_0\). Then
\[
Aw=Sr=-S^{\mathsf T}r=-\ell^{\mathsf T},
\qquad
\ell(w)=0.
\]
Consequently \(\ell\) is a nonzero null covector on the Lorentz quotient. After replacing \(r\) by \(-r\) if necessary, all
\[
m_i=\ell(e_i)
\]
are strictly positive.

The form is nonpositive on the null hyperplane \(\ker\ell\). Apply it to \(e_i/m_i-e_j/m_j\) to obtain
\[
A_{ij}\ge \frac{m_i}{m_j}+\frac{m_j}{m_i}.
\]
Upper triangularity of \(S\), together with \(Ar=0\), now gives
\[
\begin{aligned}
r_1&=m_1>0,\\
r_2&=m_2-A_{12}m_1<0,\\
r_3&=A_{34}m_4-m_3>0,\\
r_4&=-m_4<0.
\end{aligned}
\]
Thus the radical has full support and strictly alternating signs.

Since \(A\) has rank three and its three nonzero eigenvalues have positive product,
\[
\operatorname{adj}(A)=D\,rr^{\mathsf T}
\]
for a positive integer \(D\). Integrality follows from primitivity of \(r\). The alternating signs show that every ordinary \(3\times3\) minor, with its remaining rows and columns in increasing order, is strictly positive.

If \(A_{ij}=2\), equality in the Lorentz reverse Cauchy inequality would identify the images of \(e_i\) and \(e_j\) in the quotient. Then \(e_i-e_j\) would generate the radical, contradicting the full support just proved. Therefore all six upper entries of \(S\) are integers at least three.

We have now proved all three substantive conditions of a positive Euler matrix: the six entries are at least three, all \(3\times3\) minors of its symmetrization are positive, and \(-S^{-1}S^{\mathsf T}\) is regular unipotent. The fourth condition in the cited definition follows from these three.

## Classification input

[Loginov–Orlov, Definition 3.8 and Theorem 5.13](https://arxiv.org/html/2609.39766v1) classify these positive integral matrices into five mutation orbits, with
\[
D\in\{22,40,54,64,72\}.
\]
Their representatives, in the convention
\[
S=
\begin{pmatrix}
1&a&e&d\\
0&1&b&f\\
0&0&1&c\\
0&0&0&1
\end{pmatrix},
\]
are as follows.

| \(D\) | \((a,b,c,d,e,f)\) |
| --- | --- |
| \(22\) | \((4,4,7,7,3,20)\) |
| \(40\) | \((5,5,5,5,3,18)\) |
| \(54\) | \((4,5,5,4,4,11)\) |
| \(64\) | \((4,4,4,4,6,6)\) |
| \(72\) | \((3,6,3,6,7,7)\) |

The theorem is a statement about integral matrices. Its application here does not require the factorization to come from a Fano variety or an exceptional collection.

## Cubic content in the ambient lattice

For a regular four-dimensional nilpotent \(K\), \(\operatorname{adj}(K)=-K^3\). Therefore
\[
\operatorname{adj}(A)=-K^3S^{-1},
\qquad
K^3=-D\,r\ell.
\]
Since
\[
Q_\Lambda=M_\Lambda^{-1}=-(I+K+K^2+K^3),
\]
one has
\[
(Q_\Lambda^2-I)^3=8K^3=-8D\,r\ell.
\]
Let \(u=Vr\). The identity
\[
r^{\mathsf T}G=-2\ell
\]
converts this formula to the ambient unimodular lattice:
\[
\boxed{\qquad
(Q^2-I)^3=4D\,u u^{\mathsf T}J=4D\,N_u.
\qquad}
\]

Write \(u=c_0k\), where \(k\in L\) is primitive and \(c_0>0\). The vector \(Sr\) is primitive because \(S\) is unimodular. Since \(Gr=-2Sr\), its entry content is exactly two. Hence
\[
c_0\gcd_i\omega(v_i,k)=2,
\qquad c_0\in\{1,2\}.
\]
It follows that
\[
\mu(Q^2)=4D c_0^2\in\{4D,16D\}\le1152.
\]
The factor between the vanishing lattice and the ambient lattice is included in this calculation; it is not legitimate to identify ambient cubic content with the content in the \(v_i\)-basis.

## Integral conjugacy bound

The matrix mutations are unimodular changes of the vanishing-cycle basis. For adjacent entries \(s=S_{i,i+1}\), one generator uses
\[
(v_i,v_{i+1})\longmapsto(sv_i-v_{i+1},v_i).
\]
This is the usual Hurwitz move on their positive transvections, with one harmless vector sign. It preserves their product. In particular, each of the five mutation orbits determines one abstract Seifert lattice with its node product, up to integral isomorphism. The basis-change formulas are also recorded in [Loginov–Orlov, Section 4](https://arxiv.org/html/2609.39766v1#S4).

For any fixed representative lattice \(\Lambda\), an ambient integral unimodular symplectic lattice satisfies
\[
\Lambda\subset L\subset\Lambda^*,
\qquad [L:\Lambda]=4.
\]
It is specified by a maximal isotropic subgroup of order four in the discriminant group \(\Lambda^*/\Lambda\).

For the representatives with \(D=22,40,54,72\), the alternating elementary divisors are \((1,4)\). Their discriminant group is \((\mathbb Z/4)^2\), which has seven order-four isotropic subgroups: six cyclic ones and its unique full two-torsion subgroup. For \(D=64\), the elementary divisors are \((2,2)\). Its discriminant group is a four-dimensional symplectic vector space over \(\mathbb F_2\), with fifteen Lagrangian planes. Thus
\[
4\cdot7+15=43
\]
bounds the ambient integral symplectic conjugacy classes.

Every transvection acts trivially on \(\Lambda^*/\Lambda\), because
\[
\tau_{v_i}(z)-z=v_i\,\omega(v_i,z)\in\Lambda
\quad(z\in\Lambda^*).
\]
All these overlattices therefore preserve the node product. Requiring the individual \(v_i\) to remain primitive, and identifying isomorphic overlattices, can only reduce the count.

This bounds node products, and also factorization classes modulo Hurwitz moves and ambient conjugacy. It does not bound ordered four-tuples modulo ambient conjugacy alone.

## Opposite-sign family

The polarized sign cannot be omitted. In a symplectic basis \((p,r,w,d)\) with \(\omega(p,r)=\omega(w,d)=1\), set
\[
v_1=p,\qquad
v_2=2r+w,\qquad
v_3=w+md,\qquad
v_4=p-w+(2-m)d,
\]
where \(m\in\mathbb Z\setminus\{0\}\). All four vectors are primitive and \(\det V=4\). For the inverse product \(Q_m\),
\[
\chi_{Q_m}(X)=(X+1)^4,\qquad
(Q_m^2-I)^3=-8m^2N_{p+2d}.
\]
The absolute cubic content is unbounded, but this boundary has negative MUM sign. The family consequently does not answer the actual polarized carrier problem.

## Verification and scope

The accompanying [exact certificate](period-four-conifold-mum-bound.py) checks the five representatives, all sixteen ordinary \(3\times3\) minors, the primitive radicals, the adjugate and cubic identities, the ambient-content alternatives, and the opposite-sign family. It certifies these explicit identities; the positivity bridge is proved above, and the five-orbit classification remains the cited external theorem.

The resulting bound applies to every actual four-conifold carrier satisfying the stated sign and spectrum conditions, independently of a further braid-orbit membership test. It does not by itself prove that the carrier occurs, classify the full \(\Gamma_n\)-orbit, or resolve other component profiles.
