# 比尔猜想与阶为三的素数（附 Lean 4 形式化）

本目录是 OpenAI Math Release 预印本 *Beal's conjecture and primes of order three*（2026-12-14，45 页）的中文严谨译本工程。译文排为 `ctexbook`，另附 Lean 4 形式化说明、Lean 源码归档、术语表与核对报告。

GitHub 仓库：<https://github.com/liyiliuxingyu/2026-12-17-beal-conjecture-zh>

## 交付物

- `deliverable/比尔猜想与阶为三的素数-中文译本.pdf`（65 页，XeLaTeX 编译）
- `deliverable/比尔猜想-中文LaTeX源码.zip`
- `deliverable/比尔猜想-Lean4源代码.zip`
- 本工程亦保留直接可编译的源码与中间文件。

交付物副本放在 `/sdcard/Download/DSH-Go/`。

## 编译

需要 TeX Live（`xelatex`、ctex、amsmath、amsthm、mathtools、booktabs、longtable、enumitem、tikz、fancyhdr、listings、hyperref、xurl 等）与 Fandol 中文字体。在本目录运行：

```sh
xelatex main.tex
xelatex main.tex
```

或运行 `bash tools/build.sh`，会在 `build/main.pdf` 另存一份。

## 结构

- `main.tex`、`preamble.tex`：全书主文件与导言区。
- `parts/title.tex`、`abstract.tex`、`preface.tex`：封面、摘要、译者说明。
- `parts/ch01.tex`--`ch09.tex`（其中第 4、6 章分为 a/b）：正文九章。
- `parts/bib.tex`：参考文献（保留原文条目）。
- `parts/app-lean.tex`：附录 A，Lean 4 形式化说明。
- `parts/app-glossary.tex`：附录 B，术语表。
- `parts/app-sources.tex`：附录 C，底本、版本与交付说明。
- `src/main.tex`、`src/paper.pdf`：原文 LaTeX 源与印刷版，只读。
- `lean-excerpts/`：附录 A 所用的 Lean 入口文件。
- `lean-src/`：Lean 源码压缩包的内容（Beal 子树、Comparator 入口、元数据和静态核对）。
- `tools/`：翻译 QA 脚本与构建脚本。
- `qa/`：翻译 QA、标签编号比较、编译检查、Lean 静态核对。

## 源与版本

- 预印本：OpenAI, *Beal's conjecture and primes of order three*, 2026-12-14, 45 页。
- 仓库：`openai/math`，提交 `d8a83e95f2784780115951f4e26343f0de305676`。
- 论文目录：`preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026`。
- `src/paper.pdf` SHA-256：`3f090021c5c0f91171a41263b1286b29cba1c7c12d13b3a15ac820b7330389fe`。
- `src/main.tex` SHA-256：`186ac2dc0717c50f642fd5b5fdaaec4adc0c780364b2fba8fad68e2726288c8a`。

## 核对摘要

- 原文 78 个 `\label` 全部保留；43 个引用键与 43 条 `\bibitem` 一一对应。
- 5 个 `theorem`、21 个 `lemma`、29 个 `proof`、33 个 `equation` 环境数量与原文一致；11 个正文文件的段落块数逐文件一致。
- 编译后的 `main.aux` 与原文 `aux` 比较：78 个原标签全部存在，70 个定理/公式/图等标签的编号与原文一一相同；其余 8 个是原一级节标签，现作为章标签使用中文数字。
- 两遍 XeLaTeX：0 error、0 undefined reference/citation、0 overfull hbox；保留 4 条字体相关 warning 和 1 条 underfull。详见 `qa/QA-REPORT.md`。
- Lean 静态核对：Beal 子树 655 个 `.lean` 文件、98,128 行；未发现 `sorry`、`axiom`、`admit`、`native_decide`，`decide` 出现 426 次；**未在本机重编译**。

## 使用边界

译文按原文逐段翻译，保留公式与编号，但译者未对论文的数学结论作独立审稿。书中的 Lean 形式化说明是源码层面的静态核对，不是构建通过的证明。数学内容与优先权以英文原文为准；译文仅供研究参考。

译文由 DeepSeek Harness 生成。