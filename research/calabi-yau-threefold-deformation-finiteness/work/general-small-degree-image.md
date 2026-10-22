# A degree bound for the complete primitive image

Date: 2026-10-23. Status: a derived general image-degree inequality and unconditional bounds for primitive maps of degree at least five. Independent review remains pending. The unrestricted deformation-finiteness problem remains unresolved.

Subsequent update: the [moving-degree and surface-contraction argument](general-low-degree-pencil.md) strengthens the image bound in the Calabi–Yau setting to \(a\ge2s-28\). It bounds degree four as well, with \(H^3\le336-2c-3\ell\), and gives \(c+2\ell\le168\) in degree three. The theorem below remains valid in its broader \(q=0\) setting without \(K_X\sim0\).

The [small-degree hull argument](general-small-degree-hull.md) has a direct three-dimensional version. When the source dominates the variety of small degree, irregularity zero passes to its resolution immediately. This removes the need to construct a containing fourfold and bounds the degree-five and degree-six primitive-map branches themselves.

## Image-deficit theorem

Let \(X\) be a smooth complex projective threefold with \(q(X)=0\) and \(\rho(X)=1\). Let \(H\) be ample and generate the integral numerical divisor lattice. Assume that its complete system has a three-dimensional image

\[
\varphi_H:X\dashrightarrow V\subset\mathbb P^{s-1},
\qquad s=h^0(X,H),
\qquad a=\deg V.
\tag{1}
\]

No freeness, normality of \(V\), or triviality of \(K_X\) is assumed. The degree-codimension inequality makes

\[
k:=a-(s-3)\ge0
\tag{2}
\]

an integer.

**Theorem.** Under these assumptions,

\[
\boxed{s\le3k+8,\qquad 3a\ge4s-17.}
\tag{3}
\]

Equivalently, a bounded excess over the minimum image degree bounds the complete primitive section dimension. The second inequality is just the first with (2) substituted.

### Normalization and sectional genus

Suppose to the contrary that \(s>3k+8\). Write \(r=s-3\), so

\[
r>3k+5,\qquad a=r+k<2r-1.
\tag{4}
\]

A general intersection of \(V\) with two hyperplanes is an integral nondegenerate curve \(\overline C\subset\mathbb P^r\) of degree \(a\). In this range the classical Castelnuovo bound gives

\[
p_a(\overline C)\le a-r=k.
\tag{5}
\]

Normalize and resolve the image:

\[
\pi:Z\longrightarrow V^\nu\longrightarrow V,
\qquad L=\pi^*\mathcal O_V(1).
\tag{6}
\]

The divisor \(L\) is free, nef and big, and \(L^3=a\). Away from a closed subset of \(V\) of dimension at most one, its normalization is smooth and the normalization quotient is Cohen–Macaulay on its divisorial support. General two hyperplanes avoid that removed subset. The normalization exact sequence then restricts to the curve section, so the smooth curve in a general ladder

\[
Z\supset S\in|L|\supset C\in|L|_S
\tag{7}
\]

is the normalization of \(\overline C\). In particular,

\[
g(C)\le k,\qquad C_S^2=a=r+k>4k+5.
\tag{8}
\]

This is the same normalization argument as for the fourfold hull, now with a bad subset of dimension at most one and two hyperplanes. It retains divisorial nonnormality instead of assuming it absent.

### Irregularity and completeness

Resolve the dominant rational map \(X\dashrightarrow Z\). Pullback of holomorphic one-forms under the resulting generically finite morphism is injective. Birational invariance of irregularity therefore gives

\[
q(Z)=0.
\tag{9}
\]

Kawamata–Viehweg vanishing applied to \(K_Z+L\), together with Serre duality and the divisor sequence for \(S\), gives

\[
q(S)=q(Z)=0.
\tag{10}
\]

By [Hartshorne, *Curves with high self-intersection on algebraic surfaces*, Theorem 4.1](https://www.numdam.org/item/PMIHES_1969__36__111_0.pdf#page=13), (8) identifies the curve with a section of a geometrically ruled surface after a birational modification away from the curve. Thus the ruled base has genus \(g(C)=q(S)=0\). In particular \(C\simeq\mathbb P^1\).

The restriction sequences in the ladder (7) are surjective on global sections, by (9)–(10). Since \(L|_C\) has degree \(a\),

\[
h^0(Z,L)=1+h^0(S,L|_S)=2+h^0(C,L|_C)=a+3.
\tag{11}
\]

Every effective member of \(|H|\) is an integral prime divisor. Indeed, each nonzero prime component has a positive integral numerical multiple of \(H\), and those multiples sum to one. Since \(s\ge4\), \(|H|\) has no fixed divisor and its base locus has codimension at least two.

Outside this base locus, the morphism \(X\to V\) lifts to the finite normalization \(V^\nu\). A section of \(L\) descends to \(V^\nu\), pulls back to a section of \(H\) on that open subset, and extends across codimension two on the smooth \(X\). Dominance makes this pullback injective. Consequently

\[
H^0(Z,L)\hookrightarrow H^0(X,H).
\tag{12}
\]

The original ambient coordinates already give \(s\) independent sections of \(L\). Equations (11)–(12) imply \(a+3=s\), so \(V\) has minimal degree.

### The primitive restriction at minimal degree

An integral nondegenerate variety of minimal degree is a linear space, a quadric, a rational normal scroll, or a cone over the Veronese surface; this is the classification used in the [preceding primitive ruling argument](general-quasietale-complete-map.md#equality-branch-of-the-curve-bound).

For a threefold, the linear-space and quadric cases have \(s\le5\); the Veronese cone has \(s=7\). A three-dimensional rational normal scroll has a dense ruling by planes. Choose one general ruling plane \(\Pi\simeq\mathbb P^2\). The inverse image of its general open part has a divisorial component \(E\subset X\). Every ambient hyperplane containing \(\Pi\) pulls back to a section of \(H\) vanishing on \(E\). These hyperplanes form a vector space of dimension \(s-3\). Hence

\[
s-3\le h^0(X,H-E)\le1.
\tag{13}
\]

For the last inequality, write \(E\equiv mH\), \(m\ge1\). If \(m>1\), the line bundle \(H-E\) has no section. If \(m=1\), a nonzero section of the numerically trivial line bundle has no zero, so the line bundle is trivial and its section space is one-dimensional. This argument applies on the dense ruling locus of a cone as well; its vertex creates no extra hypothesis.

Thus every minimal-degree possibility has \(s\le7\), contradicting \(s>3k+8\ge8\). This proves (3).

## Primitive Calabi–Yau map degree

Return to the strict Calabi–Yau class, and put

\[
d=H^3,\qquad c=c_2(X)H\ge0,
\qquad d=6s-\frac c2.
\tag{14}
\]

On a smooth graph of the complete map write \(p^*H=M+F\), with \(M\) the free moving part, and let \(\delta\) be its generic degree. Then

\[
M^3=\delta a,\qquad
\ell=d-M^3\ge0.
\tag{15}
\]

If the complete system is nonfree, the [base-volume theorem](general-rational-base-volume.md#exact-base-curve-contribution) gives \(\ell\ge1\). Combining (3), (14) and (15) gives the general inequality

\[
\boxed{(4\delta-18)s+\frac32c+3\ell\le17\delta.}
\tag{16}
\]

For \(\delta\ge5\), its coefficient of \(s\) is positive. Hence all these map-degree branches have a bounded primitive cube. This conclusion uses the degree of the actual complete image, without first locating a containing fourfold.

In particular, a genuinely nonfree degree-five map satisfies

\[
2s+\frac32c+3\ell\le85,
\qquad s\le41-\frac34c,
\qquad
\boxed{H^3\le246-5c\le246.}
\tag{17}
\]

A degree-six map, free or nonfree, satisfies

\[
6s+\frac32c+3\ell\le102,
\qquad
\boxed{H^3\le102-2c-3\ell\le102.}
\tag{18}
\]

For a nonfree degree-six map, use the integer image excess \(k\) for a sharper uniform constant. Equations (2), (14) and (15) give

\[
\ell=18-\frac c2-6k\ge1,
\qquad k\le2.
\tag{19}
\]

The theorem therefore gives

\[
\boxed{s\le14,\qquad H^3\le84.}
\tag{20}
\]

More generally, \(17\delta/(4\delta-18)\) decreases for \(\delta\ge5\). Thus every complete primitive map of degree at least five has \(s\le42\) and \(d\le252\), while the nonfree collection has \(s\le41\) and \(d\le246\). The [bounded-volume lemma](numerical-route.md#bounded-volume-lemma) makes these collections algebraically bounded.

## Remaining primitive-map problem

The previous general estimate already bounds the primitive system when its image has dimension at most two and bounds degrees greater than six outside a finite section range. The present argument removes degrees five and six from any unbounded sequence, including their nonfree cases.

An unbounded primitive rank-one sequence must therefore eventually have complete map degree at most four. This still includes birational maps, the complete quasi-étale double-map residual, and genuinely nonfree maps of degree two, three or four. The argument does not assert that these images have bounded degree excess, supply low-genus pencils in those branches, or bound the minimum movable volume in arbitrary Picard rank.

The conductor and base-divisor results for degree six remain valid geometric information. They are no longer needed to keep that branch conditional on a missing pencil theorem.
