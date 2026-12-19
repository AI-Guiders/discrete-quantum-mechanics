---
type: Proof
title: "Текстовое доказательство туннелирования на решётке и правила Борна"
description: "Подстановка k = i kappa_tun в решёточную дисперсию и пороговая активация |Phi| >= 41 на 13 фазовых классах вакуума."
status: stable
tags: [proof, text-proof, tunneling, born-rule, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/19c-lattice-tunneling-and-born-rule.md"
file: "book/sources/chapters/04-macro.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T05:00:00Z"
---

1. Подстановка $k = i\kappa_{\mathrm{tun}}$ в решёточный косинус дисперсии заменяет $1 - \cos(k h_L)$ на $\cosh(\kappa_{\mathrm{tun}} h_L) - 1 = u$, откуда коэффициент затухания на один шаг равен $\tau = e^{-\kappa_{\mathrm{tun}} h_L} = 1 + u - \sqrt{(1+u)^2 - 1} \in (0, 1)$. Малое $u$ даёт $\kappa_{\mathrm{tun}} h_L \simeq \sqrt{2u}$ (ВКБ), а большое $u$ даёт $\operatorname{arccosh}(1 + u) \simeq \ln(2u)$ без сингулярности шага.
2. На фоне вакуума с $N_\varphi = 13$ подпороговыми классами ($|\Phi_0| < 41$) подлетающий одноквантовый пакет ($n_E = 1$, [16a](../claims/16a-floor0-energy-ladder-ne.md)) первым переводит через порог $41$ ближайший резонансный узел $x_*$, от которого со скоростью $c_0$ уходит волна разрядки, снимающая напряжение с соседних узлов; усреднение по фазе прихода относительно $13$ классов вакуума восстанавливает квадратичную зависимость $|\Psi(x)|^2$ на рабочем участке детектора.
