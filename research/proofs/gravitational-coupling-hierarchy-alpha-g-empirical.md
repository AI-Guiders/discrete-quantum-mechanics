---
type: Proof
title: "Сверка alpha_G и m_e / m_P с данными CODATA-2022"
description: "Численное сопоставление (8 / (13 sqrt(41))) sqrt(1 + 16 alpha_fs / pi) alpha_fs^10 с CODATA-2022 (+0.136% по m_e/m_P и +0.27% по alpha_G)."
status: stable
tags: [proof, benchmark, codata, gravity, alpha-g, dqm]
domain: gravity
sort: M->T
osn_kind: Proof
kind: Benchmark
proves: "claims/gravitational-coupling-hierarchy-alpha-g.md"
dataset: "CODATA-2022 (m_e = 9.1093837015e-31 kg, m_P = 2.176434e-8 kg)"
uncertainty: "+0.136% on m_e / m_P (+0.27% on alpha_G)"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T04:35:00Z"
---

При $\alpha_{\mathrm{fs}}^{-1} = 137{,}035999187$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md)):

| Величина | Модель (однопетлевая $m_H$) | CODATA-2022 | Отклонение |
| :--- | :---: | :---: | :---: |
| $m_e / m_P$ | $4{,}1911 \times 10^{-23}$ | $4{,}1855 \times 10^{-23}$ | $+0{,}136\%$ |
| $\alpha_G = G m_e^2 / (\hbar c)$ | $1{,}7566 \times 10^{-45}$ | $1{,}7518 \times 10^{-45}$ | $+0{,}27\%$ |
