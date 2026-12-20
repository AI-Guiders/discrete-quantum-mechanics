---
type: Claim
title: "Безразмерная иерархия гравитации alpha_G через alpha_fs^20"
description: "Из соотношений v / E_0 = sqrt(512/41) alpha_fs^8, m_H^(bare)/v = 1/2, m_e/m_H = alpha_fs^2 / 13 и E_0 = E_P / sqrt(2) следует m_e / m_P = (8 / (13 sqrt(41))) alpha_fs^10 и alpha_G = (64 / 6929) alpha_fs^20."
status: draft
tags: [claim, prediction, gravity, hierarchy-problem, gravitational-constant, alpha-g, dqm]
domain: gravity
sort: M->T
osn_kind: Prediction
depends_on:
  - claims/15b-fine-structure-alpha-q-sqrt2.md
  - claims/18b-planck-si-bridge.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T02:00:00Z"
---

Из иерархии масштабов электрослабого сектора ($\frac{v}{E_0} = \sqrt{\frac{512}{41}}\,\alpha_{\mathrm{fs}}^8$, $\frac{m_H^{(\mathrm{bare})}}{v} = \frac{1}{2}$, $\frac{m_e}{m_H} = \frac{\alpha_{\mathrm{fs}}^2}{13}$) и планковской сшивки $E_0 = E_P / \sqrt{2}$ ([18b](18b-planck-si-bridge.md)) отношение массы электрона к планковской массе и гравитационная постоянная тонкой структуры $\alpha_G := \frac{G m_e^2}{\hbar c} = \left(\frac{m_e}{m_P}\right)^2$ имеют вид:

$$
\frac{m_e}{m_P} = \frac{8}{13\sqrt{41}}\,\alpha_{\mathrm{fs}}^{10} \approx 4{,}115 \times 10^{-23}, \qquad
\alpha_G = \frac{64}{6929}\,\alpha_{\mathrm{fs}}^{20} \approx 1{,}694 \times 10^{-45}.
$$

*Открытый шаг:* вывести соотношение $\frac{v}{E_0} = \sqrt{\frac{512}{41}}\,\alpha_{\mathrm{fs}}^8$ и одевающую поправку к затравочному отношению $m_H^{(\mathrm{bare})}/v = 1/2$ ($\approx 1{,}7\%$ по $m_e/m_P$) в графе `research/`.
