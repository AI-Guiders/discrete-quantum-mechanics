---
type: Proof
title: "Вывод решёточного туннелирования и порогового правила Борна"
description: "Решение квадратного уравнения для множителя затухания tau, асимптотики ВКБ (u << 1) и ln(2u) (u >> 1), и пороговое срабатывание детектора."
status: stable
tags: [proof, tunneling, wkb, born-rule, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/19c-lattice-tunneling-and-born-rule.md"
file: "book/sources/chapters/04-macro.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T07:15:00Z"
---

1. **Точный коэффициент затухания на одном шаге решётки:** внутри барьера $V > E$ подстановка $k = i\kappa_{\mathrm{tun}}$ в решёточное уравнение дисперсии $\cosh(\kappa_{\mathrm{tun}} h_L) - 1 = u$ в терминах $\tau := e^{-\kappa_{\mathrm{tun}} h_L} \in (0, 1)$ даёт квадратное уравнение:

    $$
    \frac{\tau + \tau^{-1}}{2} - 1 = u \quad\Longleftrightarrow\quad \tau^2 - 2(1 + u)\,\tau + 1 = 0.
    $$

    Отбор убывающего корня ($\tau < 1$) даёт точное значение $\tau = 1 + u - \sqrt{(1 + u)^2 - 1}$.
2. **Два асимптотических режима на барьере толщины $L = N h_L$:**
    - *Слабый барьер ($u \ll 1$):* $\kappa_{\mathrm{tun}} h_L = \operatorname{arccosh}(1 + u) = \sqrt{2u} + O(u^{3/2})$, откуда произведение по $N$ рёбрам даёт интеграл ВКБ $\mathcal{A}_{\mathrm{out}}/\mathcal{A}_{\mathrm{in}} = \tau^N \simeq \exp\!\bigl(-\frac{1}{\hbar}\int_B \sqrt{2m(V - E)}\,\mathrm{d}x\bigr)$.
    - *Высокий барьер ($u \gg 1$):* $\kappa_{\mathrm{tun}} h_L = \ln\bigl(1 + u + \sqrt{2u + u^2}\bigr) = \ln(2u) + O(u^{-1})$, что устраняет градиентную сингулярность $\sqrt{2u}$ на одном шаге, тогда как на $N$ шагах полная вероятность прохождения убывает степенным образом: $\tau^{2N} \simeq (2u)^{-2N} \to 0$.
3. **Пороговое правило Борна $|\Psi(x)|^2$:** на фоне кипящего вакуума с $N_\varphi = 13$ подпороговыми классами ($|\Phi_0| < 41$, [11c](../claims/11c-a8-heisenberg-deadband-41.md)) подлетающий одноквантовый пакет ($n_E = 1$, [16a](../claims/16a-floor0-energy-ladder-ne.md)) первым выводит за порог $41$ ближайший резонансный узел $x_*$, от которого со скоростью $c_0$ распространяется волна разрядки, снимающая напряжение с соседних узлов; усреднение по фазе прихода относительно $13$ классов вакуума восстанавливает квадратичную зависимость $|\Psi(x)|^2$ на рабочем участке детектора.
