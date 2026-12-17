# 翻译与构建 QA 报告

## 1. 范围

- 底本：OpenAI, *Beal's conjecture and primes of order three*, 2026-12-14，45 页。
- LaTeX 源：`src/main.tex`（3928 行；提交 `d8a83e95f2784780115951f4e26343f0de305676`）。
- 译文：正文九章（原九个一级节改排为九章）、封面、摘要、译者说明、参考文献、附录 A--C。共 65 页。
- 正文中原文第 113--3683 行全部译出；对照文件为 `parts/ch01.tex`--`parts/ch09.tex`（第 4、6 章各分 a/b 两文件）。

## 2. 自动核对

### 2.1 结构、标签与引用

对每个正文文件与对应原文行区间比对：

| 检查项 | 结果 |
|---|---|
| `\label` 集合与顺序 | 11/11 文件一致；全书 78 个原标签全部保留 |
| `\ref`/`\eqref` 键多重集 | 全部一致 |
| `\cite` 键多重集 | 全部一致；唯一键 43 个，与 43 条 `\bibitem` 对应 |
| `\begin`/`\end` 环境序列 | 全部一致，环境配对 |
| 段落块数 | 11/11 文件一致（如 27/27、36/36、39/39） |
| 花括号平衡 | 全部通过 |
| theorem / lemma / proof / equation 数量 | 分别为 5 / 21 / 29 / 33，与原文一致 |
| 编译后未定义引用 | 0（见 `qa/build-final.log`） |

`tools/qa_translation.py` 的输出保存在 `qa/translation-qa.txt`，11 个文件全部为 `[OK]`。

### 2.2 数学内容

- 逐段核对时，译者在个别说明性文字中补入了原文未显式写出的变量（例如用 \(i,j,k\) 指代“其中”），或在重构句序时把一条行内公式拆成两条。这类差异在 token 计数中作为 `NOTE` 列出，已人工复核。
- 未发现数学符号、上下标、数值、公式结构的实质改动。所有行间公式、`equation/align/array` 环境内容均保持原样（`\text{}` 内的自然语言按原文翻译）。
- 编译原文 `src/main.tex` 得到的 `aux` 与本译本的 `main.aux` 对比：78 个原标签全部存在；70 个定理、引理、公式、图等标签的编号与原文完全一致；其余 8 个是原一级节的标签，现作为章标签使用（中文数字，如“二”）。结果见 `qa/label-compare.txt`。

### 2.3 编译

- 两遍 `xelatex`：0 error，0 undefined reference/citation，0 overfull hbox。
- 保留的提示：
  - `fontspec` 对 FandolSong/FandolFang 的 CJK script 提示（2 条）；
  - mathrsfs 在字号 4.2 处替代为 5（1 条）；
  - 字号替换差异汇总（1 条）；
  - 附录 A 一段的 underfull hbox（badness 3323）。
- 页数：65 页（前置页 i--v，正文 45 页，参考文献 4 页，附录 11 页，合计 65 页）。
- 日志：`qa/build-final.log`。

## 3. 源文存疑与译文处理（照源保留）

1. 原文描述 \(b_2/3\) 时，第 2138 行用 “height reduction”，第 2338、2448 行用 “height correction”。译文分别作“高度缩减”与“高度修正”，未统一。
2. Lemma~\ref{lem:F4good} 的陈述及证明第 2044 行用 `\gamma_v=mG_1(3)`，同句与证明中相应量作 `\overline{g_v}` 与 `\lambda_v`。译文照源保留 `\gamma_v`。
3. 原 proof of Theorem~\ref{thm:orders}（从 “We turn to Theorem” 到 “completes the proof”）没有 `\begin{proof}/\end{proof}` 包裹，而是以 `\hfill\(\square\)` 结束。译文保留这一原稿结构，未擅自补环境。
4. Ljunggren 的引用 `\cite[Sats~1/2]{Ljunggren}` 中 “Sats” 依上下文按“定理”译为“定理 1/2”。
5. 原文有些变量在正文中以普通文字出现（如 “at two”“order three”），译文按数学含义保留为普通文字或补成数学记号时，尽量不改变原公式结构。
6. 第 2 章伪代码的英文关键字译成中文；其 `\tabbing` 结构未改。
7. 论文的章节引用按“原第 k 节 = 本书第 k 章”调整；数学编号不受影响。

## 4. 排版取舍

- 原 `article` 的 `\section` 改为 `\chapter`，`\subsection` 改为 `\section`；原 `\paragraph` 保留。
- 原 `\newtheorem` 的节内编号改为章内编号；因为章号等于原节号，所有编号与原文一致。
- 参考文献保留原文语言；外部文献定位宏 `\Hfull`、`\Wfull` 等的输出词改为中文，标签与编号值不变。
- 封面、摘要、译者说明、附录 A--C 为本卷新增内容。

## 5. Lean 4 核对

- 对象：提交 `d8a83e95f2784780115951f4e26343f0de305676` 的 `lean/OAI/NumberTheory/Beal`。
- 655 个 `.lean` 文件，98,128 行，5,578,255 字节；未发现 `sorry`、`axiom`、`admit`、`native_decide`；`decide` 426 次；外部 OAI 导入模块 26 个。
- Comparator 配置把允许公理限制为 `propext`、`Quot.sound`、`Classical.choice`。
- 本机只有 Lean 4.24.0；该仓库固定 Lean 4.34.1 并要求大量外部依赖。**本卷未独立重编译 Lean 工程**，因此本报告不作“构建通过”声明。详见 `qa/lean-static-audit.txt` 与附录 A。

## 6. 已知限制

- 译文由模型生成并进行自动与人工复核，但可能存在细微的措辞或术语不一致；数学结论以原文为准。
- 书中的 Lean 附录只描述源码与检查配置，不替代实际构建、Comparator 检查或专家审稿。
- 原论文的数学正确性不在本卷的独立验证范围内。
