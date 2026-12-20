---
type: Solution
title: "Вычисление механической лестницы и планковских множителей kappa"
description: "Последовательный расчёт dt = kappa t_P, c_0 = sqrt(2) c, E_0 = kappa E_P, p_0 = m_P c / 2, F_0 = E_P / (2 l_P) и m_arg = kappa m_P."
status: stable
tags: [solution, dimensional-analysis, planck-units, si-bridge, dqm]
domain: foundations
sort: M->T
osn_kind: Solution
kind: Text
solves: "problems/planck-si-units-ladder.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T13:15:00Z"
---

Из $c = \kappa\,c_0$ и $c_0 = \ell_P / dt$ с учётом $t_P = \ell_P / c$ находим такт времени и тактовую скорость:

$$
c_0 = \frac{c}{\kappa} = \sqrt{2}\,c, \qquad dt = \frac{\ell_P}{c_0} = \kappa\,\frac{\ell_P}{c} = \kappa\,t_P = \frac{t_P}{\sqrt{2}}.
$$

Деля квант действия $\mathcal{A}_0 = \hbar / 2$ на шаг $dh = \ell_P$ и на такт $dt = \kappa\,t_P$ (с учётом $E_P = \hbar / t_P = m_P c^2$), получаем первичные кванты импульса, энергии и силы:

$$
p_0 = \frac{\mathcal{A}_0}{dh} = \frac{\hbar}{2\ell_P} = \frac{m_P c}{2}, \qquad
E_0 = \frac{\mathcal{A}_0}{dt} = \frac{\hbar/2}{t_P/\sqrt{2}} = \frac{1}{\sqrt{2}}\,\frac{\hbar}{t_P} = \kappa\,E_P,
$$

$$
F_0 = \frac{p_0}{dt} = \frac{\mathcal{A}_0}{\ell_P\,dt} = \frac{\hbar}{2\ell_P\,(t_P/\sqrt{2})} = \kappa\,\frac{E_P}{\ell_P}.
$$

Наконец, инерциальный эквивалент массы $m_{\arg} = E_0 / c^2$ равен:

$$
m_{\arg} = \frac{\kappa\,E_P}{c^2} = \kappa\,m_P = \frac{m_P}{\sqrt{2}}.
$$
