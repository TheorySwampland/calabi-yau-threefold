# 自由作用空间的全局分裂

## 结论

存在两个光滑射影 Calabi–Yau 三折叠 $X_1,X_2$，满足：

* 两者的基本群均为 $G=C_4\times C_2$，Hodge 数均为 $(1,9)$。
* 两者的单连通万有覆盖 $Y_1,Y_2$ 都是 $\mathbf P^7$ 中四个二次曲面的光滑完全交，因而属于同一个形变类。
* 两个 $G$ 作用在 $H^2(Y_j,\mathbf Q)$ 上都平凡，且具有相同的有理 $H^3$ 表示：

    $$
    H^3(Y_j,\mathbf Q)\simeq \mathbf Q^{\oplus4}\oplus\mathbf Q[G]^{\oplus16}.
    $$

* 取 $L_j$ 为 $\operatorname{Pic}(X_j)/\mathrm{tors}$ 的正生成元，则

    $$
    (L_1^3,c_2(X_1)L_1)=(2,8),\qquad
    (L_2^3,c_2(X_2)L_2)=(16,16).
    $$

因此 $X_1,X_2$ 不形变等价，甚至不定向微分同胚。这给出负 Euler 数、$H^2$ 平凡作用范围内的实际全局分裂例子：覆盖的形变类、抽象群和有理上同调表示不能唯一确定商的形变分支。

它不产生无限多个分支，也未固定覆盖上的光滑作用或整上同调表示，因而不能反驳有限性命题。这里的新增内容是可直接复现的几何例子和分离它们的整交叉不变量，不只是局部等变形变空间的正余维。

## 来源和构造范围

[Hua, *Classification of free actions on complete intersections of four quadrics*, arXiv:0707.4339v2](https://arxiv.org/pdf/0707.4339)，Table 1，第 9 页，在 $C_2\times C_4$ 行列出了线性作用及扩张群 $(16,3)$ 所给的投影作用。但第 8 页另有“所有八阶作用均线性”的句子，与该表不一致。以下不依赖该句或分类程序，直接给出两个模型及精确计算证书。

伴随文件 [c4c2-action.m2](c4c2-action.m2) 使用 Macaulay2 对两个固定的整数系数模型作有限域计算。复数模型的群矩阵定义在 $\mathbf Z[i]$ 上；取素理想 $(101,i-10)$，其中 $10^2=-1\pmod{101}$。

## 方程

令系数矩阵为

$$
C=\begin{pmatrix}
1&2&3&5&7&11\\
13&17&19&23&29&31\\
37&41&43&47&53&59\\
61&67&71&73&79&83
\end{pmatrix}.
$$

对于下列各模型，给定六个二次式组成的有序列表 $P=(P_1,\ldots,P_6)$ 和 $M=(M_1,\ldots,M_6)$，定义

$$
q_j=\sum_{k=1}^6 C_{jk}P_k\quad(j=1,2),\qquad
q_j=\sum_{k=1}^6 C_{jk}M_k\quad(j=3,4),
$$

并令 $Y=V(q_1,q_2,q_3,q_4)\subset\mathbf P^7$。

### 线性模型

坐标按 $(a_0,a_1,b_0,b_1,c_0,c_1,d_0,d_1)$ 排列。取

$$
A_1=\operatorname{diag}(1,1,i,i,-1,-1,-i,-i),\qquad
B_1=\operatorname{diag}(1,-1,1,-1,1,-1,1,-1).
$$

它们在 $\operatorname{GL}_8$ 中生成 $C_4\times C_2$，投影化仍为同一个群。取

$$
\begin{aligned}
P&=(a_0^2,a_1^2,c_0^2,c_1^2,b_0d_0,b_1d_1),\\
M&=(b_0^2,b_1^2,d_0^2,d_1^2,a_0c_0,a_1c_1).
\end{aligned}
$$

$A_1$ 在 $P,M$ 上分别取特征值 $+1,-1$，而 $B_1$ 在两者上均为 $+1$。因此四个方程定义的零点集为 $G$ 不变。

### 投影模型

坐标按 $(x_0,x_1,y_0,y_1,z_0,z_1,w_0,w_1)$ 排列。取

$$
A_2=\operatorname{diag}(1,1,-1,-1,i,i,-i,-i),\qquad
B_2(x,y,z,w)=(y,x,w,z).
$$

其中每个字母代表两个坐标。它们满足

$$
A_2^4=B_2^2=I,\qquad A_2B_2=-B_2A_2.
$$

故在 $\operatorname{PGL}_8$ 中生成 $G=C_4\times C_2$。取

$$
\begin{aligned}
P={}&(x_0^2+y_0^2,\ x_0x_1+y_0y_1,\ x_1^2+y_1^2,\ z_0w_0,\ z_0w_1+z_1w_0,\ z_1w_1),\\
M={}&(x_0y_0,\ x_0y_1+x_1y_0,\ x_1y_1,\ z_0^2+w_0^2,\ z_0z_1+w_0w_1,\ z_1^2+w_1^2).
\end{aligned}
$$

同样，$A_2$ 在 $P,M$ 上分别取特征值 $+1,-1$，$B_2$ 均取 $+1$，所以方程不变。

## 光滑性和自由性的精确证书

在 $\mathbf F_{101}$ 上，脚本对两个模型均得到

```text
dimension=4, degree=16
singular cone dimension=0
fixed (0,1) cone dimension=0
fixed (1,0) cone dimension=0
fixed (1,1) cone dimension=0
fixed (2,0) cone dimension=0
fixed (2,1) cone dimension=0
fixed (3,0) cone dimension=0
fixed (3,1) cone dimension=0
```

这里 `dimension` 是齐次坐标环的 Krull 维数。奇异锥由四个方程加 Jacobian 的四阶子式定义；固定锥由四个方程加矩阵 $(v\mid A^aB^bv)$ 的二阶子式定义。齐次锥维数为零表示其射影化为空，计算控制的是代数闭包上的点，不只是有限域有理点。

模 $101$ 的四个方程为余维四的光滑完全交。其在 $\mathbf Z[i]$ 上的射影模型，在上述素理想附近由局部完全交判据及光滑性开放性得到光滑族。更具体地，Jacobian 坏点闭集的射影像是闭的且不含该素理想，故也不含泛点；同理，七个固定点闭集的射影像均不含泛点。因此所写的相同整数方程在特征零也给出光滑的四个二次曲面完全交，并且 $G$ 自由作用。

由伴随公式及 Lefschetz 定理，两个 $Y_j$ 都单连通，$K_{Y_j}\simeq\mathcal O_{Y_j}$，$H^1(\mathcal O_{Y_j})=H^2(\mathcal O_{Y_j})=0$，且 $\operatorname{Pic}(Y_j)=\mathbf Z H_j$，其中 $H_j=\mathcal O_{Y_j}(1)$。光滑四个二次曲面完全交的参数空间是 Grassmann 簇中非空开集，故两个覆盖形变等价。

自由有限作用由全纯 Lefschetz 公式必保持体积形式：每个非单位元 $g$ 满足 $1-\operatorname{Tr}(g\mid H^3(\mathcal O_Y))=0$。所以光滑商 $X_j=Y_j/G$ 仍为严格 Calabi–Yau 三折叠，且基本群恰为 $G$。

## 下降指数

定义 $d_j$ 为 $q_j^*\operatorname{Pic}(X_j)$ 在 $\operatorname{Pic}(Y_j)=\mathbf ZH_j$ 中的正指数，即

$$
q_j^*\bigl(\operatorname{Pic}(X_j)/\mathrm{tors}\bigr)=\mathbf Z(d_jH_j).
$$

自由群作用的线丛下降等价于线性化。在线性模型中，$\mathcal O(1)$ 有给定矩阵的 $G$ 线性化，因此 $d_1=1$。

在投影模型中，$\mathcal O(1)$ 的任意两个生成元提升，均只能由 $A_2,B_2$ 乘上标量得到；交换子仍为 $-I$，因此不可能成为交换群 $G$ 的线性表示。这也排除 $H_2=\mathcal O_{Y_2}(1)$ 上的线性化：若存在，便会在线性空间 $H^0(Y_2,H_2)$ 上给出实现原投影作用的线性表示，而限制映射 $H^0(\mathbf P^7,\mathcal O(1))\to H^0(Y_2,H_2)$ 是同构。

另一方面，平方线丛上的提升交换，且分别满足四次方、二次方为恒等的关系。因此 $2H_2$ 可以下降，$d_2=2$。等价地，$H_2$ 的线性化障碍是 $H^2(G,\mathbf C^*)$ 中的非零二阶类。

对于四个二次曲面完全交，

$$
c(T_Y)=\frac{(1+H)^8}{(1+2H)^4},\qquad
H^3=16,\qquad c_2(Y)=4H^2,\qquad e(Y)=-128.
$$

由于 $q_j^*L_j=d_jH_j$，有限 étale 覆盖的交叉公式给出

$$
L_j^3=\frac{16d_j^3}{8}=2d_j^3,\qquad
c_2(X_j)L_j=\frac{64d_j}{8}=8d_j.
$$

$L_j$ 由有限覆盖拉回为 ample，因而自身 ample。所得正生成元三次自交为 $2$ 和 $16$；这是整上同调环及复定向决定的不变量，不能在光滑形变中改变。这一分离不依赖保持四个二次曲面的嵌入，也不依赖保持群的参数化。

## 有理表示和局部维数

$b_2(Y)=1$，$b_3(Y)=132$，且自由作用在 $H^0,H^2,H^4,H^6$ 上均平凡。因此拓扑 Lefschetz 公式给出

$$
\operatorname{Tr}(g\mid H^3(Y,\mathbf Q))=4\qquad(g\ne1).
$$

该特征标恰为 $4\cdot\mathbf1+16\cdot\mathrm{reg}_G$，从而两个作用的有理 $H^3$ 表示相同。转移给出商的 $b_3=20$，故两个商均有 $(h^{1,1},h^{2,1})=(1,9)$、$e=-16$。

覆盖的 Kuranishi 维数为 $65$，每个等变 Kuranishi 基维数为 $9$，余维为

$$
65-9=56=\frac{128}{2}\left(1-\frac18\right).
$$

但与仅有此局部余维计算不同，上述 $d=1,2$ 区分了真正不同的全局商形变分支。要讨论一个固定光滑作用的固定点集连通性，或所有此类分支的有限性，仍需额外论证。
