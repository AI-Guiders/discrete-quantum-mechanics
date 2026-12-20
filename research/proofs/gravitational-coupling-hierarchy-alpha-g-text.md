---
type: Proof
title: "Алгебраический вывод alpha_G ~ alpha_fs^20 из шкалы v/E_0 и массы электрона"
description: "Перемножение безразмерных отношений v/E_0, m_H/v, m_e/m_H и E_0/E_P."
status: draft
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
  at: "2026-12-21T02:00:00Z"
---

Из `docs/ru/books/book1-monograph/ch05.md` (уравнения (177), (192) и раздел 5) и планковской сшивки [18b](../claims/18b-planck-si-bridge.md) ($E_0 = E_P/\sqrt{2} = m_P c^2/\sqrt{2}$):

$$
\frac{m_e}{m_P}
= \frac{m_e}{m_H}\cdot\frac{m_H^{(\mathrm{bare})}}{v}\cdot\frac{v}{E_0}\cdot\frac{E_0}{E_P}
= \frac{\alpha_{\mathrm{fs}}^2}{13}\cdot\frac{1}{2}\cdot\sqrt{\frac{512}{41}}\,\alpha_{\mathrm{fs}}^8\cdot\frac{1}{\sqrt{2}}
= \frac{16}{26\sqrt{41}}\,\alpha_{\mathrm{fs}}^{10}
= \frac{8}{13\sqrt{41}}\,\alpha_{\mathrm{fs}}^{10}.
$$

Возведение в квадрат даёт $\alpha_G = (m_e/m_P)^2 = \frac{64}{169 \cdot 41}\,\alpha_{\mathrm{fs}}^{20} = \frac{64}{6929}\,\alpha_{\mathrm{fs}}^{20}$.
