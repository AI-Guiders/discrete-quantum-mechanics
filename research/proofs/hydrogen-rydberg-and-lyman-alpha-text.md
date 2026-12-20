---
type: Proof
title: "Вывод энергии Ридберга и перехода Лайман-альфа"
description: "Построение E_Ry = alpha_fs^2 m_e c^2 / 2 и E_Lya = (1 - 1/2^2) E_Ry = (3/4) E_Ry в размерности d = 3."
status: stable
tags: [proof, text-proof, chemistry, hydrogen, rydberg, lyman-alpha, dqm]
domain: chemistry
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/hydrogen-rydberg-and-lyman-alpha.md"
file: "docs/ru/making-of/vol3-cosmology/ch03.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T03:12:00Z"
---

1. В размерности $d = 3$ ([03](../claims/03-catalan-equation.md)) характерный орбитальный импульс $1s$-состояния равен $p_1 = \alpha_{\mathrm{fs}} m_e c$, откуда кинетическая энергия связи равна $E_{\mathrm{Ry}} = \frac{p_1^2}{2 m_e} = \frac{\alpha_{\mathrm{fs}}^2}{2} m_e c^2 = \frac{\alpha_{\mathrm{fs}}^{d-1}}{d-1} m_e c^2$, а ридберговский масштаб длины волны равен $\lambda_{\mathrm{Ry}} = 2\pi a_0 \alpha_{\mathrm{fs}}^{-1}$.
2. Переход $n = 2 \to 1$ соответствует разности долей $\frac{1}{1^2} - \frac{1}{2^2} = \frac{3}{4} = \frac{d}{d_{\mathrm{in}}(\square)}$, откуда $E_{\mathrm{Ly}\alpha} = \frac{3}{4} E_{\mathrm{Ry}}$.
