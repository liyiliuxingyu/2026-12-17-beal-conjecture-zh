# 项目简报（BRIEF）

## 0. 目标

把 OpenAI Math Release 预印本 *Beal's conjecture and primes of order three*（2026-12-14，45 页，LaTeX 源 `src/main.tex`）完整、严谨地译为中文，排成 ctexbook；并附 Lean 4 形式化说明与源码。

## 1. 交付物

1. 中文 ctexbook PDF：《比尔猜想与阶为三的素数（附 Lean 4 形式化）》。
2. 可重新编译的 XeLaTeX 源码。
3. Lean 4 源代码归档（`lean/OAI/NumberTheory/Beal` 等，见附录 A）。
4. 翻译/QA/来源说明。

## 2. 源文

- 印刷版：`src/paper.pdf`（45 页）。
- LaTeX 源：`src/main.tex`（3928 行，取自 openai/math 提交 d8a83e95f2784780115951f4e26343f0de305676）。
- 只读。不要改动 `src/`。

## 3. 章节与源行号

| 文件 | 源行 | 说明 |
|---|---|---|
| parts/ch01.tex | 113–329 | 引言（原 Section 1） |
| parts/ch02.tex | 330–710 | 比尔猜想的证明（原 Section 2） |
| parts/ch03.tex | 711–1096 | 具有相同六个旗标的两个覆盖（原 Section 3） |
| parts/ch04a.tex | 1097–1577 | 局部增益与平均高度（上，至第 4.2 节末） |
| parts/ch04b.tex | 1578–1814 | 局部增益与平均高度（下，第 4.4 节） |
| parts/ch05.tex | 1815–2131 | 来自素数阶的局部增益（原 Section 5） |
| parts/ch06a.tex | 2132–2445 | 素数二与三（上，至第 6.2 节末） |
| parts/ch06b.tex | 2446–2690 | 素数二与三（下，第 6.3 节） |
| parts/ch07.tex | 2691–3166 | 从局部阶到高度界（原 Section 7） |
| parts/ch08.tex | 3167–3447 | 循环单位数与 Nagell–Ljunggren 方程（原 Section 8） |
| parts/ch09.tex | 3448–3683 | 有理数上的卡塔兰方程（原 Section 9） |
| parts/bib.tex | 3688–3928 | 参考文献（由 Lead 处理） |

## 4. 工作流程

- 只写分配给你的文件；不要改 main.tex、preamble.tex、STYLE.md、glossary.md、src/ 或他人文件。
- 读源文件对应行，逐段翻译。
- 自检：标签、公式、环境数量与源文一致；LaTeX 环境配对；无遗漏段落。
- 完成后报告：文件、行数、未解决问题、存疑处。

## 5. 硬性要求

- 不要新增/删除任何数学公式、`\label`、`\ref`、`\eqref`、`\cite` 键、定理/引理环境或图表结构。
- 原 `\section`（仅每章开头一个）改为 `\chapter`；`\subsection` 改为 `\section`；没有 `\subsubsection`。
- 章节标签随之变为章标签；正文中 `Section~\ref{...}` 要按 STYLE 改为“第~\ref{...}~章”或“第~\ref{...}~节”。
- 只译自然语言；数学、标签、键、TikZ 坐标/样式、表格数值保持原样。
- 术语服从 glossary.md；中文书面学术语体，准确、克制、不口语化。
- 不添加译注。源文疑似错误照源直译并在报告中列出。