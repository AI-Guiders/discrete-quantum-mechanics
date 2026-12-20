---
type: Proof
title: "Текстовый расчёт эталона секунды без цезия-133 и G"
description: "Комбинаторика 16 каскадных циклов 512^16 = 2^144, геометрический фактор 20/17 из O_2(3) и численное сравнение с 1 / dt = sqrt(2) / t_P (точность 0.017%)."
status: draft
tags: [proof, text-proof, second, cesium-free, dqm]
domain: foundations
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/18d-second-without-cesium.md"
file: "book/sources/chapters/course/04-stage4-particles-cosmos.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T08:30:00Z"
---

1. **Комбинаторные инварианты решётки и кольца:** на решётке $O_2(3) \times \mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md)) число вершин оболочки равно $|O_2(3)| = 12$, внутреннее ветвление квадратной грани равно $d_{\mathrm{in}}(\square) = 4$, внешнее ветвление ребра равно $d_{\mathrm{out}}(E) = 5$, а число каскадных циклов равно $d_{\mathrm{in}}(\square)^2 = 2|\triangle| = 16$. Полное число тактов за $16$ оборотов кольца $\mathbb{Z}_{512}$:

    $$
    512^{16} = (2^9)^{16} = 2^{144} \approx 2{,}2300745 \times 10^{43}.
    $$

2. **Геометрический фактор и числовая проверка:** умножение на безразмерный геометрический множитель $\frac{d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(E)}{|O_2(3)| + d_{\mathrm{out}}(E)} = \frac{4 \cdot 5}{12 + 5} = \frac{20}{17}$ даёт:

    $$
    \mathcal{N}_{\mathrm{sec}}(3) = \left\lfloor \frac{20}{17}\cdot 2^{144} \right\rfloor \approx 2{,}623617 \times 10^{43}\text{ тактов/с}.
    $$

    Сравнивая с тактовой частотой из сшивки $\Delta t = t_P / \sqrt{2}$ ([18b](../claims/18b-planck-si-bridge.md), [18c](../claims/18c-two-speeds-c0-and-c.md)), $1/\Delta t = \sqrt{2}/t_P \approx 2{,}62317 \times 10^{43}\text{ с}^{-1}$, относительное расхождение составляет $\approx 1{,}7 \times 10^{-4}$ ($0{,}017\%$).
3. **Эпистемическая граница:** данная формула является комбинаторным эталоном масштаба из `course/04-stage4-particles-cosmos.tex` (статус `draft`), в `lean/` не формализована.
