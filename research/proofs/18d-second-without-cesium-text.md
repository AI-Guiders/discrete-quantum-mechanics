---
type: Proof
title: "Текстовый расчёт эталона секунды без цезия-133 и G"
description: "Вычисление floor((20/17) * 512^16) и сравнение с 1 / dt (согласие лучше 0.017%)."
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
  at: "2026-12-20T04:30:00Z"
---

1. Параметры оболочки $O_2(3)$ и кольца $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md)) фиксируют $d_{\mathrm{in}}(\square) = 4$, $d_{\mathrm{out}}(E) = 5$, $|O_2(3)| = 12$ и число тактов за $16$ каскадных циклов $512^{16} = 2^{144}$.
2. Умножение на рациональный геометрический фактор $\frac{4 \times 5}{12 + 5} = \frac{20}{17}$ даёт целое число $\mathcal{N}_{\mathrm{sec}}(3) = 26\,236\,170\,\dots \approx 2{,}623617 \times 10^{43}\text{ тактов/с}$, что при сшивке $\Delta t = t_P/\sqrt{2}$ ([18b](../claims/18b-planck-si-bridge.md)) воспроизводит длительность секунды без эмпирического атомного стандарта (формула из `course/04-stage4-particles-cosmos.tex`, не формализована в `lean/`).
