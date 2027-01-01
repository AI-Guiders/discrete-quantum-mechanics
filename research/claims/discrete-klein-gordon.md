---
type: Claim
title: "Дискретное уравнение Клейна–Гордона–Фока на O_2(3): обратимость, энергия Верле, предел c_0 и коротковолновой потолок"
description: "Двухтактовый обратимый шаг Верле ψ_{t+1} = 2ψ_t - ψ_{t-1} - Aψ_t для самосопряжённого оператора A = α(I - K_FCC) + m^2 I точно сохраняет симплектическую энергию E(p, c) = ||c - p||^2 + <c, A p> в ℤ, коммутирует с прибором B_N, и имеет точный коридор устойчивости (4/3)α + m^2 <= 4 (при m = 0 это буквально c_eff <= c_0; при c = c_0/sqrt(2) имеем α = 1.5, (4/3)α = 2 и потолок частоты ω_max = π/2 с периодом 4 такта)."
status: stable
tags: [claim, theorem, klein-gordon-fock, verlet, fcc, cfl, dispersion, short-wavelength, constructive]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/14-measurement-commutativity-bn.md
  - claims/18c-two-speeds-c0-and-c.md
  - claims/brillouin-dispersion-o2-3-stability.md
file: "lean/Constructive/DiscreteKleinGordon.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2027-01-01T16:00:00Z"
---

Для любого самосопряжённого линейного оператора $A$ на конечном целочисленном пространстве (в частности $A = \alpha(I - K_{\mathrm{FCC}}) + m^2 I$ на $12$-соседней решётке $O_2(3)$) рассмотрим двухтактовый шаг Верле:

$$\psi_{t+1} = 2\psi_t - \psi_{t-1} - A\psi_t.$$

1. **Точная обратимость во времени (`kgf_time_reversal`):** перестановка $(\psi_{t-1}, \psi_t) \mapsto (\psi_t, \psi_{t-1})$ и один шаг вперёд точно возвращают предыдущее состояние.
2. **Точное сохранение симплектической энергии в $\mathbb{Z}$ (`kgf_energy_conserved`):**
   $$E(p, c) = \|c - p\|^2 + \langle c, A p \rangle \implies E(c, \psi_{\mathrm{next}}) = E(p, c).$$
3. **Алгебраическое тождество устойчивости (`kgf_cfl_energy_identity`):**
   $$4 E(p, c) = \langle c + p,\, A(c + p) \rangle + \langle c - p,\, (4I - A)(c - p) \rangle.$$
   Условие $0 \le A \le 4I$ (на $O_2(3)$, где $\min \hat{K} = -1/3$ и $\max(1 - \hat{K}) = 4/3$: $\frac{4}{3}\alpha + m^2 \le 4$) гарантирует $E \ge 0$ без собственных значений и $\mathbb{C}$.
   - При $m = 0$ и $\alpha = 3(c_{\mathrm{eff}}\,\Delta t / a)^2$ граница $\frac{4}{3}\alpha \le 4 \iff \alpha \le 3$ эквивалентна **$c_{\mathrm{eff}} \le c_0$**.
   - При родной скорости света $c = c_0 / \sqrt{2}$ ($\alpha = 1{,}5$, $m = 0$) система находится ровно посередине коридора ($\frac{4}{3}\alpha = 2 \in [0, 4]$).
4. **Коммутативность с $\mathcal{B}_N$ (`kgf_commutes_with_BN`):** любой линейный оператор $B$, коммутирующий с $A$, коммутирует со всей эволюцией КГФ.
5. **Коротковолновой предел на краю зоны Бриллюэна (`python-physics/verify_klein_gordon_fcc.py`):**
   - жёсткий потолок частоты при $\alpha = 1{,}5, m = 0$: $\omega_{\max} = 2\arcsin(\sqrt{2}/2) = \pi/2$ (период $4$ такта), УФ-расходимость отсутствует;
   - в точке $X = (\pi, 0, 0)$ имеем $\hat{K}(X) = -1/3$, $1 - \hat{K}(X) = 4/3$;
   - в точках $L = (\pi/2, \pi/2, \pi/2)$ и $W = (\pi, \pi/2, 0)$ имеем $\hat{K} = 0$ — слепые пятна прибора $\mathcal{B}_N$ ($\ker \mathcal{K}$).
