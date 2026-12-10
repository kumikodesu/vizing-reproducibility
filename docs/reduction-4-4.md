> 本页保留轻量复现包中的原说明。以下命令在本仓库根目录或解压后的复现包目录运行。

# Vizing 支配数：(4,4) 的有限核验
这份材料核验一个精确的有限命题：对两边阶数均在 12–15 之间的有限简单无向图，若两边支配数都至少为 4，不存在一个不超过 15 点、在两个坐标都满射的笛卡尔积支配集。本程序不是一般 Vizing 猜想的证明，也不独立复核把任意 (4,4) 反例归约到上述范围时引用的小图定理。

## 为什么只需检查 205 个模板
如果反例的支配集不满 15 点，补到 15 点不会丧失支配或坐标满射。令这些点为二部关联图的边；行、列为两侧顶点，没有孤点。它有 d=15 条边，两侧阶数分别 r、s，满足 p=d−r≤3、q=d−s≤3。一个非平凡连通分支若有 e 条边、l 行和 k 列，则 p'=e−l 和 q'=e−k 都非负，且 e≤p'+q'+1。因此 e≤7、l≤4、k≤4。程序无遗漏列举这样的连通二部图（行掩码排序、遍历列置换求规范形），取分支多重集，补单边分支。保留两侧的顺序，共 54 种非平凡连通分支、205 个模板。未把交换行列轴的对称性当作必需前提。

## 每个模板的命题
未知布尔量是两个因子图的边。对任意未占据格，至少有一个同行或同列支配点通过相应因子边与它相邻。对任意一边的三点集，须存在另一个顶点与这三点都不相邻，这是支配数至少为 4 的充要条件。

其余约束如下：
1. 同侧两个顶点若有完全相同的占据坐标，其相互邻接对任一未占据格都无贡献，可删去；删边不会降低支配数。
2. 对每个包含意义下极小、仍覆盖所有行和列的边集 C，以 C 的边作下标，在行图和列图各作真孪生复制。同一行（列）的下标相邻；不同下标的相关端点相邻时，下标也相邻。每个复制图的支配数不小于原因子支配数（投影任一支配集即可）。如果两复制图的并为完全图，第二个包含第一个的补图。Jaeger–Payan 不等式 γ(F)γ(补F)≤|V(F)| 便推出 16≤|C|≤15，矛盾。因此 C 里至少有一对下标，在两复制图都不相邻。
   对这类下标 (i,j)、(h,k)，必须 i≠h、j≠k。原占据图中还必须「第 i 行或第 k 列至少占两点」，以及「第 h 行或第 j 列至少占两点」，否则某个交叉格不可能被支配。这正是 C 类约束。
3. 自同构交换两个互不相连的单边分支。对全部这样的换位，保留字典序不小于其像的解；每条轨道的全局最大解都留下。行和列的重标号必须同时进行。
辅助变量的正向蕴涵足够，因为它们只作「存在见证」之用。

## 复核结果
对全部 205 个模板，官方 CaDiCaL 1.9.5 输出 UNSAT；官方 DRAT-trim 对每个单独的原始 CNF 和 DRAT 证明都输出 s VERIFIED。official_verified.jsonl 给出每个规范模板的阶数、变量数、子句数、原始证明文件大小和 SHA-256。核验器验证的是命题逻辑不可满足性；上面的图论归约必须另行审查。没有要求接受求解器报告而不验证证明。

## 运行（Linux，Python 3.10+，git，C/C++ 工具链）
本代码只用 Python 标准库。须另行安装下面两个公开程序；复现实验的准确版本是：
- CaDiCaL: https://github.com/arminbiere/cadical ，提交 146207318796f094dcded87349a64f0c6927309e，标签 rel-1.9.5。
- DRAT-trim: https://github.com/marijnheule/drat-trim ，提交 2e3b2dc0ecf938addbd779d42877b6ed69d9a985。

```sh
git clone https://github.com/arminbiere/cadical.git
git -C cadical checkout 146207318796f094dcded87349a64f0c6927309e
(cd cadical && ./configure -q && make -j4)
git clone https://github.com/marijnheule/drat-trim.git
git -C drat-trim checkout 2e3b2dc0ecf938addbd779d42877b6ed69d9a985
cc -O2 drat-trim/drat-trim.c -o drat-trim-check
python3 catalog.py
python3 official.py --solver ./cadical/build/cadical --checker ./drat-trim-check --jobs 4 --out proofs > my-results.jsonl
python3 check_results.py my-results.jsonl official_verified.jsonl
```
先试一例：在 official.py 命令后加 `--only 34`。也可不使用求解器只生成第 34 例的 DIMACS 输入：`python3 encode.py 34 sample.cnf`。每一例允许 45 秒求解和另 45 秒核验；在较慢机器上若出现超时，应当延长超时重算，不能作为 UNSAT 计数。不同构建的证明轨迹可以不同，关键是原始 CNF 的确定性哈希和核验器的成功输出，而不是强求轨迹哈希相同。
