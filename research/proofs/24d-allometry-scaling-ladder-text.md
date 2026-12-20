---
type: Proof
title: "Вывод аллометрической лестницы (k - 1)/k для k = 3, 4, 5"
description: "Подстановка симплициальных параметров d = 3, d_in(square) = 4 и d_out(E) = 5 в формулу (k - 1)/k."
tags:
  - proof
  - text-proof
  - biology
  - allometry
  - kleiber-law
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T17:50:00Z"
status: draft
domain: biology
sort: "M->T"
osn_kind: Proof
kind: Text
proves: next-steps/24d-allometry-scaling-ladder.md
file: lean/MtCarrier/PlanetogenesisAllometry.lean
language: ru-RU
---

В трёхмерном кластере $O_2(3)$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md)) естественными числами каналов переноса выступают пространственная размерность $d = 3$, внутреннее ветвление квадратной грани $d_{\mathrm{in}}(\square) = 4$ и внешнее рёберное ветвление $d_{\mathrm{out}}(E) = 5$.

Для $k$-канальной транспортной сети доля активных несопряжённых потоков, задающая показатель масштабирования $B \propto M^{(k - 1)/k}$, при $k \in \{3, 4, 5\}$ принимает значения:

$$
\frac{3 - 1}{3} = \frac{2}{3}, \qquad
\frac{4 - 1}{4} = \frac{3}{4}, \qquad
\frac{5 - 1}{5} = \frac{4}{5}.
$$
