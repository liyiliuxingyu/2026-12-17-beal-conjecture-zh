# 比尔猜想：Lean 4 形式化源码（Beal 子树）

本压缩包是 `openai/math` 仓库提交 `d8a83e95f2784780115951f4e26343f0de305676` 中与比尔猜想相关的 Lean 4 源码摘录，供《比尔猜想与阶为三的素数》中文译本的附录 A 对照使用。

## 内容

- `lean/OAI/NumberTheory/Beal/`：Beal 证明的整个 Lean 子树，共 655 个 `.lean` 文件（98,128 行，5,578,255 字节）。
- `lean/ComparatorChallenges/Beal.lean`、`FermatLastTheorem.lean` 及对应 JSON 检查配置：Comparator 目标与允许公理列表。
- `lean/OAI.lean`、`lean/README.md`、`lean/lean-toolchain`、`lean/lakefile.lean`、`lean/lake-manifest.json`、`lean/formalization.yaml`、`lean/docs/385.md`：仓库元数据与范围说明。
- `lean/LICENSE` 与根目录 `LICENSE`：Apache-2.0。
- `LEAN-STATIC-AUDIT.txt`：本卷所做的源码静态核对记录。

## 重要边界

1. **不是可独立构建的完整工程。** Beal 子树还导入 `OAI.NumberTheory.ExtendedRiemannHypothesis.Price` 与 `OAI.NumberTheory.Transcendence` 等目录中的 26 个模块（完整列表见 `LEAN-STATIC-AUDIT.txt`）。这些依赖以及 `lakefile.lean` 中固定的外部包不在本压缩包内；完整构建需要在同一提交的完整 `openai/math` 仓库中检出 `lean/` 目录。
2. **本卷未重新编译该 Lean 工程。** 本压缩包中的统计来自对源码的静态检查：在 Beal 子树中未发现 `sorry`、`axiom`、`admit` 或 `native_decide`；出现 `decide` 426 次。Comparator 配置文件把允许公理限制为 `propext`、`Quot.sound`、`Classical.choice`。这些检查不能替代实际构建与 Comparator 检查。
3. **证明路线与论文不同。** `lean/docs/385.md` 明确说明：Lean 中比尔猜想的证明与论文的证明不同，且不覆盖论文中 Nagell--Ljunggren 方程与带符号卡塔兰方程等结果。

## 在完整仓库中构建（原仓库说明）

在完整 `openai/math` 仓库的 `lean/` 目录中：

```sh
lake update
lake exe cache get
lake env comparator ComparatorChallenges/Beal.json
lake env comparator ComparatorChallenges/FermatLastTheorem.json
```

需要预先准备 `comparator`、`landrun`、`lean4export`，并满足 `lean/lean-toolchain` 指定的 Lean 版本（`v4.34.1`）与 `lakefile.lean` 中的依赖固定。上述命令是原仓库的说明，本卷未执行，不保证在本机或当前环境可直接构建通过。

## 主要入口

- 比尔猜想证明入口：`lean/OAI/NumberTheory/Beal/Main.lean`，定理 `OAI.NumberTheory.Beal.conjecture`。
- 与 `BealConjecture.bealConjecture` 对接：`lean/OAI/NumberTheory/Beal/GCD.lean`，定理 `BealConjecture.beal_conjecture`。
- 费马大定理：`lean/OAI/NumberTheory/Beal/FermatLastTheorem.lean`，定理 `OAI.NumberTheory.Beal.fermatLastTheorem`。
