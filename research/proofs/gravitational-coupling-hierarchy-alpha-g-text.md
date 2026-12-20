---
type: Proof
title: "Вывод alpha_G ~ alpha_fs^20 из лестницы этажей v/E_0 и массы электрона"
description: "Перемножение безразмерных отношений v/E_0, m_H/v, m_e/m_H и E_0/E_P."
status: stable
tags: [proof, text-proof, gravity, alpha-g, hierarchy-problem, dqm]
domain: gravity
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/gravitational-coupling-hierarchy-alpha-g.md"
file: "docs/ru/books/book1-monograph/ch05.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T04:35:00Z"
---

Подстановка $\frac{v}{E_0} = \sqrt{\frac{512}{41}}\,\alpha_{\mathrm{fs}}^8$, $\frac{m_H}{v} = \frac{1}{2}\sqrt{1 + \frac{16\alpha_{\mathrm{fs}}}{\pi}}$ ([Этаж 2](../claims/electroweak-scale-and-higgs-mass-ladder.md)), $\frac{m_e}{m_H} = \frac{\alpha_{\mathrm{fs}}^2}{13}$ ([лестница масс](../claims/proton-and-electron-mass-ladder.md)) и $E_0 = E_P/\sqrt{2}$ ([18b](../claims/18b-planck-si-bridge.md)) даёт:

$$
\frac{m_e}{m_P}
= \frac{m_e}{m_H}\cdot\frac{m_H}{v}\cdot\frac{v}{E_0}\cdot\frac{E_0}{E_P}
= \frac{8}{13\sqrt{41}}\sqrt{1 + \frac{16\,\alpha_{\mathrm{fs}}}{\pi}}\,\alpha_{\mathrm{fs}}^{10}.
$$

Возведение в квадрат даёт $\alpha_G = \frac{64}{6929}\left(1 + \frac{16\alpha_{\mathrm{fs}}}{\pi}\right)\alpha_{\mathrm{fs}}^{20}$.
