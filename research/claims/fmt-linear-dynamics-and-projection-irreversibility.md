---
type: Claim
title: "Линейная динамика ФМТ в классе P и необратимость макропроекции"
description: "В Физической машине Тьюринга (ФМТ) на 72-битном регистре B_2(3) прямая эволюция имеет линейную сложность O(V * N) (класс P), тогда как макропроекция M -> T склеивает 5184^(N^3) микросостояний и теоретико-информационно необратима."
status: stable
tags: [claim, theorem, model-theory, fmt, amt, p-vs-np, complexity, dqm]
domain: model-theory
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/post-completeness-and-3sat-channel-branching.md
  - claims/complete-quantization-phase-space-and-observables.md
  - operators/measurement-operator-bn.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T06:50:00Z"
---

В Физической машине Тьюринга (ФМТ) на носителе $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ (в отличие от Абстрактной машины Тьюринга АМТ с внешней бесконечной лентой):

1. **Класс $P$ прямой динамики:** на полном $72$-битном двухтактовом регистре $B_2(3)$ и прямой, и обратный шаги Верле требуют константного числа локальных операций на узел, поэтому симуляция области объёма $V$ за $N$ тактов имеет сложность:

$$
T_{\mathrm{sim}}(V, N) = O(V \cdot N);
$$

2. **Односторонность макропроекции $\mathcal{M} \to \mathcal{T}$:** из-за усечения мантиссы ($K_P = 64$), мёртвой зоны ($2\Delta\varphi_{\mathrm{disc}} - 1 = 81$) и усреднения $\mathcal{B}_N$ каждая ячейка склеивает $64 \cdot 81 = 5184 = 72^2$ микросостояний, давая прообраз мощности

$$
\bigl|\mathcal{B}_N^{-1}(Y)\bigr| \ge 5184^{N^3},
$$

вследствие чего однозначное обращение макропроекции в ФМТ невозможно теоретико-информационно.
