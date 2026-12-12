# Vizing 猜想的双四情形与四五部分结果

**两个因子的支配数都为 4 时，Vizing 不等式已有可复验的计算机辅助证明。** 支配数为 4 和 5 时，目前只排除了部分反例。一般 Vizing 猜想仍未解决。

对有限简单无向图，记 $\gamma(G)$ 为图 $G$ 的支配数，$G\square H$ 为两图的笛卡尔积。

## 浏览与下载

| 材料 | 内容 |
| --- | --- |
| [中文归约与 SAT 编码说明](docs/reduction-4-4.md) | 205 个模板的枚举依据、编码约束和从头复现命令 |
| [模式生成](catalog.py) · [DIMACS 编码](encode.py) | 生成占位模式并构造各模式的 SAT 公式 |
| [原始求解核验记录](official_verified.jsonl) · [精简证书核验记录](trimmed_verified.jsonl) | 逐项记录公式哈希、求解器结果和相应证书哈希 |
| [下载轻量复现包（约 27 KB）](downloads/vizing_4_4_repro.zip?raw=true) | 中文说明、生成代码与原始求解核验记录 |
| [下载证书完整版（约 15 MB）](downloads/vizing_4_4_certificates.zip?raw=true) | 含全部 205 份经复核的精简 DRAT 证明，可直接回放 |
| [四五漏层分支的说明与核验](four-five/omitted-coordinate/README.md) · [下载原始复现包（约 1 MB）](downloads/vizing_4_5_omitted_coordinate.zip?raw=true) | 6 组 CNF 与 DRAT 证书、哈希、逐项记录和独立枚举程序 |
| [四五满投影证书与大阶边界](four-five/full-projection/README.md) | 六个复现包、958 份 DRAT 证书及组合归约 |
| [一般参数下的投影限制](docs/projection-bounds.md) | 漏层筹码抽样、配对加强及单点行的双侧条件 |

## 双四情形：$\gamma(G\square H)\ge16$

1. **把反例归约到有限范围。** 假设乘积图有一个至多 15 点的支配集 $D$。若沿 $H$ 坐标有一个完全空的层，那么沿 $G$ 坐标的每行都要至少选一点。只选一点的行，其所选点的列坐标必与空层坐标在 $H$ 中相邻。若 $G$ 中某顶点的整个闭邻域都对应这种行，利用 $\gamma(H)=4$，可选一列同时避开空层坐标和该顶点所在行唯一选点的列坐标的闭邻域。对应格既无法被本行的选点支配，也没有相邻行在这一列选点。因此多选点的那些行支配 $G$，至少有 4 个，故 $|V(G)|+4\le |D|\le15$。当 $|V(G)|\le11$ 时，[Mika Han 的小阶定理](https://zenodo.org/records/24539624)已排除反例。交换两边同理。于是反例的两图各有 **12 到 15 个顶点**，且 $D$ 在两个坐标上都满射。
2. **穷举 205 种占位模式。** 将 $D$ 补至 15 点，把每个选点视为对应行与列之间的一条二部图边，再按行列重标号去重。205 这一计数曾用两种方法核对。对每个模式，以两个因子的边为未知量，要求每个未选格都被支配，并且任意三个顶点都无法支配其所在因子。其他约束及其成立理由见[中文归约与 SAT 编码说明](docs/reduction-4-4.md)。
3. **回放不可满足证书。** 205 个公式均为 UNSAT，逐项记录中无超时或未知项，原始证明均通过 DRAT-trim。完整包附带的是这些证明的精简版及其回放记录。研究汇总还记载了对双四证书的独立检查，以及对 Han 提供的 778 份证书的重验。这两个 ZIP 的可复验范围是双四的 205 个 SAT 实例。Han 的小阶定理是归约的前提，用于确认其图目录完整性的十亿图普查未由本项目重跑。

## 双四证书回放

在 Linux 或 WSL 中解压完整版，并进入解压目录。下面的命令需要 Python 3.10+、Git 和 C 编译器。

```sh
git clone https://github.com/marijnheule/drat-trim.git
git -C drat-trim checkout 2e3b2dc0ecf938addbd779d42877b6ed69d9a985
cc -O2 drat-trim/drat-trim.c -o drat-trim-check
python3 verify_supplied.py --checker ./drat-trim-check --only 34
python3 verify_supplied.py --checker ./drat-trim-check
```

第一条 Python 命令只检查编号 34 的实例，应输出 `VERIFIED 34`。第二条检查编号 0 至 204 的全部实例。脚本重新生成 CNF，先核对公式和证书各自的 SHA-256，再调用 DRAT-trim。2026 年 12 月 10 日使用上述版本的 DRAT-trim 在 WSL Ubuntu 中回放，205 项全部通过。仅生成目录或从头求解时，参阅[中文归约与 SAT 编码说明](docs/reduction-4-4.md)末尾的复现命令。

## 支配数为 4 和 5 的部分结果

- **漏层分支已排除。** 可先将反例归约到两个因子均连通。空层会迫使另一侧各行选点，以每行超过一个的选点数作为整数权重，可对闭邻域的权重建立下界。[四五漏层分支的复现材料](four-five/omitted-coordinate/README.md)覆盖归约中的 6 个有限配置，附有 DRAT 证书，其中一个配置还有独立的直接枚举。
- **至少一个因子有 17 个或更多顶点时，已排除反例。** 分别处理 12–16 阶与 17 阶、17×17，以及含更大因子的情形；小于 12 阶调用已有特例。见[大阶边界的证明与复现范围](four-five/full-projection/README.md)。
- **尚待解决的范围**是两侧均满投影，且两因子都为 12–16 阶；16×16 已用独立证书排除。

另有一项不依赖计算的图族定理。若一个因子是无环元拟阵的基的交图，则 Vizing 不等式对任意有限的另一因子成立。
