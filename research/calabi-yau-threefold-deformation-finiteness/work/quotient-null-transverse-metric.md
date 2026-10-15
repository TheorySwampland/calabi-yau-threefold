# 闭 pencil 的横向中性度量

## 范围

本文接受第 30 批的 [完整 pencil](quotient-null-full-pencil.md) 与 [可测余标架](quotient-null-ac-coframe.md)，不复核它们。记真实 Green pencil 为

\[
\mathcal L_x(M)=i\sum_{j,k=1}^2M_{jk}a_j\wedge\overline{a_k},
\qquad M\in\operatorname{Sym}_2(\mathbb R),
\]

其中在共同载体 \(E\) 上 \(a=a_1,b=a_2\) 复线性独立，\(a,b\in L^2\)，且余标架只差一个共同的 \(U(1)\) 相位。以下取保持 Lorentz 定向的有限指标子群，为每个作用元素分别选取一个 \(SL_2(\mathbb R)\) 提升；不假设这些选择构成群同态，提升的符号由共同相位吸收。

新的实际结论是：pencil 本身给出一个全局可测、系数为 \(L^1\) 的不变退化对称张量，在 \(E\) 上有实符号 \((2,2,0,0)\)，核正是共同零指数线。在任何已经存在的光滑非退化开片上，这个张量是中心叶空间上的 hypersymplectic 中性度量的拉回。这个结论不产生这样的开片，也不把中心分布升级成全纯子丛。

## 不变张量

定义复 Hermitian 张量与其实部

\[
h_N=i\bigl(a\otimes\overline b-b\otimes\overline a\bigr),
\qquad
g_N=2\operatorname{Re}h_N.
\tag{1}
\]

在 \(X\setminus E\) 上置零。共同相位不改变 (1)，所以这个定义与所取可测余标架无关。

写

\[
a=p+iq,\qquad b=r+is
\]

为实余向量，则

\[
g_N
=2\bigl(p\otimes s+s\otimes p-q\otimes r-r\otimes q\bigr).
\tag{2}
\]

因此 \(g_N\) 在实四维商 \(T_xX/K_x\) 上非退化且有符号 \((2,2)\)，其中

\[
K_x=\ker a\cap\ker b
\]

视为实二维子空间。它也满足

\[
g_N(Ju,Jv)=g_N(u,v).
\]

这一点只说它在每一点与原复结构相容，不表示原复结构能下降到中心叶空间。

由 Cauchy–Schwarz，任意固定背景范数下有

\[
|g_N|\leq C\bigl(|a|^2+|b|^2\bigr),
\]

故 \(g_N\) 的系数属于 \(L^1\)。无需倒数振幅、夹角下界或中心度量的对数可积性。

若 \(g\) 属于上述有限指标子群，余标架变换式具有形式

\[
g^*\binom ab
=e^{i\theta_g}\,S_g\binom ab,
\qquad S_g\in SL_2(\mathbb R),
\tag{3}
\]

其中改变作用约定只会把 \(S_g\) 换成其逆或转置。对任意实二维行列式为一的基变换，交替张量

\[
a\otimes\overline b-b\otimes\overline a
\]

保持不变。因此

\[
g^*g_N=g_N
\tag{4}
\]

作为可测张量几乎处处成立。共同载体及其补集的不变性保证置零后的全局公式仍成立。

这里得到的是中性度量，而非正定横向度量；双曲指数 \(\pm\frac12\log\lambda\) 与 (4) 完全相容。

## 光滑开片上的下降

设 \(O\subset E\) 是 pencil 光滑且处处非退化的开片。局部取光滑余标架，并记

\[
U=i a\wedge\overline a,
\qquad
V=i b\wedge\overline b,
\qquad
C=i\bigl(a\wedge\overline b+b\wedge\overline a\bigr).
\]

这三个形式闭合。令

\[
\omega_0=U+V,\qquad
\omega_1=U-V,\qquad
\omega_2=C.
\tag{5}
\]

它们满足

\[
\omega_0^2=-\omega_1^2=-\omega_2^2=2U\wedge V\neq0,
\qquad
\omega_i\wedge\omega_j=0\quad(i\neq j).
\tag{6}
\]

形式 \(\omega_0\) 的核为实二维分布 \(K\)。因为 \(d\omega_0=0\) 且秩恒定，Cartan 公式给出 \(K\) 的可积性。它是 \(J\)-不变的，所以每个局部叶是浸入的复曲线；这不要求分布作为子丛全纯。

对任何沿 \(K\) 的光滑实向量场 \(Z\)，三个形式都满足

\[
\iota_Z\omega_j=0,
\qquad
\mathcal L_Z\omega_j
=\iota_Zd\omega_j+d\iota_Z\omega_j=0.
\tag{7}
\]

所以在局部实叶空间 \(\pi:O_0\to B^4\) 上，有唯一的闭二形式 \(\bar\omega_j\) 满足 \(\omega_j=\pi^*\bar\omega_j\)。它们均非退化并满足 (6)。

这种闭三元组定义 hypersymplectic 结构，其度量符号为 \((2,2)\)，holonomy 包含于 \(SU(1,1)\)。这里使用的是 Hitchin 在 [《A Teichmüller space for negatively curved surfaces》§6.2，式 (7)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.12502) 陈述的三闭形式判据。它是通常 hyperkähler 构造的中性版本；相应度量 Ricci-flat，但一般不平坦。

本例中该度量正是 (2) 的下降，可在任一点由实余标架 \((p,q,r,s)\) 直接验证：令 \(g_N(A_j\cdot,\cdot)=\omega_j\)，则

\[
A_0^2=-I,\qquad A_1^2=A_2^2=I,
\qquad A_0A_1=-A_1A_0,
\]

并且第三个算子由前两个的乘积确定，符号由 (5) 的顺序决定。相应体积形式为 \(U\wedge V\)。这同时给出度量对三元组的代数恢复，故 (7) 也推出

\[
\mathcal L_Zg_N=0.
\tag{8}
\]

因此中心 holonomy 在各局部实横截面之间是这个中性度量的局部等距映射。此处的 holonomy 是中心叶状结构的 holonomy；它不等同于三维复流形的全纯坐标变换。

还可精确识别 [曲率笔记](quotient-null-pencil-curvature.md) 中的联络。该笔记通过沿中心的 \(SU(1,1)\) 规范变换，使实余标架及矩阵联络 \(\mathcal B'\) 都下降到 \(B^4\)，并有

\[
dc'=\mathcal B'\wedge c'.
\]

这个 \(SU(1,1)\) 作用在两行 \((p,q)\)、\((r,s)\) 上同时作实行列式为一的变换，故保持 (2)。因此 \(-\mathcal B'\) 是度量相容且无挠的联络，必为上述中性度量的 Levi–Civita 联络。按曲率笔记的符号约定，其 Riemann 曲率矩阵为

\[
-\bigl(d\mathcal B'-\mathcal B'\wedge\mathcal B'\bigr).
\]

这说明曲率笔记的三个实曲率参数确实是横向中性曲率；它们不等同于原复三维 Kähler 度量的曲率。

## 零锥与群作用

对每个 \([u:v]\in\mathbb{RP}^1\)，闭秩一形式

\[
T_{u,v}=i(ua+vb)\wedge\overline{(ua+vb)}
\]

在 \(O\) 上有实四维核，包含 \(K\)。其核分布可积且 \(J\)-不变，局部叶为复曲面。

下降到 \(B^4\) 后，\(\ker T_{u,v}/K\) 是 \(g_N\) 的一个完全零二维平面：若 \(u,v\neq0\)，平面上的关系 \(ua+vb=0\) 直接使 (1) 为零；端点情形同样成立。它们构成 hypersymplectic 三元组的圆族零曲面叶状结构。

这使每一条 Green 零射线在光滑开片上的几何含义具体化：它选出横向中性几何中的一个零平面族。共同中心是所有这些曲面族的交线。

群元素在不同光滑开片之间以 Lorentz 变换作用于 (5)。该变换保持 (6) 及其规范化，因而保持 \(g_N\)。换言之，已知的可测常值横向射影余循环在存在光滑开片时提升为局部中性等距作用。

## 实际边界

可测张量 (1) 的存在是实际残余分支的无条件结论；叶空间、Levi–Civita 联络和上述光滑等距陈述只用于已知光滑非退化开片。

这个构造不解决三个问题：共同载体是否含有这样的开片，中心叶是否组成全纯子丛，以及实叶空间能否紧致化为全局商。尤其不能把中性等距性换成正定等距性，再利用紧致等距群排除双曲元素。

[曲率笔记](quotient-null-pencil-curvature.md) 给出了中心分布全纯的精确额外条件。闭三元组使其真实中心 holonomy 保持横向中性度量，但允许原复结构沿中心发生变化；平坦的变周期模型已经展示这种可能性。
