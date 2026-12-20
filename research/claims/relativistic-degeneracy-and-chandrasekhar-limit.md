---
type: Claim
title: "Релятивистский предел вырождения, масштаб Чандрасекара и остановка коллапса на потолке A7"
description: "В ультрарелятивистском пределе давление вырождения P ~ n^(4/3) даёт масштаб Чандрасекара m_P^3 / m_p^2 = (369/625) alpha_fs^(-18) m_P (~ 1.45 M_sun при mu_e = 2), а коллапс выше него останавливается потолком A7 и полупорогом P_Pauli(3) = 2048."
status: stable
tags: [claim, theorem, quantum-dynamics, degeneracy-pressure, chandrasekhar, pauli-floor, black-hole, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/fermi-energy-and-degeneracy-pressure.md
  - claims/brillouin-dispersion-o2-3-stability.md
  - claims/proton-and-electron-mass-ladder.md
  - claims/nonsingular-pauli-black-hole-core.md
  - definitions/pauli-density-threshold.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T12:00:00Z"
---

1. В ультрарелятивистском режиме ($m_f c / \hbar \ll k_F \ll \pi / \Delta x$) с дисперсией $\omega = c|\mathbf{k}|$ ([устойчивая дисперсия](brillouin-dispersion-o2-3-stability.md)) давление вырожденного ферми-газа равно:

$$
E_F = \hbar c\,(3\pi^2 n)^{1/3}, \qquad
P_{\mathrm{deg}}^{(\mathrm{rel})} = \frac{1}{4}\,n\,E_F = \frac{(3\pi^2)^{1/3}}{4}\,\hbar c\,n^{4/3};
$$

2. Баланс гравитационной энергии с $P_{\mathrm{deg}}^{(\mathrm{rel})}$ и отношение $m_p / m_P = \frac{25}{3\sqrt{41}}\,\alpha_{\mathrm{fs}}^9$ ([лестница масс](proton-and-electron-mass-ladder.md)) задают масштаб Чандрасекара без $G$ через $\alpha_{\mathrm{fs}}^{-18}$:

$$
M_{\mathrm{scale}} = \frac{m_P^3}{m_p^2} = \frac{369}{625}\,\alpha_{\mathrm{fs}}^{-18}\,m_P \approx 3{,}732 \times 10^{30}\text{ кг} \approx 1{,}88\,M_\odot \qquad (M_{\mathrm{Ch}}|_{\mu_e=2} \approx 1{,}45\,M_\odot);
$$

3. При сжатии выше $M_{\mathrm{Ch}}$ до планковского шага $\Delta x = \ell_P$ коллапс не уходит в сингулярность $R \to 0$, а останавливается потолком плотности $A_7$ ($\rho_q \le 4096$) и переключением [полупорога плотности Паули](../definitions/pauli-density-threshold.md) $P_{\mathrm{Pauli}}(3) = 2048$ ($\mu \ge 46$) в несингулярное ядро с $D_{\min} = \varepsilon(3) = 8192$ ([ядро чёрной дыры](nonsingular-pauli-black-hole-core.md)).
