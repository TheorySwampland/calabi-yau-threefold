# 审阅交接

2026-12-12 UTC。此文件供仓内恢复，未列入匿名清单。稿件和审阅入口在 [README.md](README.md)。本目录为唯一改写范围，未改变研究单元、控制面、数学端或比较仓。沿用私有仓原有同步设置，未自行推送、上传或发布。

## 数学底本

* [控制面](https://github.com/ACACIA0047/research-task/blob/main/problem/cy3-2/status.toml) 以研究任务仓 `04c8d54a0360cb69a1a367f75580c1c4d5343076` 为记录锚点，仍是 `Partial`。旧单元 [第三单元结果](../../research/calabi-yau-threefold-hodge-bounds-3/output/result.md) 的数学版本为 `c99777d0022a745a1a16983f1bd947eb0161e86a`。辅助三次自交数上界不能单独控制伴随体积。
* 原题以 Theoretical Physics Research Atlas 第 2 题（`a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`）为准。将第三单元与比较仓题面各四处固定提交链接还原后，均与本地缓存及原始题面逐字节一致。指纹见 [PRIOR.md](PRIOR.md)。
* 本稿直接改编[连续稿](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0002-calabi-yau-threefold-hodge-bound/attempt/20261211-atlas-2-intrinsic-bound/manuscript.tex)。数学稿提交 `9ebdbad14b8e879e62d1b4db288e988107536f52`，交接提交 `eae0e8c1a95882c4f2c750605f83f510dbf9ccbe`。后者更新[入口](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0002-calabi-yau-threefold-hodge-bound/attempt/20261211-atlas-2-intrinsic-bound/ATTEMPT.md)、[分篇记录](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0002-calabi-yau-threefold-hodge-bound/attempt/20261211-atlas-2-intrinsic-bound/proof.md)和[复核边界](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0002-calabi-yau-threefold-hodge-bound/attempt/20261211-atlas-2-intrinsic-bound/review.md)，未改连续稿 TeX 或 PDF。已核对这两份底本的 SHA-256 分别为 `04a38c9a679003b587a29c6da0927a50d9204d8f954c04afbafee8a2b3be2b1b`、`76eb56317f8b9b095f06e063bc1ba521393434a80019785859b1520a8dd58b48`。
* [中间 Betti 数审读](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/review/cy3-update.md) 涉及 `7d8bfa2`、`3e021b2`。[伴随模型审读](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/review/cy3-adjoint.md) 与[混合估计审读](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/review/cy3-mixed.md) 主要涉及 `747a82d`，另核 `a85b82d` 的相应变化。它们未覆盖 `475f611` 后的简化全链。三份记录的实际指纹与交接稿 [review.md](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0002-calabi-yau-threefold-hodge-bound/attempt/20261211-atlas-2-intrinsic-bound/review.md) 相符。
* 先前[条件中间界](../../research/calabi-yau-threefold-hodge-bounds-2/work/conditional-top-form-hodge-bound.md) 见 `535f63be490220aa2c32d32dcb444323f30d7892`。两步传递的[早期证明](../../research/calabi-yau-threefold-hodge-bounds/work/minimum-volume-birationality.md) 见 `acdabbb5f118301cc21d6c2f175e611083be700d`。本文不调用 OpenAI 的一般秩定理或数值半丰沛性，也不把早期应用写成新成果。归属与许可见 [NOTICE.md](NOTICE.md)。

## 复核结论

完整肯定解答仍为**未经形式化、待专家审阅的纸面候选**。五个分章组完成数学检查、双语改写和交叉审读，另有一次只读全链反方审读，没有定位到阻断性缺口。外部定理按核对过的版本调用，没有对文献整链背书。

* 以 [MAP.md](MAP.md) 的编号为准。本文 $B_3$ 是 $b_3$ 的上界，和界使用 $(B_3-2)/2$。底本里相同下标曾指 $h^{2,1}$ 上界。本文把原稿第 3 节中的一般纤维范数估计与光滑秩估计单列为引理 3.3、3.4，变形推论顺延为引理 3.5。两次使用引理 3.3 时一般纤维均光滑连通。
* 第 4 节在 $L^2S>0$ 已对每个素曲面成立后，用有效的 $bL-J$ 和有限多个支撑分量给出统一扰动，替代有理逆映射次数论证。$b$ 允许依赖单个模型。
* 第 6 节在 $X\times G$ 上切两次，推得 $q(k/m)^6\le C$。不使用旧稿的平滑、根格或 $b_3$ 界。第 7 节先在共同解消上核对完全线性系的固定部分，再处理生成子系。先主化对角理想，只扣 $ksF_*$，再主化余下基理想。不可把 $F_*$ 换成整个全变换。
* 第 8 节通过混合硬 Lefschetz、直和与连续变形固定符号。第 9 节先在公共核上提升，按第二曲面像分组。原簇极化归一化后，推前系数要同步缩放。第 10 节的 $B_i$ 沿用伸长前的定义，式 (10.6) 仅为交数消项。固定 $R$ 后才让 $r$ 增大。
* [比较题面](https://github.com/ACACIA0047/research-atlas-comparator/blob/main/lean/ResearchAtlas/Atlas0002CalabiYauThreefoldHodgeBound/Challenge.lean) 与 [status.toml](https://github.com/ACACIA0047/research-atlas-comparator/blob/main/problem/0002-calabi-yau-threefold-hodge-bound/status.toml) 以 `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b` 为锚，和后续抽查的 `41b69a05b610ec9399c26c761bac8edb16fb6721` 在本题声明、定义、基础定义及题目记录上没有差异。声明的 Git blob 为 `c2fd025d29ddda53c9bc4da02cf3f34c0b6b74c1`。两条通过记录均审核题意，证明项仍为 `sorry`。已有 `Definition.olean` 和 `Challenge.olean`，只据文件存在性记录，未据此断言版本一致或解答已编译。本次未运行 Lean、Lake 或 Comparator。

## 交付

本版取代 `acec9a6`。题库为私有，匿名稿只保留第 2 题题名、版本和独立陈述。原文链接指向公开文献。四份 PDF 各有 `a722fedb` 这一文字版本号，没有题库外链。两版论文各有 35 个不同的外链，两份说明各有 6 个。仅有的 GitHub 外链是 OpenAI 的两篇固定版原稿。仓内历史不随匿名材料分发。

中文论文 35 页，英文论文 39 页，重要性说明各 2 页。最终日志无缺字、溢出、未决引用或警告。两版逐章匹配 178 组陈列式、1877 处行内式、59 个标签和 33 条文献，定理与引用编号相同。中文论文与说明分别按源文顺序提取了 22067 和 1073 个汉字。已核 PDF 匿名元数据、字体嵌入、链接集合及导出目录文件名。

本机以 `latexmk` 的引擎指令和本地定理宏包生成交付 PDF。另在空的个人 TeX 树和空的用户配置目录下从导出材料复编，四项均未加载 `latexmk` 配置，均使用 `amsthm` 备用定义。四份复编 PDF 的页数和 `pdftotext -raw` 提取的全文与交付版逐份相同。不同定理环境生成的 PDF 字节并不相同。共享锁和低优先级按单份编译施加，未嵌套。

匿名压缩包 `output/review.zip` 与独立目录 `output/review/` 为本机生成的同一份审阅包，不重复纳入版本库。ZIP 解包后从包内重新打包，字节一致。包内没有本文件，完整依赖仅为清单所列文件、清单及复现说明所列的通用软件。

* 清单 SHA-256 为 `03de81b24b16e927d9adc9ade41815546914b43dea1c8e6228bcde821994ad31`，属交付时的已提交树；此后撤销全机锁只更新了清单中 `build.sh` 与 `README.md` 两行。
* ZIP SHA-256 为 `6356285fce658977ceaf2c819bc33e464df39db912b1b6493cde8b6cd2ec7c31`。

## 恢复

在本目录执行。检查原件只需第一条。第三条核对新编译产物。末条导出新目录和 ZIP，两份目标均需尚未存在。在新检出的工作树上，可将两处 `.work/review-next` 替换为 `output/review` 以恢复上述本机入口。

```sh
uv run --no-project python -B check.py --pdf
./build.sh --magic
uv run --no-project python -B check.py --build
uv run --no-project python -B check.py --export .work/review-next --archive .work/review-next.zip
```

匿名交付只含 [MANIFEST.sha256](MANIFEST.sha256) 列出的 46 个文件及清单本身。仓内交接、上级 Git 历史、编译日志、SyncTeX、临时文件和参考原文均不在其中。交付 PDF 的摘要在 [SHA256SUMS](output/pdf/SHA256SUMS)。如需查找最后一次稿件提交，在本目录使用 `git log -1 --oneline -- MANIFEST.sha256`。
