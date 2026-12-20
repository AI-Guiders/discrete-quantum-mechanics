---
type: Proof
title: "Вывод канального потолка удержания возбуждений на Этаже 1"
description: "Деление полуоборота Паули 256 на порог 41 и на долю внешних связей d_out / 12."
status: stable
tags: [proof, text-proof, quantum-dynamics, floor1, relaxation, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/floor1-excitation-channel-lifetime-ceiling.md"
file: "docs/ru/making-of/vol2-floors/ch03.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T08:02:00Z"
---

При максимальном фазовом запасе $\Phi_{\mathrm{Pauli}} = 256$ ([11b](../claims/11b-a6-pauli-ceiling-mixing.md)) и пороге сброса $\Delta\varphi_{\mathrm{disc}} = 41$ ([11c](../claims/11c-a8-heisenberg-deadband-41.md)) доля выходных связей узла сферы $k \ge 2$ равна $d_{\mathrm{out}} / 12$ ([четыре канала](../claims/fcc-four-channels-and-selection-rules.md)), откуда потолок числа тактов удержания равен $\lceil \frac{12}{d_{\mathrm{out}}} \cdot \frac{256}{41} \rceil$, что при $d_{\mathrm{out}} \in \{7, 5, 4, 3\}$ даёт $\{11, 15, 19, 25\}$.
