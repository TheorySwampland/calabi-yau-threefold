# Quintic del Pezzo complete-intersection small closure

Research date: 2026-10-14. The new deductions in this note are pending independent mathematical review. This closes the reached $(2,47)$ branch left open in [nodal-quintic-host-small-branch.md](nodal-quintic-host-small-branch.md). That note's reachability construction is used as an input and is not re-audited here.

## Result

Let $V=V_5$ be the smooth quintic del Pezzo threefold over $\mathbf C$, with primitive ample class $H$, $H^3=5$, and $-K_V=2H$. Let $B$ be the hyperplane class of $\mathbf P^2$, and put

\[
X=(H+B)\cap(H+2B)\subset V\times\mathbf P^2.
\tag{1}
\]

A general $X$ is a smooth strict Calabi–Yau threefold with Hodge pair $(2,47)$. Its nef cone is $\langle H,B\rangle$. The $B$ boundary is a genus-one fibration. The $H$ boundary is its only small contraction, with 55 ordinary nodes: 50 exceptional lines and five exceptional conics in the plane factor. They span one numerical curve ray.

The opposite small resolution is isomorphic to the same abstract $X$, via the double-cover deck involution. Its marked plane class is $3H-B$. There are exactly two marked nef chambers and one abstract projective terminal minimal model for a sufficiently general fixed $X$.

The unique forward small-successor class is the smooth double cover

\[
Y\longrightarrow V_5,
\qquad \operatorname{Branch}(Y/V_5)\in|4H|,
\qquad (h^{1,1},h^{2,1})(Y)=(1,101).
\tag{2}
\]

The complete-intersection family (1) fills its full local deformation space. Consequently its exact closure under arbitrary smooth projective deformation, arbitrary projective flops, and forward small-transition smoothing is

\[
\boxed{\{\mathcal D(X^{2,47}),\mathcal D(Y^{1,101})\}.}
\tag{3}
\]

The two classes are distinct by their Hodge numbers. The label in (2) is the double-$V_5$ class already identified in the host-branch note; its primitive cubic value is ten, so it is distinct from the ordinary quintic deformation class with the same Hodge pair.

## Basic geometry and reachability

The divisors $D_1=H+B$ and $D_2=H+2B$ are ample and globally generated. General sections meet smoothly. Adjunction gives $K_X=0$. The ordinary Koszul resolution gives $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$: its single negative terms are acyclic and its last term is $K_{V\times\mathbf P^2}$, with cohomology only in degree five. Successive Lefschetz gives

\[
\operatorname{Pic}(X)=\mathbf ZH\oplus\mathbf ZB.
\tag{4}
\]

The accepted construction in [nodal-quintic-host-small-branch.md](nodal-quintic-host-small-branch.md) reaches (1) by smoothing the two-node host contraction of its $(3,46)$ source. It also allows the full two equation spaces on the smooth $V_5$ host. Their smooth locus is a nonempty connected open subset of an irreducible coefficient space, so all smooth complete intersections (1) have one smooth projective deformation-class label.

For a fixed general $b\in\mathbf P^2$, the fiber of $X\to\mathbf P^2$ is an intersection of two hyperplane sections on $V$. It is a connected smooth genus-one curve by Bertini, connectedness, and adjunction. Its $H$-degree is five. This supplies one boundary test for the nef cone.

## The 55-node contraction

Write the equations of (1) as

\[
\ell_0(v)b_0+\ell_1(v)b_1+\ell_2(v)b_2=0,
\qquad b^{\mathsf t}Q(v)b=0,
\tag{5}
\]

where every coefficient belongs to $H^0(V,\mathcal O_V(H))$. Projection to $V$ has generic degree two. Its Stein factor is the double cover $Z\to V$ whose branch section, up to a nonzero scalar, is

\[
\ell^{\mathsf t}\operatorname{adj}(Q)\ell
\in H^0(V,\mathcal O_V(4H)).
\tag{6}
\]

The following count includes every positive-dimensional fiber of (5).

The three coefficients $\ell_i$ vanish transversely at $H^3=5$ points. At each, the remaining equation cuts out a general smooth plane conic. There is no whole-plane fiber, because the quadratic equation is nonzero there.

Away from those five points, the first equation gives a line in the plane. A positive-dimensional fiber occurs precisely when the quadratic vanishes identically on that line. Blow up the five points of $V$, write $l$ for the pullback of $H$, and put $c=l-\sum E_i$. The normalized linear equation is a surjection $\mathcal O^{\oplus3}\to\mathcal O(c)$ with rank-two kernel $K$. Thus $c_1(K)=-c$ and $c_2(K)=c^2$. The restriction of the quadratic equation is a section of $\operatorname{Sym}^2K^*\otimes\mathcal O(l)$, with

\[
c_3(\operatorname{Sym}^2K^*\otimes\mathcal O(l))
=l^3+3l^2c+6lc^2+4c^3.
\tag{7}
\]

Here $l^3=l^2c=lc^2=5$ and $c^3=0$, so the zero count is $5+15+30=50$. No zero lies on the exceptional divisors: there it would say that a line is a component of one of the five smooth conics. Away from those divisors the coefficient family generates the relevant fibers, so a general section is transverse. Hence these are 50 distinct exceptional lines.

Both types give ordinary double points. Near an exceptional line, eliminate the nonzero linear equation. The remaining equation is a binary quadratic whose three coefficients give transverse local coordinates on the base. Near an exceptional conic, the quadratic equation first gives a smooth local family of conics; the linear equation restricts to a binary quadratic on its $\mathbf P^1$ normalization, and the transverse vanishing of the $\ell_i$ again supplies its three independent coefficients. In either case the exceptional normal bundle is the kernel of

\[
\mathcal O_{\mathbf P^1}^{\oplus3}
\longrightarrow\mathcal O_{\mathbf P^1}(2)
\tag{8}
\]

given by a basis of quadratic sections, hence is $\mathcal O(-1)^{\oplus2}$. The local Stein target is the ordinary binary-quadratic discriminant double-cover node.

Consequently $f:X\to Z$ is projective and small, with exactly 55 nodes. A line has $(H,B)$-degrees $(0,1)$ and a conic has $(0,2)$; all exceptional curves span one numerical ray. Varying the full branch system $|4H|$ in the double cover gives a projective smoothing to (2), since a general branch divisor is smooth. The conifold Hodge formula gives

\[
h^{1,1}(Y)=2-1=1,
\qquad h^{2,1}(Y)=47+55-1=101.
\tag{9}
\]

The value $h^{2,1}(X)=47$ is obtained independently from the full deformation calculation below. Smooth double covers with branch in $|4H|$ form a connected family, so this identifies the actual successor class rather than only its Hodge pair. Uniqueness of the smoothing class of the terminal target, as established in [small-smoothing-class.md](small-smoothing-class.md), excludes an additional class from another smoothing of $Z$.

## Cone and self-flop

The classes $H,B$ are nef. Testing $aH+bB$ on an exceptional line forces $b\geq0$, and testing it on a general genus-one fiber forces $a\geq0$. Therefore

\[
\operatorname{Nef}(X)=\langle H,B\rangle_{\geq0}.
\tag{10}
\]

The ray $H$ is big, with $H^3|_X=10$, and defines $f$ after Stein factorization. The ray $B$ is fiber-type. Interior classes are ample. In Picard rank two these are all proper nonzero faces; the zero face is not big. Thus no nonprimitive small face is omitted.

The involution of the double cover $Z\to V$ induces a birational involution $\iota:X\dashrightarrow X$. It is the actual simultaneous flop of the 55 exceptional curves. Indeed, the local node is

\[
w^2=v^2-4ut,
\tag{11}
\]

and its two resolutions are the kernel and cokernel incidences for the associated $2\times2$ determinant matrix. The deck change $w\mapsto-w$ transposes that matrix and exchanges the resolutions. The preceding local binary-quadratic descriptions apply this argument to both the line and conic fibers. Thus the target of the projective flop is the same abstract threefold $X$, with its contraction composed with the deck involution.

The norm identity determines its marking. Projection from $V\times\mathbf P^2$ gives

\[
f_*B
=\operatorname{pr}_{V*}\bigl[B(H+B)(H+2B)\bigr]
=3H,
\tag{12}
\]

and $B+\iota^*B=f^*f_*B$ in codimension one. Consequently

\[
\iota^*H=H,\qquad \iota^*B=3H-B.
\tag{13}
\]

The new plane class is negative on every contracted curve before the flop and nef afterward. The two marked chambers are $\langle H,B\rangle$ and $\langle H,3H-B\rangle$. The reflection (13) has order two. On the second model the boundary $3H-B$ is again the plane fibration, while its only small wall is $H$, returning to the first chamber. Automorphisms cannot introduce another marking of these rays: $H$ is the unique big nef boundary and $B$ the unique fiber-type nef boundary. Every projective minimal model is connected by flops by [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/pdf/0704.1013), so this exhausts all projective $\mathbf Q$-factorial terminal minimal models of the general fixed $X$. There is one abstract isomorphism class and exactly two marked chambers.

## Full local deformation space

The required host inputs are

\[
h^0(\mathcal O_V(H))=7,\qquad
h^0(T_V)=3,\qquad H^1(T_V)=0,
\tag{14}
\]

and the diagonal Hodge diamond of $V$. The first three assertions are [Ito–Kanemitsu–Takamatsu–Tanaka, Theorem 2.2(2) and Theorem 1.5(1)](https://arxiv.org/html/2506.15086v1). Their Remark 2.3 identifies the blowup of $V$ along a line with the blowup of a smooth quadric threefold along a twisted cubic. The blowup Hodge formula cancels the two rational-curve contributions, giving the same Hodge diamond as the quadric, in particular $H^q(\Omega_V^1)=0$ for $q\ne1$.

Put $P=V\times\mathbf P^2$. The tangent Koszul resolution is

\[
0\longrightarrow T_P\otimes K_P
\longrightarrow T_P(-D_1)\oplus T_P(-D_2)
\longrightarrow T_P
\longrightarrow T_P|_X\longrightarrow0.
\tag{15}
\]

Each single negative term is acyclic. Its summands contain either $\mathcal O_{\mathbf P^2}(-1)$, $\mathcal O_{\mathbf P^2}(-2)$, or $\mathcal O_V(-H)$; the last is acyclic by Kodaira vanishing since $-H=K_V+H$. Serre duality and the diagonal host Hodge diamond give

\[
H^q(T_P\otimes K_P)
\cong H^{5-q}(\Omega_P^1)^*
=\begin{cases}\mathbf C^2,&q=4,\\0,&q\ne4.\end{cases}
\tag{16}
\]

It follows that $H^0(T_P|_X)=\mathbf C^{11}$ and $H^1(T_P|_X)=0$.

Twisting the ordinary Koszul sequence by $D_1,D_2$ gives

\[
h^0(\mathcal O_X(D_1))=21-1=20,
\qquad h^0(\mathcal O_X(D_2))=42-3-1=38.
\tag{17}
\]

Ambient equation sections surject onto both normal summands. Thus $h^0(N_{X/P})=58$. The five-dimensional kernel of the 63-dimensional coefficient space consists of two equation scalings and the three additions of a plane-linear multiple of the first equation to the second. Each normal summand is ample on the Calabi–Yau threefold, so $H^1(N_{X/P})=0$ by Kodaira vanishing.

Since $H^0(T_X)=H^{2,0}(X)=0$, the tangent-normal sequence gives the actual exact sequence

\[
0\longrightarrow\mathbf C^{11}
\longrightarrow\mathbf C^{58}
\longrightarrow H^1(T_X)\longrightarrow0.
\tag{18}
\]

In particular $h^{2,1}(X)=47$, and the coefficient Kodaira–Spencer map is surjective. The coefficient space is smooth and the Calabi–Yau Kuranishi space is unobstructed, so its classifying map is a submersion. Equivalently, the normal and tangent-restriction vanishings give smooth embedded deformations and smooth passage to abstract deformations. Thus a sufficiently small full deformation neighborhood of $X$ consists of complete intersections (1), rather than merely sharing their Hodge numbers.

## Whole-class closure

Apply the birational and small-successor transport statements in [birational-deformation-transport.md](birational-deformation-transport.md), equations (1)–(2), to the full coefficient family just proved. On a sufficiently general member, every projective flop returns the same abstract model and its only small-smoothing class is (2). Therefore every birational class available anywhere in $\mathcal D(X)$ remains $\mathcal D(X)$, and every forward small successor after arbitrary deformations and flops is $\mathcal D(Y)$.

Every smooth deformation of $Y$ has Picard rank one. On a projective threefold of Picard rank one, every nonzero nef divisor is ample, so no nontrivial projective small contraction exists. There is consequently no first projective flop, and Kawamata's theorem excludes a different projective terminal minimal model. The two-node host construction already reached $\mathcal D(X)$, and its 55-node wall reaches $\mathcal D(Y)$. This proves the exact equality (3).

This closes only the $(2,47)$ exit from the earlier host note. The opposite rank-three stable-bundle incidence is a separate problem and is not implicitly included in this two-class theorem.
