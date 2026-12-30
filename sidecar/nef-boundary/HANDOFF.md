# 审阅交接

本文件仅留在仓内，已排除在匿名清单和 Git 导出之外。稿件提交 `b6160b6215eb04fd260569567fdfa57a9d4684a1`，题目为《Calabi–Yau 三维簇的有理 nef 边界与可达终点》。[总入口](README.md) · [证据映射](MAP.md) · [文献核对](PRIOR.md) · [许可](NOTICE.md)

## 审阅范围

* 本稿独立陈述的主张是定理 1.1 和 1.3。光滑部分只需一端，终点分类需要任意 Weil 素除子的下界、相邻极化的属估计、绝对喷射和两个端点分别取极限。定理 3.1、6.1、7.1 是证明中可独立读的几何估计。引理 8.1 是反证内部的陈述。第 9 节的零泛函分类来自 Oguiso–Sakurai。
* 第 10 节先只沿大有理边界作实际收缩。遇到立方为零的类，先拉回到原光滑模型，所以 (S) 只需预印本对光滑来源上该类的特例。转成变形有限性还单列 (F) 与 (V)，另引 Birkar 推论 1.6。**秩一原始 ample Cartier 生成元的立方没有统一上界证明。** 目标允许非 $\mathbf Q$-factorial 及正维奇异集，光滑秩一本身也包含在内。
* [相邻稿](../threefold-hodge-bound/README.md) 取本仓 `0a8a991f2e61e7e0fd56075116f56fad55f902b7`，并对照其[连续底稿](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0002-calabi-yau-threefold-hodge-bound/attempt/20261211-atlas-2-intrinsic-bound/manuscript.tex) `9ebdbad14b8e879e62d1b4db288e988107536f52` 及 `eae0e8c1a95882c4f2c750605f83f510dbf9ccbe` 的整理。该稿是第 2 题候选证明。本文与其共用部分排版、编译和检查代码，均说明 OpenAI 对角线来源。本文未复用其数学结论，没有重复提出 Hodge 上界或声称优先权。
* 纸面推导供 Owner 审阅。没有开 Lean 编译、证明重放或 Comparator 验收。外部未独立核准的手稿保留文献身份及具体用途。本次未定位到需要撤下两项主张的致命缺口。

## 版本与来源

* [问题登记](https://github.com/ACACIA0047/research-task/blob/main/problem/cy3-56/status.toml) 与[此前评估](https://github.com/ACACIA0047/research-task/blob/main/problem/cy3-56/review.md) 为 `04c8d54a0360cb69a1a367f75580c1c4d5343076`。登记为 Partial。[本地原题](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0056-calabi-yau-threefold-deformation-finiteness/problem.md) 和官方 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5` 的文件对象相同。最新逐项核对及文献修正写入 [PRIOR.md](PRIOR.md)。
* [本仓旧单元](../../research/calabi-yau-threefold-deformation-finiteness-3/ENTRY.md) 以 `82c442eae87668790e0afd82f610fde7358cef9d` 为准。[实际态射与次数传递](../../research/calabi-yau-threefold-deformation-finiteness-3/work/nef-rank-reduction.md) 第 32–93 行及[零泛函与 Klein 选择](../../research/calabi-yau-threefold-deformation-finiteness-3/work/core-chern-cone.md) 第 107–165 行与本稿起笔时一致。未采用中断交接中的开放推断或奇异曲线中心上的通用负界。
* [本轮入口](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261211-primitive-degree-and-model/ATTEMPT.md) 在写作期间持续更新。小面积曲线版 `8c1a2d6c453776af667f69d466e39d7e8b1b23a9`，结式及光滑版 `bff3bb550eb24c29697d3d07c6b6d27aa0bf674b`，奇异终点版 `55f340054981499e2584c55a2303f0c2125a4c40`。本文采用 `b270ee21a87015c479442bebaa26d07cde64843c` 修订后的终点证明，包括对全部仿射群元求积、不动集与其单位连通分支的区别、非负泛函在内点消失后的结论。
* 后续已查至 `8fe6a515dc27f0e18763e5f5e56db1abefb3a9ac`。新增了秩一 Weil 极化、ADE、曲线与铅笔、多点喷射和极限、覆盖及 flop 链等推导。与 `b270ee21` 相比，下表所用证明文件均未改动。后续结果没有被当作已确证输入，也不从有效或很充沛推出统一度数。
* [交付复核](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/review/cy3-56.md) 读取时 SHA-256 为 `6dcc0232894b300b4ce3b3e970725eba4ba9961188cf6214dfe16f7e4ef0d635`。这是以三次原稿及第 2 题候选为对象的纸面复核，未认证外部半丰沛性证明。
* [正式陈述](https://github.com/ACACIA0047/research-atlas-comparator/blob/main/lean/ResearchAtlas/Atlas0056CalabiYauThreefoldDeformationFiniteness/Challenge.lean)、[定义](https://github.com/ACACIA0047/research-atlas-comparator/blob/main/lean/ResearchAtlas/Atlas0056CalabiYauThreefoldDeformationFiniteness/Definition.lean)、[状态](https://github.com/ACACIA0047/research-atlas-comparator/blob/main/problem/0056-calabi-yau-threefold-deformation-finiteness/status.toml) 和[复核](https://github.com/ACACIA0047/research-atlas-comparator/blob/main/problem/0056-calabi-yau-threefold-deformation-finiteness/review.toml) 查至 `6075d18f74b1de0a0e95d4037415c7732f467233`，所涉路径末次提交 `734bec80a6549cd948819f07436cf4fadd117616`。两个 pass 都是陈述复核。第 56 题证明体为 `sorry`。本稿的几何定理没有已编译或验收证明记录。

## 数学底稿映射

以下文件均相对于[本轮工作目录](https://github.com/TheorySwampland/research-atlas-cache/tree/main/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261211-primitive-degree-and-model/work)，行号依 `b270ee21`。同名文件的工作树可能继续演化，复读时以提交为准。

| 成稿 | 底稿 | 采用范围 |
| --- | --- | --- |
| §1，§2，§6.2 | `core.md` 23–67，`smooth.md` 5–63，`slice.md` 25–43 | 内外侧消没、平面逼近、单调性。未采用早期秩四分类所用的 Smith 定理。 |
| §2.1 前的引理 2.1，§3 | `movable-wall.md` 15–44，`pullback.md` 1–92，`birational.md` 42–94，`support.md` 24–61，`chern.md` 49–63 | 自由倍数到嵌入，符号提升，自反延拓，Frobenius 原像与逐步极点比较。只取线丛系数情形。 |
| §4 | `pullback.md` 93–110，参照 `seshadri.md` 1–74 | 使用相邻极化版本。光滑情形也走同一路径，不必另证一般覆盖族的整体纤维化判据。 |
| §5，§6 | `resultant.md` 1–140，`terminal.md` 14–54 | 行列式与总消失阶、结式、曲线斜率、曲面覆盖上外在喷射和有理陈数。 |
| §7，§8 | `weil.md` 1–124，`slice.md` 1–174 | 导子、相反符号小模型、三次端点的格点和整平面。平面两列独立也可用两不同实根直接证明。 |
| §9 | `terminal.md` 55–93 及本仓 `core-chern-cone.md` | 两端取极限、Lu–Taji、椭圆子簇与除代数、既有分类、立方 294。 |
| §10 | `terminal.md` 91–95，本仓 `nef-rank-reduction.md`，原题 | 区分无附加假设的停止结论和三项额外条件下的充分归约。 |

## 恢复

四份审阅 PDF 的 SHA-256 见 [SHA256SUMS](output/pdf/SHA256SUMS)。论文中文 25 页、英文 28 页，重要性说明各 2 页。两版共用 35 条文献。主稿每版有 33 个不同外链，说明每版有 7 个。两种语言各有 93 个陈列式、1,088 处行内公式、87 个标签。已核对正文与说明的公式、引文定位、编号和字体嵌入，终轮日志无警告、缺字或溢出。按要求没有逐页目检。

本机按 `latexmk` 引擎指令和定理宏包生成，复编逐字节一致。另一份从匿名目录在空白用户配置和个人 TeX 树下用显式 XeLaTeX 及 `amsthm` 备用定义编译。四份页数、编号和 `pdftotext -raw` 全文均与交付版相同。跨排版环境没有要求 PDF 二进制相同。

* 匿名目录 `output/review/` 和压缩包 `output/review.zip` 均为本机生成，未重复跟踪。压缩包内容为 `nef-boundary/` 下 46 个文件，含清单本身。只需导出包内的材料即可独立阅读和复编。
* 清单 SHA-256 为 `c466713a7f838dcd7ef981e2ebdbd9c3269b827ecc4104cf92e405087843ce8b`，属交付时的已提交树；此后撤销全机锁只更新了清单中 `build.sh` 与 `README.md` 两行。ZIP SHA-256 为 `e42907ffd3d5ba371bd6bde0603b56cc77629b57f5e3e15ed65d8e9b35fa72db`。从上述已提交树重新导出的 ZIP 逐字节一致。
* 从本目录执行下列命令。第二条由脚本内部逐份加锁、降优先级，不再外套锁。末条只在两个目标均不存在时使用。已有审阅包可改成新的目标路径。

```sh
uv run --no-project python -B check.py --pdf
./build.sh --magic
uv run --no-project python -B check.py --build
uv run --no-project python -B check.py --export output/review --archive output/review.zip
```

本次仅按路径提交本目录，保留原有私仓自动同步。没有自行推送、发布、上传或改动 remote。交 Owner 审阅。
