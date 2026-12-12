# 四五情形：满投影证书与大阶边界

更新于 2026 年 12 月 12 日。对支配数恰为 4 和 5 的两个有限简单图，结合这些证书和[组合归约](boundary-summary.md)，若至少一个因子有 17 个或更多顶点，就有 $\gamma(G\square H)\ge 20$。剩余候选的两因子均为 12–16 阶，且 16×16 已排除。**这不是整个四五情形或一般 Vizing 猜想的证明。**

## 证书范围

表中计数是对应压缩包携带并通过回放的 DRAT 证书数，不是所有原始占位模板数。一部分模板已由组合论证排除。对于两个不等阶因子，表中已计入两种支配数方向。

| 因子阶数 | 复核的证书 | 压缩包 |
| --- | ---: | --- |
| 12×17、17×17 | 290 + 3 | Vizing-4-5-12x17-reproducibility.zip |
| 13×17 | 170 | Vizing-4-5-13x17-reproducibility.zip |
| 14×17 | 228 | Vizing-4-5-14x17-reproducibility.zip |
| 15×17 | 124 | Vizing-4-5-15x17-reproducibility.zip |
| 16×17 | 60 | Vizing-4-5-16x17-reproducibility.zip |
| 16×16 | 83 | Vizing-4-5-16x16-reproducibility.zip |

六个包合计 **958** 份证书。压缩包及 [SHA-256 校验表](SHA256SUMS)对应 [GitHub Release](https://github.com/kumikodesu/vizing-reproducibility/releases/tag/vizing-4-5-boundary-2026-12-12)。原仓库的[漏层分支](../omitted-coordinate/README.md)和双四情形证书不重复计入。小于 12 阶的结论依赖[边界说明所列的已有特例](boundary-summary.md)，没有在这六个包里重新执行 Han 的图目录普查。

## 如何复验

1. 把六个 ZIP 和校验表下载到同一目录，执行 `sha256sum -c SHA256SUMS`。
2. 每个包解压到各自的空目录，遵循包内 `README.md`。最早的包需要从本仓库补足 `encode.py` 和 `catalog.py`，解压后按包内给出的哈希核对；固定来源为提交 `12961c66099fc2de80515616eb651b46d49bd908`。
3. 回放时不必重新运行求解器。各包内回放脚本重建 CNF、核对输入和证书的哈希，再用 DRAT-trim（`2e3b2dc0ecf938addbd779d42877b6ed69d9a985`）逐项验证。12×17 包另有漏层复核脚本，`order17/` 是三份 17×17 证书的子包。
4. 把组合论证与机器证书分开审查：证书只证明重建的公式不可满足，不能代替占位模板完备性、解析筛除或小阶基线的证明。

另见[一般参数下的投影限制](../../docs/projection-bounds.md)，该笔记不作为本表任何 SAT 结论的输入。
