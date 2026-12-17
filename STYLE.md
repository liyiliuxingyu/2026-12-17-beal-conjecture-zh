# 翻译与改排规范（STYLE）

## 1. 源文与目标

源文是 45 页论文的 LaTeX 源 `src/main.tex`。译文排为 ctexbook（XeLaTeX）。原文的每个一级 `\section` 对应本书的一章，因此定理、公式、图、表的编号保持原样（如 Theorem 1.1、式 (2.3)）。

## 2. 结构转换

- 每章首文件（ch01, ch02, ch03, ch04a, ch05, ch06a, ch07, ch08, ch09）恰好有一个 `\chapter{...}`；接续文件（ch04b, ch06b）不要有 `\chapter`。
- 原 `\section{...}` → `\chapter{...}`；原 `\subsection{...}` → `\section{...}`。
- 原 `\paragraph{...}` 保留（无需编号）。
- 不要写 `\begin{document}`、`\documentclass`、`\usepackage`、`\newcommand`、`\appendix`。
- 不要改变定理环境名（theorem/lemma/proposition/corollary/definition/remark 等）。
- 数学公式、`\label`、`\ref`、`\eqref`、`\cite` 键、`\bibitem` 键逐字保留。
- 原 `\begin{proof}[Proof of Theorem~\ref{...}]` 译为 `\begin{proof}[定理~\ref{...}的证明]`。`[Proof of ...]` 中其余文字按此规则译。

## 3. 交叉引用

下列标签在书中是章标签：`sec:beal`、`sec:covers`、`sec:comparison`、`sec:rates`、`sec:small`、`sec:orders`、`sec:repunit`、`sec:catalan`；引用它们时写“第~\ref{...}~章”。

下列标签是节标签：`sec:lift`、`subsec:pair`、`sec:three`；引用时写“第~\ref{...}~节”。

其他引用：`Theorem~\ref{}` → `定理~\ref{}`，`Lemma~` → `引理~`，`Proposition~` → `命题~`，`Corollary~` → `推论~`，`Equation~\eqref{}` → `式~\eqref{}`，`Figure~\ref{}` → `图~\ref{}`，`Table~\ref{}` → `表~\ref{}`，`Sections~\ref{a}--\ref{b}` → `第~\ref{a}~章至第~\ref{b}~章`（若 a,b 为节标签则用“节”）。

保留外部文献定位宏 `\Hfull{...}`、`\Hlab{...}`、`\Wfull{...}`、`\Wlab{...}`、`\Pfull{...}`、`\Plab{...}` 原样。

## 4. 数学与 LaTeX

- 行内数学 `\(...\)`、行间数学 `\[...\]`、`equation/align/gather/array/tabbing/tikzpicture` 环境内容逐字保留；只改其中自然语言文本（如 `\text{...}`、TikZ 节点文字、表格表头）。
- 不改变数学符号、上下标、分数、间距命令。
- 原文用 `$...$` 的地方若源文如此，可保留；不要自行把 `\(...\)` 改成 `$...$`（保持原样以减少差异）。
- 原文中的 `\texorpdfstring{\(X\)}{X}` 原样保留。
- 定理环境可选参数中的英文标题要译成中文，如 `[Beal's conjecture]` → `[比尔猜想]`、`[Finite computation]` → `[有限计算]`。
- 表格、数组中的英文表头要译成中文；数字不变。
- `\caption{...}` 中自然语言要译；`\label` 不动。

## 5. 文献引用

- `\cite{...}`、`\cite[locator]{...}` 的键保留；可选 locator 中的英文可译成中文（如 `[p.~359]` → `[第~359~页]`，`[Theorem~2 and \S3]` → `[定理~2 与 \S3]`，`[\S6, Equation~(10)]` → `[\S6，式~(10)]`）。保留其中的数学与 `\S`、`\Hfull` 等宏。
- 不要改动 `\bibitem` 条目；参考文献由 Lead 统一处理。

## 6. 文风

- 用书面学术中文。避免“让我们”“这允许我们”“值得注意的是”“众所周知”等填充语；直接陈述。
- 数学论述必须读得通：主语、量词、因果、条件要明确。“Suppose”“Assume”“Thus”“Hence”“It follows”“Conversely”分别译准。
- 术语首次出现可写“中文（English）”，之后只用中文。专名（Beal, Gauss, Eisenstein, Teichmüller, Hensel, Witt, Fontaine, Faltings, Darmon, Granville, Siksek, Stoll, Chen, Bruin, Mihăilescu, Nagell, Ljunggren, Tijdeman 等）保留拉丁字母。
- 不要扩写、删减、合并或拆分段落；不要加译者按语。
- 源文疑似笔误或歧义：照源直译，并在完成报告中列出（不要擅自修正）。

## 7. 代码与图

- 第 2 章的 tabbing 伪代码：保留 `\tabbing` 结构、`\>` 缩进、`\textbf{}`、数学；将英文关键字和说明译为中文。
- TikZ：保留全部坐标、样式、循环和节点位置；只翻译节点中的自然语言文字（数学保留）。如 `Vertices` → `顶点`、`Cover \(D\)` → `覆盖 \(D\)`。
- `\texttt`/`\texttt` 中的代码名（如 Lean 文件名）不译。

## 8. 文件级检查

- 文件以换行结束，UTF-8。
- 不截断环境、公式、段落。
- 源文的 `\begin{...}`/`\end{...}` 数量与顺序保持（环境名不变）。
- 源文中的 `\label` 集合、`\ref`/`\eqref` 集合、`\cite` 键集合应完全一致（只是自然语言变化）。