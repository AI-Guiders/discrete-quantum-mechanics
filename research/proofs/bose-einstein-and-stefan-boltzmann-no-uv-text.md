---
type: Proof
title: "Вывод распределения Бозе–Эйнштейна и закона Стефана–Больцмана без УФ-катастрофы"
description: "Интегрирование по дискретным поперечным модам в зоне Бриллюэна и факторизация pi^2 / 15 = pi^2 / (d * d_out(E))."
status: stable
tags: [proof, text-proof, quantum-dynamics, uv-catastrophe, bose-einstein, stefan-boltzmann, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/bose-einstein-and-stefan-boltzmann-no-uv.md"
file: "docs/ru/books/book1-monograph/ch03.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T06:02:00Z"
---

1. Ввиду конечности шага $\Delta x = \ell_P$ ([18b](../claims/18b-planck-si-bridge.md)) спектр волновых векторов ограничен первой зоной Бриллюэна с дисперсией $\omega(\mathbf{q})$ ([устойчивая дисперсия](../claims/brillouin-dispersion-o2-3-stability.md)), а энергия на ячейку квантована кратными ступенями ([спектр энергии](../claims/energy-operator-spectrum-0-to-6-squares.md)), что отсекает УФ-расходимость классического интеграла Рэлея–Джинса.
2. В длинноволновом пределе ($k_B T \ll E_0$) сумма по модам с двумя поперечными поляризациями даёт стандартное распределение Бозе–Эйнштейна и интеграл $\int_0^\infty \frac{x^3\,\mathrm{d}x}{e^x - 1} = \frac{\pi^4}{15}$, где $15 = d \cdot d_{\mathrm{out}}(E) = 3 \cdot 5$.
